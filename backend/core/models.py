from django.db import models
from django.contrib.auth.models import User


class Profile(models.Model):
    ROLE_CHOICES = [('student', 'Student'), ('admin', 'Admin')]
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    role = models.CharField(max_length=10, choices=ROLE_CHOICES, default='student')
    learning_level = models.CharField(max_length=20, default='Beginner')
    points = models.PositiveIntegerField(default=0)
    streak = models.PositiveIntegerField(default=0)
    theme = models.CharField(
        max_length=5,
        choices=[('light', 'Light'), ('dark', 'Dark')],
        default='light',
    )

    def __str__(self):
        return f"{self.user.username} ({self.role})"


class Course(models.Model):
    LEVEL_CHOICES = [('Beginner', 'Beginner'), ('Intermediate', 'Intermediate'), ('Advanced', 'Advanced')]
    title = models.CharField(max_length=100)
    slug = models.SlugField(unique=True)
    language = models.CharField(max_length=50)
    description = models.TextField()
    level = models.CharField(max_length=20, choices=LEVEL_CHOICES, default='Beginner')
    icon = models.CharField(max_length=8, default='{}')
    accent = models.CharField(max_length=20, default='#7c3aed')

    def __str__(self):
        return self.title


class Lesson(models.Model):
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name='lessons')
    title = models.CharField(max_length=150)
    summary = models.TextField(blank=True)
    content = models.TextField()
    example = models.TextField(blank=True)
    example_two = models.TextField(blank=True)
    practice = models.TextField(blank=True)
    order = models.PositiveIntegerField(default=1)
    duration = models.CharField(max_length=20, default='15 min')
    completed_by = models.ManyToManyField(User, blank=True, related_name='completed_lessons')

    class Meta:
        ordering = ['order']


class LessonQuizAttempt(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='lesson_quiz_attempts')
    lesson = models.ForeignKey(
        Lesson,
        on_delete=models.CASCADE,
        related_name='quiz_attempts',
    )
    score = models.PositiveSmallIntegerField()
    total = models.PositiveSmallIntegerField(default=5)
    passed = models.BooleanField(default=False)
    answers = models.JSONField(default=dict)
    submitted_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-submitted_at']


class Challenge(models.Model):
    title = models.CharField(max_length=150)
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name='challenges')
    difficulty = models.CharField(max_length=20, default='Easy')
    prompt = models.TextField()
    starter_code = models.TextField(blank=True)
    expected_output = models.CharField(max_length=255, blank=True)
    points = models.PositiveIntegerField(default=100)


class InterviewQuestion(models.Model):
    CATEGORY_CHOICES = [
        ('Technical', 'Technical'),
        ('HR', 'HR'),
        ('Aptitude', 'Aptitude'),
    ]
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES)
    course = models.CharField(max_length=50, default='General')
    question = models.CharField(max_length=300)
    answer = models.TextField()
    explanation = models.TextField(blank=True)
    difficulty = models.CharField(max_length=20, default='Beginner')

# Create your models here.
