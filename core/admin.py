from django import forms
from django.contrib import admin, messages
from django.core.exceptions import ValidationError
from django.db import transaction
from django.db.models import Exists, Max, OuterRef
from django.urls import reverse
from django.utils import timezone
from django.utils.html import format_html
from unfold.admin import ModelAdmin

from .models import CoreValue, HeroSlide, Illustrated, ProcessStep, SiteSettings, Strength
from .wording import wording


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


LONG_TEXT = {"body", "about_text", "experience"}


class FriendlyForm(forms.ModelForm):
    """Fill in what an editor should not have to think about."""

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        if "slug" in self.fields:
            self.fields["slug"].required = False

    def clean(self):
        data = super().clean()
        if (data.get("image") or data.get("bundled_image")) and not data.get("image_alt", "").strip():
            data["image_alt"] = (data.get("title") or "")[:250]
        return data


class PlainWords:
    """Labels and hints from core/wording.py, plus a preview of the current picture."""

    def formfield_for_dbfield(self, db_field, request, **kwargs):
        field = super().formfield_for_dbfield(db_field, request, **kwargs)
        words = wording(self.model, db_field.name)
        if field and words:
            field.label, field.help_text = words
        if field and isinstance(field.widget, forms.Textarea):
            field.widget.attrs["rows"] = 14 if db_field.name in LONG_TEXT else 3
        return field

    @admin.display(description="Picture now")
    def preview(self, obj):
        if obj and obj.image_url:
            return format_html(
                '<img class="ne-thumb" src="{}" alt="{}" loading="lazy">',
                obj.image_url, obj.image_alt,
            )
        return "—"


class EditorialAdmin(PlainWords, ModelAdmin):
    form = FriendlyForm
    ordering_field = "position"
    warn_unsaved_form = True
    list_display = ("title", "publication", "position", "publish_at", "updated_at")
    list_filter = (VisibilityFilter,)
    list_per_page = 20
    ordering = ("position", "pk")
    search_fields = ("title", "slug", "description")
    readonly_fields = ("created_at", "updated_at")
    actions = ("publish", "unpublish")

    image_parent = None
    # Only records with a page of their own need an address and search text.
    has_page = False
    # The public route that shows these records, used by View on site.
    shown_on = "home"

    class Media:
        js = ("office/photos.js",)

    def get_exclude(self, request, obj=None):
        hidden = list(super().get_exclude(request, obj) or ())
        if not self.has_page:
            hidden += ["slug", "seo_title", "meta_description"]
        return hidden or None

    def get_prepopulated_fields(self, request, obj=None):
        return {"slug": ("title",)} if self.has_page else {}

    def get_changeform_initial_data(self, request):
        last = self.model.objects.aggregate(last=Max("position"))["last"]
        return {"is_published": self.has_publish_permission(request),
                "position": 0 if last is None else last + 1,
                **super().get_changeform_initial_data(request)}

    def view_on_site(self, obj):
        return reverse("core:" + self.shown_on)

    def get_changelist_instance(self, request):
        changes = super().get_changelist_instance(request)
        if not self.has_publish_permission(request):
            # The list form has no per-record check, and order is visible on the website.
            changes.list_editable = ()
        return changes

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

    @admin.action(permissions=["publish"], description="Show selected on the website")
    def publish(self, request, queryset):
        self.set_publication(request, queryset, True)

    @admin.action(permissions=["publish"], description="Hide selected from the website")
    def unpublish(self, request, queryset):
        self.set_publication(request, queryset, False)

    def get_fieldsets(self, request, obj=None):
        available = list(self.get_fields(request, obj))
        picture = ("preview", "image", "bundled_image", "image_alt", "image_credit",
                   "rights_confirmed")
        show = ("is_published", "position", "publish_at")
        advanced = ("slug", "seo_title", "meta_description", "created_at", "updated_at")
        if not self.has_page:
            # History shows who changed what and when.
            available = [name for name in available if name not in advanced]
        special = {*picture, *show, *advanced}
        main = [name for name in available if name not in special]
        first = [name for name in ("title", "role", "department", "category", "description")
                 if name in main]
        groups = [(None, first + [name for name in main if name not in first], ())]
        groups += self.extra_groups(available)
        taken = {name for _, names, _ in groups[1:] for name in names}
        groups[0] = (None, [name for name in groups[0][1] if name not in taken], ())
        groups += [("Photo", picture, ()), ("On the website", show, ()),
                   ("Address and Google", advanced, ("collapse",))]
        result = []
        for title, names, classes in groups:
            fields = [name for name in names if name in available]
            if fields:
                result.append((title, {"fields": fields, "classes": classes}))
        return result

    def extra_groups(self, available):
        return []


admin.site.register((HeroSlide, CoreValue, Strength), EditorialAdmin)


@admin.register(ProcessStep)
class StepAdmin(EditorialAdmin):
    shown_on = "why"


@admin.register(SiteSettings)
class SiteAdmin(EditorialAdmin):
    actions = None
    ordering_field = None
    has_page = True

    def get_exclude(self, request, obj=None):
        return ["slug", "position", "publish_at", "seo_title"]

    def get_prepopulated_fields(self, request, obj=None):
        return {}

    def get_fieldsets(self, request, obj=None):
        available = set(self.get_fields(request, obj))
        groups = (
            ("Phone, WhatsApp and address", ("phones", "whatsapp", "email", "address")),
            ("Homepage, top", ("location", "headline", "emphasis", "hero_text",
                               "practice_title", "practice_text")),
            ("Homepage, section headings", ("services_heading", "values_heading", "team_heading",
                                            "strengths_heading")),
            ("About page", ("description", "about_heading", "about_text")),
            ("Other pages", ("services_intro", "team_intro", "why_intro", "contact_heading",
                             "closing_heading", "closing_text")),
            ("Company name and Google", ("title", "brand", "subtitle", "meta_description",
                                         "is_published", "created_at", "updated_at")),
        )
        return [(title, {"fields": [name for name in names if name in available]})
                for title, names in groups]

    def has_add_permission(self, request):
        return super().has_add_permission(request) and not SiteSettings.objects.exists()

    def has_delete_permission(self, request, obj=None):
        return False
