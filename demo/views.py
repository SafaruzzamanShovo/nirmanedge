from django.conf import settings
from django.db.models import Q
from django.http import FileResponse, Http404, HttpRequest
from django.shortcuts import get_object_or_404, render

from services.models import Service
from .models import Picture, Sample


def preview(request: HttpRequest) -> dict:
    if not settings.DEMO_MODE or not settings.DEBUG:
        return {}
    context = {"demo_mode": True}
    match = request.resolver_match
    route = match.url_name if match else ""
    items = Sample.objects.visible()
    projects = items.filter(kind="project")
    if route == "home":
        context["studies_preview"] = projects.filter(is_featured=True)[:4]
    if route in {"projects", "blog", "team"}:
        kind = {"projects": "project", "blog": "article", "team": "person"}[route]
        rows = items.filter(kind=kind)
        if route == "team":
            context["departments"] = rows.order_by("category").values_list(
                "category", flat=True).distinct()
            if value := request.GET.get("department"):
                rows = rows.filter(category=value)
        else:
            if query := request.GET.get("q", "").strip()[:100]:
                rows = rows.filter(Q(title__icontains=query) | Q(summary__icontains=query)
                                   | Q(location__icontains=query) | Q(category__icontains=query))
            if any(request.GET.get(key) for key in ("category", "tag", "status", "page")):
                rows = rows.none()
        context["studies_preview"] = rows
    if route == "service":
        service = Service.objects.published().filter(slug=match.kwargs["slug"])
        context["supplement"] = items.filter(kind="service", services__in=service).first()
        context["examples"] = projects.filter(services__in=service)[:3]
    return context


def detail(request: HttpRequest, slug: str):
    items = Sample.objects.visible().exclude(kind="service")
    item = get_object_or_404(items, slug=slug)
    context = {"title": item.title, "sample": item}
    if item.kind == "project":
        siblings = items.filter(kind="project")
        order = list(siblings.values_list("slug", flat=True))
        index = order.index(slug)
        if len(order) > 1:
            context["previous"] = order[index - 1]
            context["following"] = order[(index + 1) % len(order)]
        links = item.services.published()
        context["disciplines"] = links
        context["examples"] = siblings.filter(services__in=links).exclude(
            pk=item.pk).distinct()[:2]
    return render(request, "demo/detail.html", context)


def artwork(request: HttpRequest, pk: int, size: str):
    if size not in ("full", "small"):
        raise Http404
    picture = get_object_or_404(Picture, pk=pk, rights_confirmed=True,
                                sample__in=Sample.objects.visible())
    try:
        return FileResponse(picture.path(size == "small").open("rb"))
    except OSError:
        raise Http404
