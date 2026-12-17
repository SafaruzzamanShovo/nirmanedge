from django.contrib import admin
from django.urls import reverse

from core.admin import EditorialAdmin, VisibilityFilter

from .models import Service, ServiceImage


@admin.register(Service)
class ServiceAdmin(EditorialAdmin):
    has_page = True

    def view_on_site(self, obj):
        return reverse("core:service", args=[obj.slug])

    list_filter = (VisibilityFilter, "category")
    search_fields = (*EditorialAdmin.search_fields, "brief")


@admin.register(ServiceImage)
class ServiceImageAdmin(EditorialAdmin):
    def view_on_site(self, obj):
        return reverse("core:service", args=[obj.service.slug])

    image_parent = "service"
    list_filter = (VisibilityFilter, "service")
    list_select_related = ("service",)
    list_display = ("title", "service", "publication", "position", "updated_at")
