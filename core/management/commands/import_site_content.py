"""Bring an existing database up to the live-site copy without touching edits."""
from django.core.management.base import BaseCommand
from django.db import transaction

from core.content import ADVISOR, PEOPLE, PREVIOUS_SITE, SITE, STRENGTHS, VALUES
from core.models import CoreValue, SiteSettings, Strength
from projects.content import PREVIOUS_SUMMARIES as PREVIOUS_PROJECTS, PROJECTS
from projects.models import Project
from services.content import PREVIOUS_SUMMARIES, SERVICES
from services.models import Service
from team.models import Advisor, TeamMember


class Command(BaseCommand):
    help = "Fill blank fields and earlier seed wording with the copy from the live website."

    def fill(self, obj, values: dict, previous: dict | None = None) -> bool:
        """Replace a value only while it is blank or still equal to earlier seed text."""
        previous = previous or {}
        changed = False
        for field, value in values.items():
            current = getattr(obj, field)
            if value and current != value and (not current or current == previous.get(field)):
                setattr(obj, field, value)
                changed = True
        if changed:
            obj.save()
            self.count += 1
        return changed

    def portrait(self, person, key: str) -> None:
        if person.image or person.bundled_image:
            return
        person.bundled_image = key
        person.image_alt = f"Portrait of {person.title}"
        person.rights_confirmed = True
        person.save()
        self.count += 1

    @transaction.atomic
    def handle(self, *args, **options):
        self.count = 0
        if site := SiteSettings.objects.first():
            self.fill(site, SITE, PREVIOUS_SITE)
        for title, text in VALUES:
            value = CoreValue.objects.filter(seed_key=title.lower()).first()
            # A described draft is an editorial decision, so leave its visibility alone.
            if value and not value.description:
                value.is_published = True
                self.fill(value, {"description": text})
        for i, (title, text) in enumerate(STRENGTHS):
            key = title.lower().replace(" ", "-")
            _, created = Strength.objects.get_or_create(seed_key=key, defaults={
                "title": title, "slug": key, "description": text,
                "position": i, "is_published": True,
            })
            self.count += created
        for item in SERVICES:
            if service := Service.objects.filter(seed_key=item.slug).first():
                self.fill(service, {"description": item.summary},
                          {"description": PREVIOUS_SUMMARIES[item.slug]})
        for item in PROJECTS:
            if project := Project.objects.filter(seed_key=item.slug).first():
                self.fill(project, {"description": item.summary},
                          {"description": PREVIOUS_PROJECTS[item.slug]})
        for key, (portrait, education) in PEOPLE.items():
            if person := TeamMember.objects.filter(seed_key=key).first():
                self.fill(person, {"description": education})
                self.portrait(person, portrait)
        if advisor := Advisor.objects.filter(seed_key="advisor").first():
            self.fill(advisor, ADVISOR)
            self.portrait(advisor, "sharifullah-ahmed")
        self.stdout.write(self.style.SUCCESS(f"Updated {self.count} records."))
