from .models import Profile


def ui_preferences(request):
    if not request.user.is_authenticated:
        return {'theme': 'light'}

    theme = Profile.objects.filter(
        user_id=request.user.pk
    ).values_list('theme', flat=True).first()
    return {'theme': theme or 'light'}
