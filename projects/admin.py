from django.contrib import admin
from unfold.admin import StackedInline

from core.admin import EditorialAdmin, ImagePreview, VisibilityFilter
from services.models import Service

from .models import Project, ProjectCategory, ProjectImage


class GalleryInline(ImagePreview, StackedInline):
    model = ProjectImage
    extra = 0
    ordering = ("position", "pk")
    readonly_fields = ("preview",)
    prepopulated_fields = {"slug": ("title",)}
    fields = (
        "title", "slug", "position", "preview", "image", "bundled_image", "image_alt",
        "image_credit", "rights_confirmed", "is_published", "publish_at",
    )


@admin.register(Project)
class ProjectAdmin(EditorialAdmin):
    list_display = ("title", "status", "year", "category", "publication", "position", "updated_at")
    list_select_related = ("category",)
    list_filter = (VisibilityFilter, "status", "category", "year")
    search_fields = (*EditorialAdmin.search_fields, "location", "project_type")

    def get_inlines(self, request, obj):
        return [GalleryInline] if self.has_publish_permission(request) else []

    def formfield_for_manytomany(self, db_field, request, **kwargs):
        if db_field.name == "services" and not request.user.has_perm("services.view_service"):
            kwargs["queryset"] = Service.objects.published()
        return super().formfield_for_manytomany(db_field, request, **kwargs)

    def get_exclude(self, request, obj=None):
        if obj and not request.user.has_perm("services.view_service"):
            if obj.services.exclude(pk__in=Service.objects.published()).exists():
                return ("services",)
        return super().get_exclude(request, obj)


@admin.register(ProjectImage)
class GalleryAdmin(EditorialAdmin):
    image_parent = "project"
    list_filter = (VisibilityFilter, "project")
    list_select_related = ("project",)
    list_display = ("title", "project", "publication", "position", "updated_at")


admin.site.register(ProjectCategory, EditorialAdmin)