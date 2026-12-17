from django.http import HttpRequest, HttpResponse
from django.shortcuts import redirect, render
from django.templatetags.static import static

from blog.views import public_articles
from projects.views import public_projects
from services.models import Service
from team.models import Advisor
from team.views import public_team

from .models import CoreValue, HeroSlide, ProcessStep, Strength


def favicon(request: HttpRequest) -> HttpResponse:
    # A standalone photo has no HTML head. Resolve the current hashed icon on demand.
    return redirect(static("mark.svg"))


def home_context() -> dict:
    studies = list(HeroSlide.objects.published())
    # The linework only accompanies the original study sequence. An editor's
    # replacement or reordered first slide takes precedence.
    cover = bool(studies and studies[0].bundled_image == "dusk" and not studies[0].image)
    return {
        "title": "Engineering Consultants",
        "studies": studies, "show_cover": cover,
        # The cover drawing replaces the first study, which then introduces the practice.
        "practice_image": studies[0] if studies else None,
        "services": Service.objects.published().only("title", "description", "slug", "category", "seed_key"),
        "projects": public_projects()[:1],
        "articles": public_articles()[:2],
        "values": CoreValue.objects.published(), "strengths": Strength.objects.published(),
        "members": public_team(), "advisor": Advisor.objects.published().first(),
    }


def home(request: HttpRequest) -> HttpResponse:
    return render(request, "core/home.html", home_context())


def about(request: HttpRequest) -> HttpResponse:
    return render(request, "core/about.html", {
        "title": "About us", "values": CoreValue.objects.published(),
        "members": public_team(), "advisor": Advisor.objects.published().first(),
        "image": HeroSlide.objects.published().filter(seed_key="court").first(),
    })


def why(request: HttpRequest) -> HttpResponse:
    return render(request, "core/why.html", {
        "title": "Why choose us", "steps": ProcessStep.objects.published(),
        "strengths": Strength.objects.published(),
        "image": HeroSlide.objects.published().filter(seed_key="concrete").first(),
    })
