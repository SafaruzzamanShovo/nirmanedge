"""Prepare the database during a deployment. Safe to repeat on every release."""
import os

from django.contrib.auth import get_user_model
from django.contrib.auth.password_validation import validate_password
from django.core.exceptions import ValidationError
from django.core.management import call_command
from django.core.management.base import BaseCommand, CommandError

from core.models import SiteSettings


class Command(BaseCommand):
    help = "Migrate, add the starting content to an empty site and create the first administrator."

    def handle(self, *args, **options):
        if os.environ.get("VERCEL_ENV", "production") != "production":
            self.stdout.write("Preview build. The database is left alone.")
            return
        call_command("migrate", interactive=False, verbosity=1)
        # Only an empty site gets content, so nothing an editor deletes comes back.
        if not SiteSettings.objects.exists():
            call_command("seed_nirmanedge")
        call_command("setup_roles")
        self.first_administrator()

    def first_administrator(self) -> None:
        users = get_user_model()
        if users.objects.filter(is_superuser=True).exists():
            return
        name = os.environ.get("ADMIN_USERNAME", "")
        password = os.environ.get("ADMIN_PASSWORD", "")
        if not name or not password:
            self.stdout.write("No administrator yet. Set ADMIN_USERNAME and ADMIN_PASSWORD.")
            return
        try:
            validate_password(password, users(username=name))
        except ValidationError as error:
            raise CommandError("ADMIN_PASSWORD: " + " ".join(error.messages)) from error
        users.objects.create_superuser(name, os.environ.get("ADMIN_EMAIL", ""), password)
        self.stdout.write(self.style.SUCCESS("Created the first administrator."))
