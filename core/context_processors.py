from django.conf import settings

from .models import Profile, SocialLink


def site(request):
    if request.path.startswith("/admin/"):
        return {}
    root = settings.SITE_URL or request.build_absolute_uri("/").rstrip("/")
    return {
        "profile": Profile.objects.first(),
        "social_links": SocialLink.objects.filter(visible=True),
        "canonical_url": root + request.path,
        "site_root": root,
        "read_only": settings.READ_ONLY,
    }
