from django.http import Http404, HttpRequest, HttpResponse
from django.shortcuts import render

from .models import Advisor, TeamMember


def team(request: HttpRequest) -> HttpResponse:
    members = TeamMember.objects.published().select_related("department").order_by(
        "department__position", "department_id", "position", "pk",
    )
    return render(request, "team/list.html", {
        "title": "Our team", "members": members,
        "advisor": Advisor.objects.published().first(),
    })


def advisor(request: HttpRequest) -> HttpResponse:
    person = Advisor.objects.published().first()
    if not person:
        raise Http404
    return render(request, "team/advisor.html", {
        "title": f"{person.title} | {person.role}", "advisor": person, "seo": person,
    })