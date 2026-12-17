from django.contrib import admin
from django.urls import reverse

from core.admin import EditorialAdmin, VisibilityFilter

from .models import Article, Category, Tag


@admin.register(Article)
class ArticleAdmin(EditorialAdmin):
    has_page = True

    def view_on_site(self, obj):
        return reverse("core:article", args=[obj.slug])

    list_filter = (VisibilityFilter, "category", "tags")
    list_select_related = ("category",)
    list_display = ("title", "category", "publication", "position", "updated_at")
    search_fields = (*EditorialAdmin.search_fields, "body")


@admin.register(Category, Tag)
class TopicAdmin(EditorialAdmin):
    shown_on = "blog"
