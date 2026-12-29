from django.core.management.base import BaseCommand
from django.db import transaction

from core.curriculum import (
    lesson_theory,
    roadmap_curriculum,
    second_lesson_example,
)
from core.interview_bank import HR_QUESTIONS, aptitude_questions
from core.models import Challenge, Course, InterviewQuestion, Lesson


class Command(BaseCommand):
    help = 'Seed CodeQuest demo content'

    def add_arguments(self, parser):
        parser.add_argument(
            '--if-empty',
            action='store_true',
            help='Do nothing when courses already exist, so admin edits are kept.',
        )

    @transaction.atomic
    def handle(self, *args, **options):
        if options['if_empty'] and Course.objects.exists():
            self.stdout.write('Content already exists; seeding skipped.')
            return

        course_data = [
            ('Python', 'python', 'Learn variables, data types, loops and functions.', 'Py', '#5b67d8'),
            ('HTML', 'html', 'Build semantic, accessible web page structure.', '<>', '#ef6b3b'),
            ('CSS', 'css', 'Create responsive layouts, animations and polished designs.', '{ }', '#6aa6df'),
            ('JavaScript', 'javascript', 'Build interactive web experiences with modern JavaScript.', 'JS', '#e6b94a'),
            ('Django', 'django', 'Build database-backed web applications with Django.', 'Dj', '#2a9d66'),
            ('MySQL', 'mysql', 'Design databases and write SQL queries.', 'DB', '#d9823a'),
        ]
        courses = []
        level_descriptions = {
            'Beginner': 'Learn the fundamentals, core syntax and basic problem solving.',
            'Intermediate': 'Build practical projects using patterns and real-world concepts.',
            'Advanced': 'Master architecture, optimization and production-level techniques.',
        }
        for title, language, base_description, icon, accent in course_data:
            for level in ('Beginner', 'Intermediate', 'Advanced'):
                course, _ = Course.objects.update_or_create(
                    slug=f'{language}-{level.lower()}',
                    defaults={
                        'title': f'{title} - {level}',
                        'language': language,
                        'description': f'{base_description} {level_descriptions[level]}',
                        'level': level,
                        'icon': icon,
                        'accent': accent,
                    },
                )
                courses.append(course)

        for course in courses:
            lessons = roadmap_curriculum(course.language, course.level)
            for number, (title, summary, example, practice) in enumerate(lessons, start=1):
                existing_lesson = Lesson.objects.filter(course=course, order=number).first()
                if existing_lesson and existing_lesson.title != title:
                    existing_lesson.completed_by.clear()
                Lesson.objects.update_or_create(
                    course=course,
                    order=number,
                    defaults={
                        'title': title,
                        'summary': summary,
                        'content': lesson_theory(
                            course.language, course.level, title, summary
                        ),
                        'example': example,
                        'example_two': second_lesson_example(
                            course.language, course.level, title
                        ),
                        'practice': practice,
                        'duration': '15 min',
                    },
                )
            course.lessons.filter(order__gt=len(lessons)).delete()

        old_challenge_titles = [f'{course.title} Logic Challenge' for course in courses]
        Challenge.objects.filter(title__in=old_challenge_titles).delete()
        practice_templates = {
            'python': (
                'Use this Python editor to practice any topic you are learning. Write your own code, check its syntax, and try different ideas.',
                '# Write and practice your Python code here\n',
            ),
            'html': (
                'Use this HTML editor to practice any page structure or element you are learning. Write your own markup and check that tags are correctly closed.',
                '<!-- Write and practice your HTML here -->\n<main>\n</main>\n',
            ),
            'css': (
                'Use this CSS editor to practice any selector, layout, color, or responsive style you are learning.',
                '/* Write and practice your CSS here */\n.practice {\n}\n',
            ),
            'javascript': (
                'Use this JavaScript editor to practice any concept you are learning. Write your own code and check its syntax.',
                '// Write and practice your JavaScript here\n',
            ),
            'django': (
                'Use this Django editor to practice views, models, forms, or other Django concepts. Write a small example and check its Python syntax.',
                'from django.http import HttpResponse\n\n\ndef practice(request):\n    return HttpResponse("Hello, CodeQuest!")\n',
            ),
            'mysql': (
                'Use this MySQL editor to practice read-only SQL queries. Write a SELECT query and check its basic syntax.',
                'SELECT 1 AS practice_query;\n',
            ),
        }
        for title, language, *_ in course_data:
            course = next(
                item for item in courses
                if item.language == language and item.level == 'Beginner'
            )
            prompt, starter_code = practice_templates[language]
            Challenge.objects.update_or_create(
                title=f'{title} Free Practice',
                course=course,
                defaults={
                    'prompt': prompt,
                    'starter_code': starter_code,
                    'difficulty': 'Practice',
                    'expected_output': 'Practice freely. This editor checks syntax only; it does not execute code.',
                    'points': 0,
                },
            )

        interview_questions = [
            InterviewQuestion(category='Technical', course='Python', question='What is Python?', answer='Python is a high-level, interpreted, general-purpose programming language.', explanation='It emphasizes readable syntax and supports procedural, object-oriented, and functional programming.', difficulty='Beginner'),
            InterviewQuestion(category='Technical', course='Django', question='What is the Django ORM?', answer='The ORM maps Python classes to database tables and lets developers query data without writing raw SQL.', explanation='It provides a QuerySet API and model relationships.', difficulty='Intermediate'),
            InterviewQuestion(category='Technical', course='MySQL', question='What is a primary key?', answer='A primary key uniquely identifies each row in a database table.', explanation='It cannot contain duplicate or null values in standard MySQL configurations.', difficulty='Beginner'),
            InterviewQuestion(category='HR', course='General', question='Tell me about yourself.', answer='Present a concise story about your education, strongest skills, relevant projects, and career goal.', explanation='Keep the answer focused and relevant to the role.', difficulty='Beginner'),
            InterviewQuestion(category='Aptitude', course='General', question='If the ratio of A to B is 3:4 and B is 20, what is A?', answer='A is 15.', explanation='Divide 20 by 4 to get 5, then multiply by 3.', difficulty='Beginner'),
        ]
        for question in interview_questions:
            InterviewQuestion.objects.update_or_create(
                category=question.category,
                question=question.question,
                defaults={
                    'course': question.course,
                    'answer': question.answer,
                    'explanation': question.explanation,
                    'difficulty': question.difficulty,
                },
            )

        technical_questions = []
        for course in courses:
            for lesson in course.lessons.all():
                question = (
                    f'For {course.language.title()} at {course.level}, explain {lesson.title}. '
                    'When would you use it, and what is one edge case to consider?'
                )
                technical_questions.append(InterviewQuestion(
                    category='Technical',
                    course=f'{course.language.title()} · {course.level}',
                    question=question,
                    answer=lesson.summary,
                    explanation=(
                        f'An interview answer should explain the idea, give a practical example, '
                        f'and mention a relevant limitation. Example: {lesson.example[:500]}'
                    ),
                    difficulty=course.level,
                ))
        for question in technical_questions:
            InterviewQuestion.objects.update_or_create(
                category=question.category,
                question=question.question,
                defaults={
                    'course': question.course,
                    'answer': question.answer,
                    'explanation': question.explanation,
                    'difficulty': question.difficulty,
                },
            )

        for prompt, answer in HR_QUESTIONS:
            InterviewQuestion.objects.update_or_create(
                category='HR',
                question=prompt,
                defaults={
                    'course': 'General',
                    'answer': answer,
                    'explanation': 'Use a truthful example from your own experience; adapt the guidance rather than memorizing it.',
                    'difficulty': 'Beginner',
                },
            )

        for category, prompt, answer, explanation in aptitude_questions():
            InterviewQuestion.objects.update_or_create(
                category='Aptitude',
                question=prompt,
                defaults={
                    'course': category,
                    'answer': answer,
                    'explanation': explanation,
                    'difficulty': 'Intermediate',
                },
            )
        self.stdout.write(self.style.SUCCESS('Seeded CodeQuest demo content'))
