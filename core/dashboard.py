"""Permission-aware Unfold dashboard. Only safe list fields leave this module."""
from django.contrib import admin
from django.contrib.auth.models import Group, User
from django.db.models import Value
from django.http import HttpRequest
from django.urls import reverse
from django.utils import timezone

from demo.models import Sample
from blog.models import Article, Category, Tag
from inquiries.models import ConsultationRequest, Inquiry
from projects.models import Project, ProjectCategory, ProjectImage
from services.models import Service, ServiceImage
from team.models import Advisor, Department, TeamMember

from .models import Content, CoreValue, HeroSlide, ProcessStep, SiteSettings, Strength

SECTIONS = (
    ("Inbox", (
        (Inquiry, "Inquiries", "inbox"),
        (ConsultationRequest, "Consultations", "event"),
    )),
    ("Portfolio", (
        (Project, "Projects", "apartment"),
        (ProjectImage, "Gallery images", "photo_library"),
        (ProjectCategory, "Project categories", "category"),
    )),
    ("Practice", (
        (Service, "Services", "architecture"),
        (ServiceImage, "Service images", "image"),
        (TeamMember, "Team members", "groups"),
        (Department, "Departments", "account_tree"),
        (Advisor, "Advisors", "person"),
    )),
    ("Website", (
        (SiteSettings, "Site settings", "tune"),
        (HeroSlide, "Hero slides", "panorama"),
        (CoreValue, "Core values", "interests"),
        (ProcessStep, "Process steps", "format_list_numbered"),
        (Strength, "Client reasons", "verified"),
    )),
    ("Journal", (
        (Article, "Articles", "article"),
        (Category, "Blog categories", "folder"),
        (Tag, "Tags", "sell"),
    )),
    ("Access", (
        (User, "Users", "manage_accounts"),
        (Group, "Groups", "admin_panel_settings"),
    )),
)


def link(model, action="changelist", pk=None) -> str:
    name = model._meta.label_lower.replace(".", "_")
    return reverse(f"admin:{name}_{action}", args=[pk] if pk else None)


def visible(request: HttpRequest, model) -> bool:
    return admin.site.is_registered(model) and admin.site.get_model_admin(
        model
    ).has_view_permission(request)


def navigation(request: HttpRequest) -> list:
    groups = [{"items": [{
        "title": "Overview", "icon": "space_dashboard",
        "link": reverse("admin:index"), "active": request.path == reverse("admin:index"),
    }]}]
    for section, entries in SECTIONS:
        items = [
            {"title": title, "icon": icon, "link": link(model)}
            for model, title, icon in entries if visible(request, model)
        ]
        if items:
            groups.append({"title": section, "items": items})
    if visible(request, Sample):
        groups.append({"title": "Local preview", "items": [dict(
            title="Demonstration content", icon="science", link=link(Sample),
        )]})
    return groups


def recent_content(request: HttpRequest) -> list:
    allowed = {
        model._meta.label_lower: model
        for _, entries in SECTIONS for model, _, _ in entries
        if issubclass(model, Content) and visible(request, model)
    }
    queries = [
        model.objects.order_by().annotate(kind=Value(key)).values(
            "id", "title", "updated_at", "kind", "is_published", "publish_at",
        )
        for key, model in allowed.items()
    ]
    if not queries:
        return []
    combined = queries[0].union(*queries[1:], all=True) if len(queries) > 1 else queries[0]
    rows = combined.order_by("-updated_at", "kind", "-id")[:6]
    return [
        {**row, "type": allowed[row["kind"]]._meta.verbose_name.capitalize(),
         "state": ("Draft" if not row["is_published"] else
                   "Scheduled" if row["publish_at"] > timezone.now() else ""),
         "url": link(allowed[row["kind"]], "change", row["id"])}
        for row in rows
    ]


def overview(request: HttpRequest, context: dict) -> dict:
    stats = []
    for model, label, icon, queryset, query in (
        (Project, "Published projects", "apartment", Project.objects.published(), "?visibility=live"),
        (Service, "Total services", "architecture", Service.objects.all(), ""),
        (TeamMember, "Team members", "groups", TeamMember.objects.all(), ""),
        (Inquiry, "Unread inquiries", "mark_email_unread",
         Inquiry.objects.filter(is_read=False), "?is_read__exact=0"),
    ):
        if visible(request, model):
            stats.append({
                "label": label, "count": queryset.count(),
                "icon": icon, "url": link(model) + query,
            })

    quick = []
    for model, label in ((Project, "New project"), (Article, "New article"),
                         (Service, "New service"), (TeamMember, "Add team member")):
        if admin.site.get_model_admin(model).has_add_permission(request):
            quick.append((label, link(model, "add"), "add"))
    for model, label in ((Inquiry, "View inquiries"), (ConsultationRequest, "Consultations")):
        if visible(request, model):
            quick.append((label, link(model), "arrow_forward"))

    inbox = visible(request, Inquiry)
    recent = Inquiry.objects.only("id", "created_at", "status", "is_read")[:5] if inbox else ()
    context.update({
        "title": "Overview", "today": timezone.localdate(), "stats": stats,
        "quick": quick, "show_inbox": inbox, "recent": recent,
        "updates": recent_content(request),
        "show_updates": any(
            issubclass(model, Content) and visible(request, model)
            for _, entries in SECTIONS for model, _, _ in entries
        ),
    })
    return context