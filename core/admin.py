from django.contrib import admin
from .models import Profile, Course, Lesson, Challenge, InterviewQuestion

admin.site.register(Profile)
admin.site.register(Course)
admin.site.register(Lesson)
admin.site.register(Challenge)
admin.site.register(InterviewQuestion)

# Register your models here.
