from django.conf import settings
from django.contrib import admin
from django.forms import BaseInlineFormSet
from django.core.exceptions import ValidationError
from django import forms
from django.db import models
from django.urls import reverse
from django.utils.html import format_html
from unfold.admin import ModelAdmin, TabularInline

from .models import Picture, Sample


class GalleryForms(BaseInlineFormSet):
    def clean(self):
        super().clean()
        if self.instance.is_published and not any(
            f.cleaned_data.get("position") == 0 and not f.cleaned_data.get("DELETE")
            for f in self.forms
        ):
            raise ValidationError("A visible demonstration needs a cover at position zero.")


class Frames(TabularInline):
    model = Picture
    formset = GalleryForms
    readonly_fields = ("thumbnail", "asset")

    @admin.display(description="Demo preview")
    def thumbnail(self, obj):
        if obj and obj.pk and obj.sample.is_published:
            return format_html('<img width="118" src="{}" alt="{}">',
                               reverse("demo-art", args=[obj.pk, "small"]), obj.image_alt)
        return "Draft"

    formfield_overrides = {models.ImageField: {"widget": forms.FileInput}}
    extra = 0


class SampleAdmin(ModelAdmin):
    list_display = ("title", "kind", "category", "is_published", "position", "is_featured")
    list_filter = ("kind", "is_published", "is_featured", "category")
    search_fields = ("title", "summary", "content_source")
    inlines = (Frames,)
    filter_horizontal = ("services",)
    list_per_page = 25

    def get_queryset(self, request):
        return super().get_queryset(request).prefetch_related("pictures")

    def get_readonly_fields(self, request, obj=None):
        return ("kind", "slug") if obj else ()

    def has_delete_permission(self, request, obj=None):
        return False


if settings.DEMO_MODE and settings.DEBUG:
    admin.site.register(Sample, SampleAdmin)
