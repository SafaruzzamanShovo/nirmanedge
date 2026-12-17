from django.db.models import Prefetch, QuerySet
from django.http import Http404, HttpRequest, HttpResponse
from django.shortcuts import render
from django.urls import reverse

from core.listing import paginate, search
from core.seo import permanent
from services.models import Service

from .models import Project, ProjectCategory, ProjectImage


def public_projects() -> QuerySet:
    return Project.objects.published().select_related("category").prefetch_related(
        Prefetch("images", ProjectImage.objects.published(), to_attr="gallery"),
    )


def project_list(request: HttpRequest) -> HttpResponse:
    projects = search(request, public_projects(), "location", "project_type")
    for key, field in (("status", "status"), ("category", "category__slug")):
        if value := request.GET.get(key):
            projects = projects.filter(**{field: value})
    page = paginate(request, projects)
    return render(request, "projects/list.html", {
        "title": "Projects", "projects": page, "page": page,
        "categories": ProjectCategory.objects.published(),
        "statuses": Project.Status.choices,
    })


def project_detail(request: HttpRequest, slug: str) -> HttpResponse:
    services = Prefetch("services", Service.objects.published(), to_attr="public_services")
    try:
        project = public_projects().prefetch_related(services).get(slug=slug)
    except Project.DoesNotExist:
        if slug == "kamal-palace":
            new_slug = Project.objects.published().filter(seed_key=slug).values_list(
                "slug", flat=True
            ).first()
            if new_slug:
                return permanent(request, reverse("core:project", args=[new_slug]))
        raise Http404
    # The legacy inventory cites a year already shown in the project facts.
    summary = project.description.removesuffix(f" The project page lists {project.year}.")
    return render(request, "projects/detail.html", {
        "summary": summary,
        "title": f"{project.title} ({project.get_status_display()})",
        "project": project, "seo": project,
    })