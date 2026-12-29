from django.contrib.auth.models import User
from django.core.management import call_command
from django.template import Context, Template
from django.test import Client, TestCase
from django.utils.html import escape
import shutil

from .curriculum import ROADMAP_TOPICS
from .code_validation import validate_submission
from .lesson_quiz import lesson_quiz_questions
from .models import Challenge, Course, InterviewQuestion, LessonQuizAttempt, Profile


class CurriculumTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        call_command('seed_data', verbosity=0)

    def test_every_language_and_level_has_practical_lessons(self):
        courses = Course.objects.all()
        self.assertEqual(courses.count(), 18)
        for course in courses:
            lessons = course.lessons.all()
            expected_topics = ROADMAP_TOPICS[course.language][course.level]
            self.assertEqual(
                list(lessons.values_list('title', flat=True)),
                expected_topics,
                course.title,
            )
            for lesson in lessons:
                self.assertTrue(lesson.example.strip(), lesson.title)
                self.assertTrue(lesson.example_two.strip(), lesson.title)
                self.assertTrue(lesson.practice.strip(), lesson.title)
                self.assertGreaterEqual(len(lesson.content.split()), 400, lesson.title)

    def test_every_lesson_has_a_five_question_quiz(self):
        for course in Course.objects.all():
            for lesson in course.lessons.all():
                with self.subTest(course=course.slug, lesson=lesson.title):
                    questions = lesson_quiz_questions(lesson)
                    self.assertEqual(len(questions), 5)
                    for question in questions:
                        self.assertEqual(len(question['choices']), 4)
                        self.assertEqual(
                            sum(
                                choice['id'] == question['correct_id']
                                for choice in question['choices']
                            ),
                            1,
                        )

    def test_course_and_lesson_content_is_available_after_login(self):
        user = User.objects.create_user(username='course-learner', password='test-password')
        self.client.force_login(user)
        course = Course.objects.get(slug='python-beginner')
        lesson = course.lessons.first()

        course_response = self.client.get(f'/course/{course.slug}/')
        lesson_response = self.client.get(f'/lesson/{lesson.id}/')

        self.assertEqual(course_response.status_code, 200)
        self.assertContains(course_response, lesson.title)
        self.assertEqual(lesson_response.status_code, 200)
        self.assertContains(lesson_response, escape(lesson.example))
        self.assertContains(lesson_response, escape(lesson.example_two))
        self.assertContains(lesson_response, lesson.practice)
        self.assertContains(lesson_response, 'class="lesson-highlight"')

    def test_css_and_django_type_lessons_have_relevant_examples(self):
        css_lesson = Course.objects.get(slug='css-beginner').lessons.get(
            title='CSS Value Types'
        )
        css_syntax = Course.objects.get(slug='css-beginner').lessons.get(
            title='CSS Syntax'
        )
        django_lesson = Course.objects.get(slug='django-beginner').lessons.get(
            title='Django Model Field Types'
        )

        self.assertIn('CSS rules', css_syntax.summary)
        self.assertNotIn('CSS value types', css_syntax.summary.lower())
        self.assertIn('clamp(', css_lesson.example)
        self.assertIn('calc(', css_lesson.example_two)
        self.assertIn('CharField', django_lesson.example)
        self.assertIn('ForeignKey', django_lesson.example_two)
        self.assertIn('OneToOneField', django_lesson.content)
        self.assertGreaterEqual(len(css_lesson.content.split()), 400)
        self.assertGreaterEqual(len(django_lesson.content.split()), 400)

    def test_every_subject_has_a_relevant_type_lesson(self):
        type_lessons = [
            ('python-beginner', 'Data Types', 'bool'),
            ('html-intermediate', 'Input Types', 'type="radio"'),
            ('css-beginner', 'CSS Value Types', 'clamp('),
            ('javascript-beginner', 'Data Types', 'undefined'),
            ('django-beginner', 'Django Model Field Types', 'ManyToManyField'),
            ('mysql-beginner', 'Data Types', 'DECIMAL'),
        ]
        for slug, title, keyword in type_lessons:
            with self.subTest(course=slug):
                lesson = Course.objects.get(slug=slug).lessons.get(title=title)
                lesson_text = ' '.join((
                    lesson.summary,
                    lesson.content,
                    lesson.example,
                    lesson.example_two,
                ))
                self.assertIn(keyword, lesson_text)

        javascript_data = Course.objects.get(
            slug='javascript-beginner'
        ).lessons.get(title='Data Types')
        self.client.force_login(
            User.objects.create_user(
                username='type-lesson-learner',
                password='test-password',
            )
        )
        response = self.client.get(f'/lesson/{javascript_data.id}/')
        self.assertContains(
            response,
            '<strong class="lesson-highlight">Data Types</strong>',
        )

    def test_highlighted_lesson_topic_stays_safe_html(self):
        template = Template(
            '{% load lesson_tags %}{{ content|highlight_topic:topic }}'
        )
        rendered = template.render(Context({
            'content': '<script>Data Types</script>',
            'topic': 'Data Types',
        }))

        self.assertIn(
            '<strong class="lesson-highlight">Data Types</strong>',
            rendered,
        )
        self.assertIn('&lt;script&gt;', rendered)
        self.assertNotIn('<script>', rendered)

    def test_completing_a_lesson_only_awards_points_once(self):
        user = User.objects.create_user(username='learner', password='test-password')
        lesson = Course.objects.get(slug='python-beginner').lessons.first()
        self.client.force_login(user)

        questions = lesson_quiz_questions(lesson)
        self.client.post(f'/lesson/{lesson.id}/', {'complete': '1'})
        quiz_url = f'/lesson/{lesson.id}/quiz/'
        first_attempt = {
            f'question_{question["number"]}': question['correct_id']
            for question in questions
        }
        self.client.post(quiz_url, first_attempt)
        attempt = LessonQuizAttempt.objects.filter(
            user=user,
            lesson=lesson,
        ).latest('submitted_at')
        result = self.client.get(
            f'{quiz_url}?attempt={attempt.id}'
        )
        self.assertContains(result, 'Lesson completed!')
        self.assertContains(result, 'Continue to next lesson')
        self.client.post(quiz_url, first_attempt)

        user.profile.refresh_from_db()
        self.assertEqual(user.profile.points, 25)
        self.assertTrue(lesson.completed_by.filter(id=user.id).exists())
        self.assertEqual(
            LessonQuizAttempt.objects.filter(user=user, lesson=lesson).count(),
            2,
        )

    def test_quiz_requires_three_correct_answers_to_complete_lesson(self):
        user = User.objects.create_user(username='quiz-learner', password='test-password')
        lesson = Course.objects.get(slug='html-beginner').lessons.first()
        self.client.force_login(user)
        questions = lesson_quiz_questions(lesson)
        answers = {
            f'question_{question["number"]}': (
                question['correct_id'] if question['number'] <= 2 else 'invalid'
            )
            for question in questions
        }

        response = self.client.post(f'/lesson/{lesson.id}/quiz/', answers)
        attempt = LessonQuizAttempt.objects.get(user=user, lesson=lesson)

        self.assertRedirects(
            response,
            f'/lesson/{lesson.id}/quiz/?attempt={attempt.id}',
            fetch_redirect_response=False,
        )
        self.assertEqual(attempt.score, 2)
        self.assertFalse(attempt.passed)
        self.assertFalse(lesson.completed_by.filter(pk=user.pk).exists())

    def test_quiz_attempts_are_private_to_the_student(self):
        first_user = User.objects.create_user(
            username='quiz-owner',
            password='test-password',
        )
        other_user = User.objects.create_user(
            username='quiz-other',
            password='test-password',
        )
        lesson = Course.objects.get(slug='python-beginner').lessons.first()
        self.client.force_login(first_user)
        answers = {
            f'question_{question["number"]}': question['correct_id']
            for question in lesson_quiz_questions(lesson)
        }
        self.client.post(f'/lesson/{lesson.id}/quiz/', answers)
        attempt = LessonQuizAttempt.objects.get(user=first_user, lesson=lesson)

        self.client.force_login(other_user)
        self.assertEqual(
            self.client.get(
                f'/lesson/{lesson.id}/quiz/?attempt={attempt.id}'
            ).status_code,
            404,
        )
        self.assertEqual(
            self.client.get(
                f'/lesson/{lesson.id}/quiz/?attempt=not-a-number'
            ).status_code,
            404,
        )

    def test_lesson_quiz_is_login_protected_and_shows_five_questions(self):
        lesson = Course.objects.get(slug='mysql-beginner').lessons.first()
        response = self.client.get(f'/lesson/{lesson.id}/quiz/')
        self.assertEqual(response.status_code, 302)
        self.assertIn('/login/', response['Location'])

        user = User.objects.create_user(username='quiz-page', password='test-password')
        self.client.force_login(user)
        response = self.client.get(f'/lesson/{lesson.id}/quiz/')
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, '5-question lesson check')
        self.assertEqual(len(response.context['questions']), 5)

    def test_interview_bank_has_requested_minimum_question_counts(self):
        self.assertGreaterEqual(
            InterviewQuestion.objects.filter(category='Technical').count(), 200
        )
        self.assertGreaterEqual(
            InterviewQuestion.objects.filter(category='HR').count(), 30
        )
        self.assertGreaterEqual(
            InterviewQuestion.objects.filter(category='Aptitude').count(), 50
        )

    def test_language_checkers_reject_malformed_submissions(self):
        invalid_submissions = {
            'python': 'def solve(:\n    return 1',
            'django': 'def lesson_list(request:\n    return None',
            'html': '<main><p>Unclosed</main>',
            'css': '.lesson-card { color red; }',
            'mysql': 'SELECT FROM courses;',
        }
        if shutil.which('node'):
            invalid_submissions['javascript'] = 'const = ;'
        for language, code in invalid_submissions.items():
            with self.subTest(language=language):
                result = validate_submission(language, code)
                self.assertIsNotNone(result['error'])

    def test_valid_syntax_is_not_misreported_as_a_passed_solution(self):
        valid_submissions = {
            'python': 'def solve(values):\n    return sum(values)',
            'django': 'def lesson_list(request):\n    return None',
            'html': '<main><p>Lesson</p></main>',
            'css': '.lesson-card { color: navy; }',
            'mysql': 'SELECT title FROM courses ORDER BY title;',
        }
        if shutil.which('node'):
            valid_submissions['javascript'] = 'const value = 1;'
        for language, code in valid_submissions.items():
            with self.subTest(language=language):
                result = validate_submission(language, code)
                self.assertEqual(result['status'], 'Syntax looks valid')
                self.assertIn('not executed', result['message'])

    def test_challenge_starters_exist_for_all_six_subjects(self):
        self.assertEqual(Challenge.objects.count(), 6)
        for language in ('python', 'django', 'html', 'css', 'javascript', 'mysql'):
            with self.subTest(language=language):
                challenges = Challenge.objects.filter(course__language=language)
                self.assertEqual(challenges.count(), 1)
                challenge = challenges.get()
                self.assertIsNotNone(challenge)
                self.assertTrue(challenge.starter_code)
                result = validate_submission(language, challenge.starter_code)
                self.assertEqual(result['status'], 'Syntax looks valid')

    def test_challenge_page_displays_language_syntax_errors(self):
        challenge = Challenge.objects.get(course__slug='html-beginner')
        user = User.objects.create_user(username='challenge-learner', password='test-password')
        self.client.force_login(user)
        response = self.client.post(
            f'/challenge/{challenge.id}/',
            {'code': '<main><p>Broken</main>'},
        )
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Syntax error')
        self.assertContains(response, 'does not match')

    def test_registration_requires_login_before_dashboard(self):
        home_response = self.client.get('/')
        self.assertRedirects(home_response, '/login/', fetch_redirect_response=False)
        login_page = self.client.get('/login/')
        self.assertEqual(login_page.status_code, 200)
        self.assertContains(login_page, 'Welcome back')

        registration = self.client.post('/register/', {
            'name': 'New Learner',
            'email': 'new.learner@example.com',
            'password': 'StrongPass!9384',
        })
        self.assertRedirects(registration, '/login/', fetch_redirect_response=False)
        self.assertFalse(self.client.session.get('_auth_user_id'))

        dashboard = self.client.get('/dashboard/')
        self.assertEqual(dashboard.status_code, 302)
        self.assertIn('/login/', dashboard['Location'])

        login_response = self.client.post('/login/', {
            'email': 'new.learner@example.com',
            'password': 'StrongPass!9384',
            'next': '',
        })
        self.assertRedirects(login_response, '/dashboard/', fetch_redirect_response=False)
        self.assertTrue(self.client.session.get('_auth_user_id'))
        dashboard_response = self.client.get('/dashboard/')
        for label in ('Dashboard', 'Learn', 'Challenges', 'Interviews', 'Settings'):
            with self.subTest(navigation=label):
                self.assertContains(dashboard_response, label)

    def test_learning_and_settings_pages_require_login(self):
        course = Course.objects.get(slug='python-beginner')
        challenge = Challenge.objects.filter(course__language='python').first()
        protected_paths = [
            '/dashboard/',
            '/courses/',
            f'/course/{course.slug}/',
            f'/lesson/{course.lessons.first().id}/',
            '/challenges/',
            f'/challenge/{challenge.id}/',
            '/interviews/',
            '/mock-interview/',
            '/settings/',
        ]
        for path in protected_paths:
            with self.subTest(path=path):
                response = self.client.get(path)
                self.assertEqual(response.status_code, 302)
                self.assertIn('/login/', response['Location'])

    def test_settings_update_profile_and_password(self):
        user = User.objects.create_user(
            username='settings@example.com',
            email='settings@example.com',
            password='ExistingPass!3928',
        )
        self.client.force_login(user)

        response = self.client.get('/settings/')
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Password & security')
        self.assertContains(response, 'Appearance')

        response = self.client.post('/settings/', {
            'action': 'theme',
            'theme': 'dark',
        })
        self.assertRedirects(response, '/settings/', fetch_redirect_response=False)
        self.assertEqual(user.profile.theme, 'dark')
        lesson_id = Course.objects.get(slug='python-beginner').lessons.first().id
        for path in (
            '/dashboard/',
            '/courses/',
            f'/lesson/{lesson_id}/',
            f'/lesson/{lesson_id}/quiz/',
            '/challenges/',
            '/interviews/',
            '/settings/',
        ):
            with self.subTest(theme_path=path):
                self.assertContains(
                    self.client.get(path),
                    'data-theme="dark"',
                )

        response = self.client.post('/settings/', {
            'action': 'profile',
            'name': 'Updated Learner',
            'email': 'updated@example.com',
            'learning_level': 'Intermediate',
        })
        self.assertRedirects(response, '/settings/', fetch_redirect_response=False)
        user.refresh_from_db()
        self.assertEqual(user.username, 'updated@example.com')
        self.assertEqual(user.first_name, 'Updated Learner')
        self.assertEqual(user.profile.learning_level, 'Intermediate')

        response = self.client.post('/settings/', {
            'action': 'password',
            'old_password': 'ExistingPass!3928',
            'new_password1': 'AnotherStrong!Password672',
            'new_password2': 'AnotherStrong!Password672',
        })
        self.assertRedirects(response, '/settings/', fetch_redirect_response=False)
        user.refresh_from_db()
        self.assertTrue(user.check_password('AnotherStrong!Password672'))
        self.assertEqual(self.client.get('/dashboard/').status_code, 200)

    def test_one_users_progress_and_settings_are_isolated_from_another(self):
        first_user = User.objects.create_user(
            username='first@example.com',
            email='first@example.com',
            first_name='First Learner',
            password='FirstLearnerPass!438',
        )
        second_user = User.objects.create_user(
            username='second@example.com',
            email='second@example.com',
            first_name='Second Learner',
            password='SecondLearnerPass!672',
        )
        first_profile = Profile.objects.create(user=first_user)
        first_profile.points = 125
        first_profile.theme = 'dark'
        first_profile.save()
        second_profile = Profile.objects.create(user=second_user)
        second_profile.points = 0
        second_profile.save()

        course = Course.objects.get(slug='python-beginner')
        lesson = course.lessons.first()
        lesson.completed_by.add(first_user)

        first_client = Client()
        first_client.force_login(first_user)
        second_client = Client()
        second_client.force_login(second_user)

        first_dashboard = first_client.get('/dashboard/')
        second_dashboard = second_client.get('/dashboard/')
        self.assertNotContains(first_dashboard, 'class="sidebar"')
        self.assertContains(first_dashboard, 'First Learner')
        self.assertContains(first_dashboard, 'data-theme="dark"')
        self.assertNotContains(second_dashboard, 'First Learner')
        self.assertContains(second_dashboard, 'Second Learner')
        self.assertContains(second_dashboard, 'data-theme="light"')
        self.assertEqual(first_dashboard.context['completed'], 1)
        self.assertEqual(first_dashboard.context['profile'].points, 125)
        self.assertEqual(list(first_dashboard.context['completed_lessons']), [lesson])
        self.assertEqual(second_dashboard.context['completed'], 0)
        self.assertEqual(second_dashboard.context['profile'].points, 0)
        self.assertEqual(list(second_dashboard.context['completed_lessons']), [])
        first_python_course = next(
            item for item in first_dashboard.context['courses']
            if item.slug == 'python-beginner'
        )
        second_python_course = next(
            item for item in second_dashboard.context['courses']
            if item.slug == 'python-beginner'
        )
        self.assertEqual(first_python_course.completed_count, 1)
        self.assertEqual(second_python_course.completed_count, 0)
        self.assertEqual(second_dashboard.context['profile'].streak, 0)

        second_course_page = second_client.get(f'/course/{course.slug}/')
        self.assertEqual(second_course_page.context['completed_count'], 0)
        second_settings = second_client.get('/settings/')
        self.assertContains(second_settings, 'second@example.com')
        self.assertNotContains(second_settings, 'first@example.com')

        second_client.post('/settings/', {
            'action': 'profile',
            'name': 'Updated Second Learner',
            'email': 'second@example.com',
            'learning_level': 'Advanced',
        })
        first_user.refresh_from_db()
        second_user.refresh_from_db()
        self.assertEqual(first_user.first_name, 'First Learner')
        self.assertEqual(second_user.first_name, 'Updated Second Learner')

    def test_challenge_practice_requires_login_and_lists_all_languages(self):
        response = self.client.get('/challenges/')
        self.assertEqual(response.status_code, 302)
        self.assertIn('/login/', response['Location'])

        user = User.objects.create_user(username='practice-learner', password='test-password')
        self.client.force_login(user)
        response = self.client.get('/challenges/')
        self.assertEqual(response.status_code, 200)
        for language in ('Python', 'HTML', 'CSS', 'JavaScript', 'Django', 'MySQL'):
            with self.subTest(language=language):
                self.assertContains(response, f'data-challenge-filter="{language.lower()}"')
                self.assertContains(response, f'data-challenge-language="{language.lower()}"')

    def test_interview_categories_show_counts_and_paginate(self):
        user = User.objects.create_user(username='interview-learner', password='test-password')
        self.client.force_login(user)
        response = self.client.get('/interviews/?category=Technical&page=2')
        self.assertEqual(response.status_code, 200)
        self.assertEqual(len(response.context['questions']), 25)
        self.assertGreaterEqual(response.context['question_count'], 200)
        self.assertContains(response, 'HR (30)')
        self.assertContains(response, 'Aptitude (51)')
