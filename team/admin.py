from django.contrib import admin

from core.admin import EditorialAdmin, VisibilityFilter

from .models import Advisor, Department, TeamMember


@admin.register(TeamMember)
class MemberAdmin(EditorialAdmin):
    list_filter = (VisibilityFilter, "department")
    list_select_related = ("department",)
    list_display = ("title", "role", "department", "publication", "position", "updated_at")
    search_fields = (*EditorialAdmin.search_fields, "role", "department__title")


admin.site.register((Advisor, Department), EditorialAdmin)
