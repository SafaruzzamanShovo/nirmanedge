from urllib.parse import quote

from django.contrib import admin
from django.db import transaction
from django.utils.html import format_html
from unfold.admin import ModelAdmin

from .models import ConsultationRequest, Inquiry


@admin.register(Inquiry, ConsultationRequest)
class SubmissionAdmin(ModelAdmin):
    list_display = ("id", "is_read", "status", "created_at", "updated_at")
    list_filter = ("is_read", "status", "created_at")
    search_fields = ("id__exact",)
    search_help_text = "Search by numeric reference only."
    ordering = ("-created_at", "-pk")
    list_per_page = 20
    actions = ("mark_read", "mark_unread")

    def has_add_permission(self, request):
        return False

    def get_readonly_fields(self, request, obj=None):
        return ["reply", *(field.name for field in self.model._meta.fields
                           if field.name not in ("status", "is_read"))]

    @admin.display(description="Reply")
    def reply(self, obj):
        return format_html(
            '<a class="ne-reply" href="mailto:{}?subject={}">Reply by email</a>',
            quote(obj.email), quote("Your message to NirmanEdge"),
        )

    @transaction.atomic
    def set_read(self, request, queryset, value):
        count = 0
        for obj in queryset.select_for_update().exclude(is_read=value).order_by("pk"):
            obj.is_read = value
            obj.save(update_fields=["is_read", "updated_at"])
            self.log_change(request, obj, "Marked read" if value else "Marked unread")
            count += 1
        self.message_user(request, f"Updated {count} records.")

    @admin.action(permissions=["change"], description="Mark selected as read")
    def mark_read(self, request, queryset):
        self.set_read(request, queryset, True)

    @admin.action(permissions=["change"], description="Mark selected as unread")
    def mark_unread(self, request, queryset):
        self.set_read(request, queryset, False)