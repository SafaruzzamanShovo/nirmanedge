from django.core.paginator import Page, Paginator
from django.db.models import Q, QuerySet
from django.http import HttpRequest


def search(request: HttpRequest, items: QuerySet, *extra: str) -> QuerySet:
    term = request.GET.get("q", "").strip()[:100]
    if term:
        query = Q(title__icontains=term) | Q(description__icontains=term)
        for field in extra:
            query |= Q(**{f"{field}__icontains": term})
        items = items.filter(query)
    return items


def paginate(request: HttpRequest, items: QuerySet, size: int = 6) -> Page:
    return Paginator(items, size).get_page(request.GET.get("page"))