from django.db.models import Prefetch, QuerySet
from django.http import HttpRequest, HttpResponse
from django.shortcuts import get_object_or_404, render

from core.listing import paginate, search

from .models import Article, Category, Tag


def public_articles() -> QuerySet:
    return Article.objects.published().select_related("category").order_by(
        "position", "-publish_at", "-pk",
    )


def blog(request: HttpRequest) -> HttpResponse:
    items = search(request, public_articles(), "body")
    if category := request.GET.get("category"):
        items = items.filter(category__slug=category)
    if tag := request.GET.get("tag"):
        items = items.filter(tags__in=Tag.objects.published().filter(slug=tag))
    page = paginate(request, items)
    return render(request, "blog/list.html", {
        "title": "Blog", "articles": page, "page": page,
        "categories": Category.objects.published(), "tags": Tag.objects.published(),
    })


def article(request: HttpRequest, slug: str) -> HttpResponse:
    tags = Prefetch("tags", Tag.objects.published(), to_attr="public_tags")
    item = get_object_or_404(public_articles().prefetch_related(tags), slug=slug)
    return render(request, "blog/detail.html", {
        "title": item.title, "article": item, "seo": item,
    })