from django.db.models import Prefetch
from django.http import HttpRequest, HttpResponse
from django.shortcuts import get_object_or_404, render

from .models import Service, ServiceImage


def service_list(request: HttpRequest) -> HttpResponse:
    return render(request, "services/list.html", {
        "title": "Engineering services", "services": Service.objects.published().only(
            "title", "description", "slug", "category", "seed_key",
        ),
    })


def service_detail(request: HttpRequest, slug: str) -> HttpResponse:
    services = Service.objects.published()
    gallery = Prefetch("images", ServiceImage.objects.published(), to_attr="gallery")
    service = get_object_or_404(services.prefetch_related(gallery), slug=slug)
    return render(request, "services/detail.html", {
        "title": service.title, "service": service, "seo": service,
        "related": services.filter(category=service.category).exclude(pk=service.pk).only(
            "title", "slug", "seed_key",
        ),
    })