from django.http import HttpRequest, HttpResponse
from django.shortcuts import redirect, render
from django.templatetags.static import static

from blog.views import public_articles
from projects.views import public_projects
from services.models import Service

from .models import CoreValue, HeroSlide, ProcessStep


def favicon(request: HttpRequest) -> HttpResponse:
    # A standalone photo has no HTML head. Resolve the current hashed icon on demand.
    return redirect(static("mark.svg"))


def home(request: HttpRequest) -> HttpResponse:
    return render(request, "core/home.html", {
        "title": "Engineering Consultants",
        "studies": HeroSlide.objects.published(),
        "services": Service.objects.published().only("title", "description", "slug", "category"),
        "projects": public_projects()[:1],
        "articles": public_articles()[:2],
    })


def about(request: HttpRequest) -> HttpResponse:
    return render(request, "core/about.html", {
        "title": "About us", "values": CoreValue.objects.published(),
        "image": HeroSlide.objects.published().filter(seed_key="court").first(),
    })


def why(request: HttpRequest) -> HttpResponse:
    return render(request, "core/why.html", {
        "title": "Why choose us", "steps": ProcessStep.objects.published(),
        "image": HeroSlide.objects.published().filter(seed_key="concrete").first(),
    })