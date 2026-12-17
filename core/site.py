from django.http import HttpRequest
from django.utils.functional import SimpleLazyObject

from .models import SiteSettings

NAV = (
    ("About", "about"), ("Services", "services"), ("Projects", "projects"),
    ("Team", "team"), ("Approach", "why"), ("Journal", "blog"),
)


def site(request: HttpRequest) -> dict:
    return {
        "nav": NAV,
        "site": SimpleLazyObject(lambda: SiteSettings.objects.published().first()),
    }