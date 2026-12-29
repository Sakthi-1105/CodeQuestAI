import os
import shutil
import subprocess
import sys
import time
from io import StringIO
from unittest import mock, skipUnless

from django.conf import settings
from django.contrib.auth.models import User
from django.contrib.auth.tokens import default_token_generator
from django.core import mail
from django.core.management import CommandError, call_command
from django.test import SimpleTestCase, TestCase, override_settings
from django.utils.encoding import force_bytes
from django.utils.http import urlsafe_base64_encode

from .code_validation import validate_submission
from .models import Course, InterviewQuestion, Lesson

VALID = 'Syntax looks valid'
STRONG_PASSWORD = 'StrongPass!9384'


class CodeCheckerTests(SimpleTestCase):
    def assertValid(self, language, code):
        result = validate_submission(language, code)
        self.assertEqual(result['status'], VALID, result['error'])

    def assertRejected(self, language, code, message):
        result = validate_submission(language, code)
        self.assertIsNotNone(result['error'])
        self.assertIn(message, result['error'])

    def test_ordinary_words_are_not_treated_as_placeholders(self):
        self.assertValid('python', 'try:\n    x = 1\nexcept ValueError:\n    pass')
        self.assertValid('python', 'todo = []')
        self.assertValid('html', '<h1>TODO list</h1><p>Boarding pass</p>')

    def test_unfinished_comments_are_still_rejected(self):
        for language, code in (
            ('python', '# TODO: solve\nx = 1'),
            ('css', '/* FIXME */ .a { color: red; }'),
            ('html', '<!-- your code here --><p></p>'),
        ):
            with self.subTest(language=language):
                self.assertEqual(
                    validate_submission(language, code)['status'],
                    'Incomplete solution',
                )

    def test_deeply_nested_code_gets_a_message_instead_of_a_crash(self):
        self.assertRejected('python', '-' * 19000 + '1', 'too deeply nested')
        self.assertRejected('mysql', 'SELECT ' + '(' * 9000 + '1' + ')' * 9000, 'too long')

    def test_css_checker_is_fast_on_hostile_input(self):
        for code in ('a' * 19999, '"' * 19999, '/*/' * 6600, 'url(' * 4999, '{' * 19999):
            with self.subTest(code=code[:6]):
                started = time.monotonic()
                validate_submission('css', code)
                self.assertLess(time.monotonic() - started, 1)

    def test_css_accepts_valid_modern_syntax(self):
        for code in (
            'a { background: url(data:image/png;base64,AAAA); }',
            "a { background: url( 'x;y.png' ); }",
            'a::before { content: "} ; {"; }',
            '@import url("a.css");\n.a { color: red }',
            '@media (min-width: 1px) { .a { color: red; } }',
            '.a { color: red; &:hover { color: blue; } --gap: 1px; }',
        ):
            with self.subTest(code=code):
                self.assertValid('css', code)

    def test_css_reports_errors_on_the_right_line(self):
        self.assertRejected('css', '/* one\ntwo */\n.a { color: red; ', 'Line 3')
        self.assertRejected('css', '.a {}\n/* open', 'Line 2: this comment')
        self.assertRejected('css', '.a { content: "open; }', 'this string')
        self.assertRejected('css', '.a { color: ; }', 'missing a value')
        self.assertRejected('css', '{ color: red; }', 'missing its selector')
        self.assertRejected('css', '.a { .b { color red; } }', '".b"')

    def test_parentheses_inside_sql_strings_are_ignored(self):
        self.assertValid('mysql', "SELECT ')' AS bracket;")
        self.assertRejected('mysql', 'SELECT (1;', 'unclosed parenthesis')

    @skipUnless(shutil.which('node'), 'Node.js is not installed')
    def test_javascript_modules_and_unicode(self):
        self.assertValid('javascript', 'import x from "./x.js";\nexport const y = x;')
        self.assertValid('javascript', 'const greeting = "வணக்கம்";')
        self.assertRejected('javascript', 'import x from ;', 'SyntaxError')
        self.assertRejected('javascript', 'const = ;', 'SyntaxError')


class AccountTests(TestCase):
    def register(self, **overrides):
        data = {'name': 'Asha', 'email': 'asha@example.com', 'password': STRONG_PASSWORD}
        return self.client.post('/register/', {**data, **overrides})

    def test_registration_rejects_details_the_database_cannot_store(self):
        for overrides in (
            {'email': 'not-an-email'},
            {'email': f'{"a" * 60}@{"b" * 60}.{"c" * 40}.com'},
            {'name': 'n' * 151},
        ):
            with self.subTest(**overrides):
                self.assertEqual(self.register(**overrides).status_code, 200)
        self.assertEqual(User.objects.count(), 0)

    def test_registration_rejects_an_email_used_by_another_username(self):
        User.objects.create_user('admin', 'Asha@Example.com', STRONG_PASSWORD)
        self.assertContains(self.register(), 'already exists')

    def test_simultaneous_registration_shows_a_message(self):
        User.objects.create_user('asha@example.com', 'asha@example.com', STRONG_PASSWORD)
        with mock.patch('core.views.email_in_use', return_value=False):
            self.assertContains(self.register(), 'already exists')

    def test_settings_reject_long_details(self):
        self.client.force_login(User.objects.create_user('a@example.com'))
        response = self.client.post('/settings/', {
            'action': 'profile', 'name': 'n' * 151,
            'email': 'a@example.com', 'learning_level': 'Beginner',
        })
        self.assertContains(response, 'too long')

    def test_logout_needs_a_post(self):
        self.client.force_login(User.objects.create_user('a@example.com'))
        self.assertEqual(self.client.get('/logout/').status_code, 405)
        self.assertIn('_auth_user_id', self.client.session)
        self.assertContains(self.client.get('/dashboard/'), 'action="/logout/"')
        self.client.post('/logout/')
        self.assertNotIn('_auth_user_id', self.client.session)

    @override_settings(PASSWORD_RESET_ENABLED=True, DEFAULT_FROM_EMAIL='hi@example.com')
    def test_password_reset_email_link_works_once(self):
        user = User.objects.create_user('a@example.com', 'a@example.com', STRONG_PASSWORD)
        self.assertContains(self.client.get('/login/'), 'Forgot password?')
        self.client.post('/forgot-password/', {'email': user.email})
        self.assertEqual(len(mail.outbox), 1)
        self.assertEqual(mail.outbox[0].from_email, 'hi@example.com')

        uid = urlsafe_base64_encode(force_bytes(user.pk))
        link = f'/reset/{uid}/{default_token_generator.make_token(user)}/'
        self.assertIn(f'/reset/{uid}/', mail.outbox[0].body)
        form = self.client.get(link, follow=True)
        self.assertContains(form, 'new_password1')
        new_password = 'Another!Pass6721'
        self.client.post(form.request['PATH_INFO'], {
            'new_password1': new_password, 'new_password2': new_password,
        })
        user.refresh_from_db()
        self.assertTrue(user.check_password(new_password))
        used = self.client.get(link)
        self.assertContains(used, 'This link no longer works')
        self.assertNotContains(used, 'Change password')

    @override_settings(PASSWORD_RESET_ENABLED=False)
    def test_password_reset_is_hidden_without_a_mail_provider(self):
        self.assertNotContains(self.client.get('/login/'), 'Forgot password?')
        self.assertEqual(self.client.get('/forgot-password/').status_code, 404)
        self.assertContains(self.client.get('/reset/MQ/bad-token/'), 'Back to login')


class PageTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        call_command('seed_data', stdout=StringIO())
        cls.user = User.objects.create_user('a@example.com')

    def setUp(self):
        self.client.force_login(self.user)

    def test_health_check_needs_no_login_or_database(self):
        self.client.logout()
        with self.assertNumQueries(0):
            self.assertEqual(self.client.get('/healthz/').content, b'ok')

    def test_dashboard_shows_a_date(self):
        self.assertRegex(
            self.client.get('/dashboard/').content.decode(),
            r'<small>[A-Z][a-z]+day, [A-Z][a-z]+ \d{1,2}</small>',
        )

    def test_interview_numbers_continue_on_the_next_page(self):
        response = self.client.get('/interviews/?category=Technical&page=2')
        self.assertContains(response, '<summary><span>26</span>')
        self.assertNotContains(response, '<summary><span>1</span>')

    def test_lists_keep_their_order_after_rows_are_updated(self):
        first = Course.objects.order_by('id').first()
        first.save()
        courses = self.client.get('/courses/').context['courses']
        self.assertEqual([c.pk for c in courses], sorted(c.pk for c in courses))
        challenges = self.client.get('/challenges/').context['challenges']
        self.assertEqual([c.pk for c in challenges], sorted(c.pk for c in challenges))

    def test_list_pages_do_not_query_once_per_row(self):
        for path in ('/courses/', '/challenges/'):
            with self.subTest(path=path), self.assertNumQueries(4):
                self.client.get(path)

    def test_seeding_only_when_empty_keeps_admin_edits(self):
        lesson = Lesson.objects.first()
        Lesson.objects.filter(pk=lesson.pk).update(summary='Edited in admin')
        call_command('seed_data', '--if-empty', stdout=StringIO())
        lesson.refresh_from_db()
        self.assertEqual(lesson.summary, 'Edited in admin')

    def test_a_failed_seed_leaves_nothing_behind(self):
        Course.objects.all().delete()
        InterviewQuestion.objects.all().delete()
        with mock.patch(
            'core.management.commands.seed_data.aptitude_questions',
            side_effect=RuntimeError,
        ), self.assertRaises(RuntimeError):
            call_command('seed_data', stdout=StringIO())
        self.assertFalse(Course.objects.exists())


class EnsureAdminTests(TestCase):
    def run_command(self, email='boss@example.com', password=STRONG_PASSWORD):
        with mock.patch.dict(os.environ, ADMIN_EMAIL=email, ADMIN_PASSWORD=password):
            call_command('ensure_admin', stdout=StringIO(), stderr=StringIO())

    def test_creates_the_admin_once_and_keeps_a_changed_password(self):
        self.run_command()
        admin = User.objects.get()
        self.assertTrue(admin.is_superuser)
        admin.set_password('Changed!Pass5521')
        admin.save()
        self.run_command()
        self.assertTrue(User.objects.get().check_password('Changed!Pass5521'))

    def test_never_promotes_a_registered_learner(self):
        User.objects.create_user('boss@example.com')
        self.run_command()
        self.assertFalse(User.objects.get().is_superuser)

    def test_skips_when_unset_and_refuses_a_weak_password(self):
        self.run_command(email='')
        with self.assertRaises(CommandError):
            self.run_command(password='12345678')
        self.assertFalse(User.objects.exists())


class ProductionSettingsTests(SimpleTestCase):
    def load(self, **env):
        base = {
            key: value for key, value in os.environ.items()
            if key not in {'DEBUG', 'SECRET_KEY', 'DATABASE_URL', 'USE_MYSQL'}
            and not key.startswith('EMAIL_')
        }
        # Blank values stop the developer's own .env file from filling them in.
        base.update(DEBUG='', SECRET_KEY='', DATABASE_URL='', RENDER='true')
        code = (
            'from codequest import settings as s;'
            'print(s.DEBUG, s.ALLOWED_HOSTS, s.CSRF_TRUSTED_ORIGINS, s.PASSWORD_RESET_ENABLED)'
        )
        return subprocess.run(
            [sys.executable, '-c', code], cwd=settings.BASE_DIR,
            env={**base, **env}, capture_output=True, text=True, check=False,
        )

    def test_render_refuses_to_start_without_required_values(self):
        self.assertIn('SECRET_KEY', self.load().stderr)
        self.assertIn('DATABASE_URL', self.load(SECRET_KEY='x' * 60).stderr)

    def test_render_uses_its_own_hostname_with_debug_off(self):
        result = self.load(
            SECRET_KEY='x' * 60,
            DATABASE_URL='postgresql://u:p@db.example.com/app',
            RENDER_EXTERNAL_HOSTNAME='quest.onrender.com',
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertTrue(result.stdout.startswith('False '))
        self.assertIn("['https://quest.onrender.com']", result.stdout)
        self.assertNotIn("'*'", result.stdout)
        self.assertTrue(result.stdout.strip().endswith('False'))
