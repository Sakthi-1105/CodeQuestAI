from django.conf import settings
from django.contrib import messages
from django.contrib.auth import authenticate, login, logout, update_session_auth_hash
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import PasswordChangeForm
from django.contrib.auth.models import User
from django.contrib.auth.views import PasswordResetView
from django.core.validators import validate_email
from django.contrib.auth.password_validation import validate_password
from django.core.paginator import Paginator
from django.core.exceptions import ValidationError
from django.db import IntegrityError, transaction
from django.db.models import Count, Q
from django.http import Http404, HttpResponse
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse
from django.utils.http import url_has_allowed_host_and_scheme
from django.views.decorators.http import require_POST

from .code_validation import validate_submission
from .lesson_quiz import lesson_quiz_questions
from .models import (
    Challenge,
    Course,
    InterviewQuestion,
    Lesson,
    LessonQuizAttempt,
    Profile,
)


def ensure_profile(user):
    Profile.objects.get_or_create(user=user)


def account_details_error(name, email):
    """Return a message when a name or email cannot be stored, else None."""
    if len(name) > User._meta.get_field('first_name').max_length:
        return 'Your name is too long.'
    # The email doubles as the username, which has the shorter limit.
    if len(email) > User._meta.get_field('username').max_length:
        return 'That email address is too long.'
    try:
        validate_email(email)
    except ValidationError as error:
        return error.messages[0]
    return None


def email_in_use(email, exclude_pk=None):
    return User.objects.exclude(pk=exclude_pk).filter(
        Q(username=email) | Q(email__iexact=email)
    ).exists()


def healthz(request):
    return HttpResponse('ok', content_type='text/plain')


class ForgotPasswordView(PasswordResetView):
    template_name = 'core/forgot_password.html'

    def dispatch(self, *args, **kwargs):
        if not settings.PASSWORD_RESET_ENABLED:
            raise Http404
        return super().dispatch(*args, **kwargs)


def home(request):
    if request.user.is_authenticated:
        return redirect('dashboard')
    return redirect('login')


def register(request):
    if request.user.is_authenticated:
        return redirect('dashboard')
    if request.method == 'POST':
        name = request.POST.get('name', '').strip()
        email = request.POST.get('email', '').strip().lower()
        password = request.POST.get('password', '')
        if not name or not email or not password:
            messages.error(request, 'Please complete all fields.')
        elif details_error := account_details_error(name, email):
            messages.error(request, details_error)
        elif email_in_use(email):
            messages.error(request, 'An account with this email already exists.')
        else:
            user = User(username=email, email=email, first_name=name)
            try:
                validate_password(password, user=user)
            except ValidationError as error:
                for message in error.messages:
                    messages.error(request, message)
            else:
                try:
                    with transaction.atomic():
                        user = User.objects.create_user(
                            username=email,
                            email=email,
                            password=password,
                            first_name=name,
                        )
                        ensure_profile(user)
                except IntegrityError:
                    # The same form was submitted twice at the same moment.
                    messages.error(request, 'An account with this email already exists.')
                else:
                    messages.success(request, 'Your account is ready. Please log in.')
                    return redirect('login')
    return render(request, 'core/register.html')


def login_view(request):
    if request.user.is_authenticated:
        return redirect('dashboard')
    if request.method == 'POST':
        email = request.POST.get('email', '').strip().lower()
        password = request.POST.get('password', '')
        user = authenticate(request, username=email, password=password)
        if user:
            login(request, user)
            ensure_profile(user)
            next_url = request.POST.get('next', '')
            if next_url and url_has_allowed_host_and_scheme(
                next_url, allowed_hosts={request.get_host()}
            ):
                return redirect(next_url)
            return redirect('dashboard')
        messages.error(request, 'Invalid email or password.')
    return render(request, 'core/login.html', {'next': request.GET.get('next', '')})


@require_POST
def logout_view(request):
    logout(request)
    return redirect('login')


@login_required
def dashboard(request):
    ensure_profile(request.user)
    profile = request.user.profile
    completed = request.user.completed_lessons.count()
    lesson_count = Lesson.objects.count()
    return render(request, 'core/dashboard.html', {
        'profile': profile,
        'completed': completed,
        'course_count': Course.objects.count(),
        'challenge_count': Challenge.objects.count(),
        'overall_progress': round(completed / lesson_count * 100) if lesson_count else 0,
        'completed_lessons': request.user.completed_lessons.select_related('course').order_by('-id')[:5],
        'courses': Course.objects.annotate(
            lesson_count=Count('lessons', distinct=True),
            completed_count=Count(
                'lessons__completed_by',
                filter=Q(lessons__completed_by=request.user),
                distinct=True,
            ),
        ).order_by('id')[:4],
        'challenges': Challenge.objects.order_by('id')[:3],
    })


@login_required
def profile(request):
    ensure_profile(request.user)
    password_form = PasswordChangeForm(user=request.user)
    if request.method == 'POST':
        if request.POST.get('action') == 'theme':
            theme = request.POST.get('theme', '')
            if theme not in {'light', 'dark'}:
                messages.error(request, 'Choose a valid appearance theme.')
            else:
                request.user.profile.theme = theme
                request.user.profile.save(update_fields=['theme'])
                messages.success(request, 'Appearance updated.')
                return redirect('settings')
        elif request.POST.get('action') == 'password':
            password_form = PasswordChangeForm(user=request.user, data=request.POST)
            if password_form.is_valid():
                password_form.save()
                update_session_auth_hash(request, request.user)
                messages.success(request, 'Password updated successfully.')
                return redirect('settings')
            messages.error(request, 'Please correct the password fields below.')
        else:
            name = request.POST.get('name', '').strip()
            email = request.POST.get('email', '').strip().lower()
            learning_level = request.POST.get('learning_level', '')
            if not name or not email:
                messages.error(request, 'Name and email are required.')
            elif learning_level not in {'Beginner', 'Intermediate', 'Advanced'}:
                messages.error(request, 'Choose a valid learning level.')
            else:
                details_error = account_details_error(name, email)
                if details_error:
                    messages.error(request, details_error)
                elif email_in_use(email, exclude_pk=request.user.pk):
                    messages.error(request, 'That email address is already in use.')
                else:
                    request.user.first_name = name
                    request.user.email = email
                    request.user.username = email
                    request.user.save()
                    request.user.profile.learning_level = learning_level
                    request.user.profile.save()
                    messages.success(request, 'Account settings updated.')
                    return redirect('settings')
    return render(request, 'core/profile.html', {'password_form': password_form})


@login_required
def courses(request):
    return render(request, 'core/courses.html', {
        'courses': Course.objects.annotate(lesson_count=Count('lessons')).order_by('id'),
    })


@login_required
def course_detail(request, slug):
    course = get_object_or_404(Course, slug=slug)
    lessons = course.lessons.all()
    completed_ids = []
    if request.user.is_authenticated:
        completed_ids = list(
            lessons.filter(completed_by=request.user).values_list('id', flat=True)
        )
    completed_count = len(completed_ids)
    lesson_count = lessons.count()
    progress = round(completed_count / lesson_count * 100) if lesson_count else 0
    return render(request, 'core/course_detail.html', {
        'course': course,
        'lessons': lessons,
        'completed_ids': completed_ids,
        'completed_count': completed_count,
        'progress': progress,
    })


@login_required
def lesson(request, lesson_id):
    item = get_object_or_404(Lesson, id=lesson_id)
    if request.method == 'POST' and 'complete' in request.POST:
        return redirect('lesson_quiz', lesson_id=item.pk)
    lessons = list(item.course.lessons.all())
    current_index = next(index for index, lesson_item in enumerate(lessons) if lesson_item.id == item.id)
    completed = request.user.is_authenticated and item.completed_by.filter(id=request.user.id).exists()
    latest_attempt = LessonQuizAttempt.objects.filter(
        lesson=item,
        user=request.user,
    ).first()
    completed_ids = []
    if request.user.is_authenticated:
        completed_ids = list(
            item.course.lessons.filter(completed_by=request.user).values_list('id', flat=True)
        )
    return render(request, 'core/lesson.html', {
        'lesson': item,
        'course': item.course,
        'lessons': lessons,
        'previous_lesson': lessons[current_index - 1] if current_index > 0 else None,
        'next_lesson': lessons[current_index + 1] if current_index + 1 < len(lessons) else None,
        'completed': completed,
        'completed_ids': completed_ids,
        'latest_attempt': latest_attempt,
    })


@login_required
def lesson_quiz(request, lesson_id):
    item = get_object_or_404(Lesson, id=lesson_id)
    questions = lesson_quiz_questions(item)
    attempt = None
    results = None

    if request.method == 'POST':
        answers = {
            str(question['number']): request.POST.get(
                f'question_{question["number"]}', ''
            )
            for question in questions
        }
        score = sum(
            answers[str(question['number'])] == question['correct_id']
            for question in questions
        )
        attempt = LessonQuizAttempt.objects.create(
            user=request.user,
            lesson=item,
            score=score,
            total=len(questions),
            passed=score >= 3,
            answers=answers,
        )
        if attempt.passed:
            ensure_profile(request.user)
            with transaction.atomic():
                _, created = Lesson.completed_by.through.objects.get_or_create(
                    lesson_id=item.pk,
                    user_id=request.user.pk,
                )
                if created:
                    profile = Profile.objects.select_for_update().get(
                        user_id=request.user.pk
                    )
                    profile.points += 25
                    profile.save(update_fields=['points'])
        return redirect(
            f'{reverse("lesson_quiz", args=[item.pk])}?attempt={attempt.pk}'
        )

    attempt_id = request.GET.get('attempt')
    if attempt_id:
        if not attempt_id.isdecimal():
            raise Http404
        attempt = get_object_or_404(
            LessonQuizAttempt,
            pk=attempt_id,
            user=request.user,
            lesson=item,
        )
        results = []
        for question in questions:
            selected_id = attempt.answers.get(str(question['number']), '')
            results.append({
                **question,
                'selected_id': selected_id,
                'choices': [
                    {
                        **choice,
                        'selected': choice['id'] == selected_id,
                        'correct': choice['id'] == question['correct_id'],
                    }
                    for choice in question['choices']
                ],
            })
        for result in results:
            result.pop('correct_id', None)

    display_questions = [
        {key: value for key, value in question.items() if key != 'correct_id'}
        for question in questions
    ]
    return render(request, 'core/lesson_quiz.html', {
        'lesson': item,
        'course': item.course,
        'questions': results or display_questions,
        'attempt': attempt,
        'next_lesson': item.course.lessons.filter(
            order__gt=item.order
        ).first(),
    })


@login_required
def challenges(request):
    return render(request, 'core/challenges.html', {
        'challenges': Challenge.objects.select_related('course').order_by('id'),
    })


@login_required
def challenge_detail(request, challenge_id):
    challenge = get_object_or_404(Challenge, id=challenge_id)
    feedback = None
    code = challenge.starter_code
    if request.method == 'POST':
        code = request.POST.get('code', '')
        feedback = validate_submission(challenge.course.language, code)
    return render(request, 'core/challenge_detail.html', {'challenge': challenge, 'code': code, 'feedback': feedback})


@login_required
def interviews(request):
    category = request.GET.get('category', 'Technical')
    categories = {choice[0] for choice in InterviewQuestion.CATEGORY_CHOICES}
    if category not in categories:
        category = 'Technical'
    question_list = InterviewQuestion.objects.filter(category=category).order_by('course', 'id')
    paginator = Paginator(question_list, 25)
    page_obj = paginator.get_page(request.GET.get('page'))
    counts = {
        key: InterviewQuestion.objects.filter(category=key).count()
        for key in categories
    }
    return render(request, 'core/interviews.html', {
        'questions': page_obj.object_list,
        'page_obj': page_obj,
        'category': category,
        'question_count': paginator.count,
        'counts': counts,
    })


@login_required
def mock_interview(request):
    questions = list(InterviewQuestion.objects.filter(category='Technical').order_by('id')[:3])
    if not questions:
        questions = [
            InterviewQuestion(question='What is Python?', answer='Python is a high-level, general-purpose programming language.', explanation='It emphasizes readability and supports multiple paradigms.'),
        ]
    evaluation = None
    if request.method == 'POST':
        answer = request.POST.get('answer', '').strip()
        score = min(100, 35 + len(answer) // 8)
        evaluation = {
            'score': score,
            'knowledge': 'Strong' if score >= 70 else 'Developing',
            'feedback': 'You explained the core idea. Add a practical example and mention key use cases for a stronger answer.',
        }
    return render(request, 'core/mock_interview.html', {'questions': questions, 'evaluation': evaluation})

# Create your views here.
