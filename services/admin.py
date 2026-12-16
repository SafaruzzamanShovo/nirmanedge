from django.contrib import admin

from core.admin import EditorialAdmin, VisibilityFilter

from .models import Service, ServiceImage


@admin.register(Service)
class ServiceAdmin(EditorialAdmin):
    list_filter = (VisibilityFilter, "category")
    search_fields = (*EditorialAdmin.search_fields, "brief")


@admin.register(ServiceImage)
class ServiceImageAdmin(EditorialAdmin):
    image_parent = "service"
    list_filter = (VisibilityFilter, "service")
    list_select_related = ("service",)
    list_display = ("title", "service", "publication", "position", "updated_at")
