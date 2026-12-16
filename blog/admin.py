from django.contrib import admin

from core.admin import EditorialAdmin, VisibilityFilter

from .models import Article, Category, Tag


@admin.register(Article)
class ArticleAdmin(EditorialAdmin):
    list_filter = (VisibilityFilter, "category", "tags")
    list_select_related = ("category",)
    list_display = ("title", "category", "publication", "position", "updated_at")
    search_fields = (*EditorialAdmin.search_fields, "body")


admin.site.register((Category, Tag), EditorialAdmin)
