import os
import subprocess
from unittest import skipUnless

from django.conf import settings
from django.contrib.auth.models import Group, User
from django.contrib.staticfiles.testing import StaticLiveServerTestCase
from django.core.management import call_command
from django.test import override_settings

from inquiries.models import Inquiry


@skipUnless(os.getenv("RUN_BROWSER_TESTS"), "Set RUN_BROWSER_TESTS=1 for local Chrome")
@override_settings(INQUIRY_NOTIFY_TO="")
class BrowserTests(StaticLiveServerTestCase):
    host = "127.0.0.1"

    def test_admin_pages(self):
        call_command("seed_nirmanedge", verbosity=0)
        call_command("setup_roles", verbosity=0)
        staff = User.objects.create_user("preview", is_staff=True)
        staff.groups.add(Group.objects.get(name="Administrator"))
        Inquiry.objects.create(name="Test", email="test@example.org", message="Example message.")
        self.client.force_login(staff)
        subprocess.run(
            ["node", "tests/admin.mjs"], cwd=settings.BASE_DIR,
            input=self.client.cookies[settings.SESSION_COOKIE_NAME].value, text=True,
            env=dict(os.environ, SITE_URL=self.live_server_url), check=True, timeout=90,
        )

    def test_matrix(self):
        call_command("seed_nirmanedge", verbosity=0)
        with self.settings(ALLOW_INDEXING=True, PUBLIC_ORIGIN=self.live_server_url):
            subprocess.run(
                ["node", "tests/matrix.mjs"], cwd=settings.BASE_DIR,
                env=dict(os.environ, SITE_URL=self.live_server_url, DJANGO_TEST_SERVER="1"),
                check=True, timeout=300,
            )
        self.assertFalse(Inquiry.objects.exists())

    def test_motion(self):
        call_command("seed_nirmanedge", verbosity=0)
        subprocess.run(
            ["node", "tests/motion.mjs"], cwd=settings.BASE_DIR,
            env=dict(os.environ, SITE_URL=self.live_server_url), check=True, timeout=90,
        )

    def test_public_pages(self):
        call_command("seed_nirmanedge", verbosity=0)
        env = dict(os.environ, SITE_URL=self.live_server_url, DJANGO_TEST_SERVER="1")
        subprocess.run(
            ["node", "tests/preview.mjs"], env=env, cwd=settings.BASE_DIR,
            check=True, timeout=240,
        )
        self.assertEqual(Inquiry.objects.count(), 3)