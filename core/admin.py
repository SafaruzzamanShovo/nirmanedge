from django.contrib import admin, messages
from django.core.exceptions import ValidationError
from django.db import transaction
from django.db.models import Exists, OuterRef
from django.utils import timezone
from django.utils.html import format_html
from unfold.admin import ModelAdmin

from .models import CoreValue, HeroSlide, Illustrated, ProcessStep, SiteSettings, Strength


class VisibilityFilter(admin.SimpleListFilter):
    title = "Publication"
    parameter_name = "visibility"

    def lookups(self, request, model_admin):
        return (("live", "Published"), ("draft", "Draft"), ("scheduled", "Scheduled"),
                ("hidden", "Hidden by parent"))

    def queryset(self, request, queryset):
        if self.value() == "live":
            return queryset.filter(live=True)
        if self.value() == "draft":
            return queryset.filter(is_published=False)
        if self.value() == "scheduled":
            return queryset.filter(is_published=True, publish_at__gt=timezone.now())
        if self.value() == "hidden":
            return queryset.filter(live=False, is_published=True, publish_at__lte=timezone.now())
        return queryset


class ImagePreview:
    @admin.display(description="Preview")
    def preview(self, obj):
        if obj and obj.image_url:
            return format_html(
                '<img class="ne-thumb" src="{}" alt="{}" loading="lazy">',
                obj.image_url, obj.image_alt,
            )
        return "—"


@admin.register(HeroSlide, CoreValue, ProcessStep, Strength)
class EditorialAdmin(ImagePreview, ModelAdmin):
    list_display = ("title", "publication", "position", "publish_at", "updated_at")
    list_filter = (VisibilityFilter,)
    list_per_page = 20
    ordering = ("position", "pk")
    search_fields = ("title", "slug", "description")
    prepopulated_fields = {"slug": ("title",)}
    readonly_fields = ("created_at", "updated_at")
    actions = ("publish", "unpublish")

    image_parent = None

    def get_queryset(self, request):
        visible = self.model.objects.published().filter(pk=OuterRef("pk"))
        if self.image_parent:
            parent = self.model._meta.get_field(self.image_parent)
            visible = visible.filter(**{
                parent.name + "__in": parent.related_model.objects.published()
            })
        return super().get_queryset(request).annotate(live=Exists(visible))

    def get_list_display(self, request):
        fields = super().get_list_display(request)
        return (*fields, "preview") if issubclass(self.model, Illustrated) else fields

    @admin.display(ordering="live")
    def publication(self, obj):
        if not obj.is_published:
            return "Draft"
        if obj.publish_at > timezone.now():
            return "Scheduled"
        return "Published" if obj.live else "Hidden by parent"

    def has_publish_permission(self, request):
        user = request.user
        if not super().has_change_permission(request):
            return False
        if user.has_perm("core.publish_content"):
            return True
        if self.model._meta.app_label == "projects":
            return user.has_perm("projects.publish_projects")
        return self.model != SiteSettings and user.has_perm("core.publish_editorial")

    def has_change_permission(self, request, obj=None):
        if obj and obj.is_published and not self.has_publish_permission(request):
            return False
        return super().has_change_permission(request, obj)

    def has_delete_permission(self, request, obj=None):
        return self.has_publish_permission(request) and super().has_delete_permission(request, obj)

    def get_readonly_fields(self, request, obj=None):
        fields = super().get_readonly_fields(request, obj)
        if issubclass(self.model, Illustrated):
            fields = (*fields, "preview")
        if not self.has_publish_permission(request):
            return (*fields, "is_published", "publish_at")
        return fields

    def get_actions(self, request):
        actions = super().get_actions(request)
        actions.pop("delete_selected", None)
        return actions

    def set_publication(self, request, queryset, enabled):
        records = self.model.objects.select_for_update().filter(
            pk__in=queryset.values("pk")
        ).exclude(is_published=enabled).order_by("pk")
        count = 0
        try:
            with transaction.atomic():
                for obj in records:
                    obj.is_published = enabled
                    obj.save()
                    self.log_change(request, obj, "Enabled publication" if enabled else "Set draft")
                    count += 1
        except ValidationError as error:
            self.message_user(
                request, f"No changes saved. {obj.title} — {' '.join(error.messages)}",
                messages.ERROR,
            )
            return
        self.message_user(request, f"Updated {count} records.", messages.SUCCESS)

    @admin.action(permissions=["publish"], description="Publish selected, respecting scheduled dates")
    def publish(self, request, queryset):
        self.set_publication(request, queryset, True)

    @admin.action(permissions=["publish"], description="Return selected to draft")
    def unpublish(self, request, queryset):
        self.set_publication(request, queryset, False)

    def get_fieldsets(self, request, obj=None):
        groups = (
            ("Identity", ("title", "slug", "description", "position")),
            ("Media", ("preview", "image", "bundled_image", "image_alt", "image_credit",
                       "rights_confirmed")),
            ("Search", ("seo_title", "meta_description")),
            ("Publication", ("is_published", "publish_at", "created_at", "updated_at")),
        )
        available = self.get_fields(request, obj)
        used = {field for _, fields in groups for field in fields}
        other = [name for name in available if name not in used]
        result = []
        for title, names in groups:
            fields = [name for name in names if name in available]
            if fields:
                result.append((title, {"fields": fields}))
        if other:
            result.insert(1, ("Details", {"fields": other}))
        return result


@admin.register(SiteSettings)
class SiteAdmin(EditorialAdmin):
    actions = None

    def has_add_permission(self, request):
        return super().has_add_permission(request) and not SiteSettings.objects.exists()

    def has_delete_permission(self, request, obj=None):
        return False