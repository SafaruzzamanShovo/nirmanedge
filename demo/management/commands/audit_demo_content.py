from django.conf import settings
from django.core.exceptions import ValidationError
from django.core.management.base import BaseCommand, CommandError
from PIL import Image

from demo.models import Sample


class Command(BaseCommand):
    help = "Check the isolated demo collection and its local images."

    def handle(self, **options):
        self.stdout.write(f"Demo mode {settings.DEMO_MODE}")
        errors = []
        for kind in Sample.Kind:
            rows = Sample.objects.filter(kind=kind).prefetch_related("pictures", "services")
            drafts = 0
            count = 0
            for row in rows:
                count += 1
                drafts += int(not row.is_published)
                pictures = list(row.pictures.all())
                try:
                    row.full_clean()
                    if row.is_published and (not pictures or pictures[0].position != 0):
                        errors.append(f"{row.pk} missing cover")
                    if kind == "service" and row.services.count() != 1:
                        errors.append(f"{row.pk} expected one service")
                    for pic in pictures:
                        pic.full_clean()
                        for small in (False, True):
                            with Image.open(pic.path(small)) as im:
                                im.verify()
                except (OSError, ValidationError, ValueError, SyntaxError):
                    errors.append(f"{row.pk} invalid fields or media")
            self.stdout.write(f"{kind.label} {count} ({drafts} draft)")
        if errors:
            raise CommandError(", ".join(errors))
        self.stdout.write("Demo audit passed.")
