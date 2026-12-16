from django.contrib.auth.models import Group, Permission
from django.core.management.base import BaseCommand
from django.db import transaction
from django.db.models import Q


class Command(BaseCommand):
    help = "Create missing staff groups without altering memberships or existing grants."

    @transaction.atomic
    def handle(self, *args, **options):
        editorial = Permission.objects.filter(
            content_type__app_label__in=("core", "services", "projects", "team", "blog"),
        )
        drafts = editorial.filter(
            Q(codename__startswith="view_") | Q(codename__startswith="add_")
            | Q(codename__startswith="change_")
        )
        inbox = Permission.objects.filter(
            content_type__app_label="inquiries",
            content_type__model__in=("inquiry", "consultationrequest"),
        ).filter(Q(codename__startswith="view_") | Q(codename__startswith="change_"))
        content = drafts.exclude(
            content_type__app_label="projects",
        ).exclude(content_type__model="sitesettings")
        portfolio = drafts.filter(content_type__app_label="projects")
        for name, permissions in (
            ("Administrator", editorial | inbox),
            ("Content Manager", content | editorial.filter(codename="publish_editorial")),
            ("Project Manager", portfolio | editorial.filter(codename="publish_projects")),
            ("Inquiry Manager", inbox),
            # Preserve the original draft-only and publishing workflows.
            ("Editors", drafts), ("Publishers", editorial), ("Inquiry handlers", inbox),
        ):
            group, created = Group.objects.get_or_create(name=name)
            if created:
                group.permissions.set(permissions)
                self.stdout.write(f"Created {name}")