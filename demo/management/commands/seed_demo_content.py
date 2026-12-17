import json
from pathlib import Path

from django.conf import settings
from django.core.management.base import BaseCommand, CommandError
from django.db import transaction

from demo.models import Picture, Sample
from services.models import Service


class Command(BaseCommand):
    help = "Add missing demo entries without changing existing entries or photographs."

    @transaction.atomic
    def handle(self, **options):
        if not settings.DEBUG:
            raise CommandError("Local development only.")
        services = {s.seed_key or s.slug: s for s in Service.objects.all()}
        created = 0
        for filename in ("service.json", "other.json"):
            path = Path(settings.BASE_DIR) / "demo" / filename
            for row in json.loads(path.read_text(encoding="utf8")):
                pictures = row.pop("pictures")
                links = row.pop("services", [])
                slug = row.pop("slug")
                if Sample.objects.filter(slug=slug).exists():
                    continue
                if missing := set(links).difference(services):
                    raise CommandError(f"Missing service records {sorted(missing)}")
                sample = Sample.objects.create(slug=slug, is_published=True, **row)
                sample.services.set([services[key] for key in links])
                for pos, (key, alt) in enumerate(pictures):
                    frame = Picture.objects.create(
                        sample=sample, position=pos, image_alt=alt, asset=key,
                        rights_confirmed=True,
                    )
                    if not all(frame.path(size).is_file() for size in (False, True)):
                        raise CommandError(f"Missing artwork for {key}")
                created += 1
        self.stdout.write(f"Added {created} demo entries.")
