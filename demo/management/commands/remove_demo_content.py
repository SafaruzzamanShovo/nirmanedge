from django.conf import settings
from django.core.management.base import BaseCommand, CommandError
from django.db import transaction

from demo.models import Picture, Sample


class Command(BaseCommand):
    help = "Remove only isolated demonstration entries, keeping all files."

    def add_arguments(self, parser):
        group = parser.add_mutually_exclusive_group(required=True)
        group.add_argument("--dry-run", action="store_true")
        group.add_argument("--confirm", action="store_true")

    @transaction.atomic
    def handle(self, dry_run, confirm, **options):
        self.stdout.write(f"{Sample.objects.count()} entries, {Picture.objects.count()} pictures")
        if dry_run:
            self.stdout.write("Dry run. No changes.")
            return
        if not settings.DEBUG or not confirm:
            raise CommandError("Requires local development and --confirm.")
        Sample.objects.all().delete()
        self.stdout.write("Removed demonstration records. All files retained.")
