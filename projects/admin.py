from django import forms
from django.contrib import admin, messages
from django.core.exceptions import ValidationError
from django.urls import reverse
from unfold.admin import StackedInline
from unfold.widgets import UnfoldAdminFileFieldWidget, UnfoldBooleanWidget

from core.admin import EditorialAdmin, FriendlyForm, PlainWords, VisibilityFilter
from core.models import validate_image
from services.models import Service

from .models import Project, ProjectCategory, ProjectImage


class SeveralFiles(UnfoldAdminFileFieldWidget):
    allow_multiple_selected = True


class SeveralPhotos(forms.FileField):
    widget = SeveralFiles

    def clean(self, data, initial=None):
        photos = [super(SeveralPhotos, self).clean(item, initial) for item in data or ()]
        for photo in photos:
            try:
                validate_image(photo)
            except ValidationError as error:
                raise ValidationError(f"{photo.name}: {' '.join(error.messages)}") from error
        return photos


class ProjectForm(FriendlyForm):
    new_photos = SeveralPhotos(
        label="Add photos", required=False,
        help_text="Choose several at once. They are added after the photos below. "
                  "You can change each caption and the order afterwards.",
    )
    new_photos_allowed = forms.BooleanField(
        label="We have permission to use these photos", required=False, widget=UnfoldBooleanWidget,
    )

    def clean(self):
        data = super().clean()
        if data.get("new_photos") and not data.get("new_photos_allowed"):
            self.add_error("new_photos_allowed", "Tick this to add the photos.")
        return data


class PhotoForm(FriendlyForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        if not self.instance.pk:
            self.initial["is_published"] = True


class GalleryInline(PlainWords, StackedInline):
    model = ProjectImage
    form = PhotoForm
    extra = 0
    verbose_name = "photo"
    verbose_name_plural = "Photos"
    collapsible = True
    ordering = ("position", "pk")
    ordering_field = "position"
    readonly_fields = ("preview",)
    fields = (
        "preview", "title", "image", "image_alt", "rights_confirmed", "is_published",
        "position", "bundled_image", "image_credit", "publish_at",
    )


@admin.register(Project)
class ProjectAdmin(EditorialAdmin):
    has_page = True
    list_display = ("title", "status", "year", "category", "publication", "position", "updated_at")
    list_select_related = ("category",)
    list_filter = (VisibilityFilter, "status", "category", "year")
    search_fields = (*EditorialAdmin.search_fields, "location", "project_type")

    def view_on_site(self, obj):
        return reverse("core:project", args=[obj.slug])

    def get_form(self, request, obj=None, change=False, **kwargs):
        # Draft-only editors have no gallery, so they get no photo fields either.
        kwargs["form"] = ProjectForm if self.has_publish_permission(request) else FriendlyForm
        return super().get_form(request, obj, change=change, **kwargs)

    def extra_groups(self, available):
        return [("Add photos", ("new_photos", "new_photos_allowed"), ())]

    def save_related(self, request, form, formsets, change):
        super().save_related(request, form, formsets, change)
        project = form.instance
        photos = form.cleaned_data.get("new_photos") or ()
        last = project.images.order_by("-position").values_list("position", flat=True).first()
        start = 0 if last is None else last + 1
        for number, photo in enumerate(photos, start=start):
            caption = f"View {number + 1}"
            ProjectImage.objects.create(
                project=project, title=caption, position=number, image=photo,
                image_alt=f"{project.title}, {caption.lower()}"[:250],
                rights_confirmed=True, is_published=True,
            )
        if photos:
            self.message_user(request, f"Added {len(photos)} photos.", messages.SUCCESS)

    def get_inlines(self, request, obj):
        return [GalleryInline] if self.has_publish_permission(request) else []

    def formfield_for_manytomany(self, db_field, request, **kwargs):
        if db_field.name == "services" and not request.user.has_perm("services.view_service"):
            kwargs["queryset"] = Service.objects.published()
        return super().formfield_for_manytomany(db_field, request, **kwargs)

    def get_exclude(self, request, obj=None):
        hidden = list(super().get_exclude(request, obj) or ())
        if obj and not request.user.has_perm("services.view_service"):
            if obj.services.exclude(pk__in=Service.objects.published()).exists():
                hidden.append("services")
        return hidden or None


@admin.register(ProjectImage)
class GalleryAdmin(EditorialAdmin):
    image_parent = "project"
    list_filter = (VisibilityFilter, "project")
    list_select_related = ("project",)
    list_display = ("title", "project", "publication", "position", "updated_at")

    def view_on_site(self, obj):
        return reverse("core:project", args=[obj.project.slug])


@admin.register(ProjectCategory)
class CategoryAdmin(EditorialAdmin):
    shown_on = "projects"
