from django.db.models import QuerySet
from django.http import Http404, HttpRequest, HttpResponse
from django.shortcuts import render

from .models import Advisor, TeamMember


def public_team() -> QuerySet:
    return TeamMember.objects.published().select_related("department").order_by(
        "department__position", "department_id", "position", "pk",
    )


def team(request: HttpRequest) -> HttpResponse:
    return render(request, "team/list.html", {
        "title": "Our team", "members": public_team(),
        "advisor": Advisor.objects.published().first(),
    })


def advisor(request: HttpRequest) -> HttpResponse:
    person = Advisor.objects.published().first()
    if not person:
        raise Http404
    sections = (
        ("Education", person.education), ("Project experience", person.experience),
        ("Specialization", person.specialization), ("Training", person.training),
        ("Memberships and enlistments", person.memberships),
    )
    return render(request, "team/advisor.html", {
        "credentials": [(key, text.splitlines()) for key, text in sections if text.strip()],
        "title": f"{person.title} | {person.role}", "advisor": person, "seo": person,
    })