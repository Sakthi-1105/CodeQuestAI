from django.conf import settings

from .models import Profile


def ui_preferences(request):
    if not request.user.is_authenticated:
        return {'theme': 'light'}

    theme = Profile.objects.filter(
        user_id=request.user.pk
    ).values_list('theme', flat=True).first()
    return {'theme': theme or 'light'}


def account_features(request):
    return {'password_reset_enabled': settings.PASSWORD_RESET_ENABLED}

