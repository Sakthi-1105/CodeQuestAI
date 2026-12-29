import os

from django.contrib.auth.models import User
from django.contrib.auth.password_validation import validate_password
from django.core.exceptions import ValidationError
from django.core.management.base import BaseCommand, CommandError
from django.core.validators import validate_email


class Command(BaseCommand):
    help = 'Create the first admin from ADMIN_EMAIL and ADMIN_PASSWORD, if set'

    def handle(self, *args, **options):
        email = os.getenv('ADMIN_EMAIL', '').strip().lower()
        password = os.getenv('ADMIN_PASSWORD', '')
        if not email or not password:
            self.stdout.write('ADMIN_EMAIL/ADMIN_PASSWORD not set; no admin created.')
            return

        existing = User.objects.filter(username=email).first()
        if existing:
            # Never promote or change an account that somebody else registered.
            if not existing.is_superuser:
                self.stderr.write('ADMIN_EMAIL belongs to a normal user; not promoted.')
            else:
                self.stdout.write('Admin already exists.')
            return

        try:
            validate_email(email)
            validate_password(password, user=User(username=email, email=email))
        except ValidationError as error:
            raise CommandError(' '.join(error.messages)) from error
        User.objects.create_superuser(username=email, email=email, password=password)
        self.stdout.write(self.style.SUCCESS('Admin created.'))
