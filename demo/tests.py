from io import StringIO

from django.contrib.auth import get_user_model
from django.core.management import call_command, CommandError
from django.test import TestCase, override_settings
from django.urls import path

from projects.models import Project
from services.models import Service
from team.models import TeamMember
from . import views
from .models import Picture, Sample


class PreviewTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        call_command("seed_nirmanedge", stdout=StringIO())
        with override_settings(DEBUG=True):
            call_command("seed_demo_content", stdout=StringIO())

    @override_settings(DEBUG=True)
    def test_reseed_does_not_reverse_edits(self):
        item = Sample.objects.get(slug="brick-veil-house")
        item.title = "Edited privately"
        item.is_published = False
        item.save()
        call_command("seed_demo_content", stdout=StringIO())
        item.refresh_from_db()
        self.assertEqual(item.title, "Edited privately")
        self.assertFalse(item.is_published)
        self.assertEqual(Sample.objects.count(), 37)
        self.assertEqual(Picture.objects.count(), 61)
        call_command("audit_demo_content", stdout=StringIO())

    @override_settings(DEBUG=True)
    def test_removal_is_scoped(self):
        counts = [m.objects.count() for m in (Project, Service, TeamMember)]
        with self.assertRaises(CommandError):
            call_command("remove_demo_content", stdout=StringIO())
        call_command("remove_demo_content", dry_run=True, stdout=StringIO())
        self.assertEqual(Sample.objects.count(), 37)
        call_command("remove_demo_content", confirm=True, stdout=StringIO())
        self.assertFalse(Picture.objects.exists())
        self.assertEqual(counts, [m.objects.count() for m in (Project, Service, TeamMember)])
        self.assertEqual(Project.objects.get(slug="kamal-palace").status, "proposed")

    @override_settings(DEMO_MODE=False, ALLOW_INDEXING=True, PUBLIC_ORIGIN="https://testserver")
    def test_public_boundary(self):
        self.assertFalse(Sample.objects.visible().exists())
        for url in ("/", "/blog", "/project?q=Brick", "/team", "/sitemap.xml",
                    "/services/structural-design"):
            response = self.client.get(url)
            self.assertNotContains(response, "/demo/")
            self.assertNotContains(response, "Brick Veil House")
        for url in ("/demo/brick-veil-house/", "/demo/art/1/full/"):
            self.assertEqual(self.client.get(url).status_code, 404)

    @override_settings(DEBUG=False, DEMO_MODE=True)
    def test_no_production_override(self):
        self.assertFalse(Sample.objects.visible().exists())
        with self.assertRaises(CommandError):
            call_command("seed_demo_content")

    @override_settings(DEBUG=True, DEMO_MODE=True, ROOT_URLCONF="demo.tests")
    def test_draft_protection(self):
        item = Sample.objects.get(slug="brick-veil-house")
        image = item.pictures.first()
        path = f"/demo/art/{image.pk}/full/"
        response = self.client.get(path)
        self.assertEqual(response.status_code, 200)
        # Reading to the end closes the file. Calling close() would also drop the test connection.
        self.assertTrue(b"".join(response.streaming_content))
        item.is_published = False
        item.save()
        self.assertEqual(self.client.get(path).status_code, 404)
        self.assertEqual(self.client.get(item.get_absolute_url()).status_code, 404)

    @override_settings(DEBUG=True)
    def test_admin_boundary(self):
        from django.conf import settings
        from django.contrib import admin

        self.assertEqual(admin.site.is_registered(Sample), settings.DEMO_MODE)
        if not settings.DEMO_MODE:
            return
        user = get_user_model().objects.create_user("preview-reviewer", is_staff=True)
        self.client.force_login(user)
        url = "/admin/demo/sample/"
        self.assertEqual(self.client.get(url).status_code, 403)
        user.is_superuser = True
        user.save()
        self.assertContains(self.client.get(url + "?kind=person"), "Raisa Karim")
        sample = Sample.objects.get(slug="raisa-karim")
        response = self.client.get(f"{url}{sample.pk}/change/")
        self.assertContains(response, "pictures-0-image")
        frame = sample.pictures.first()
        payload = {
            "title": "A revised profile", "category": sample.category, "role": sample.role,
            "summary": sample.summary, "body": sample.body, "scope": sample.scope,
            "position": sample.position, "content_source": sample.content_source,
            "is_published": "on", "pictures-TOTAL_FORMS": "1", "pictures-INITIAL_FORMS": "1",
            "pictures-0-id": frame.pk, "pictures-0-sample": sample.pk,
            "pictures-0-position": "0", "pictures-0-image_alt": "Replacement portrait",
            "pictures-0-image_source": "Synthetic test", "pictures-0-rights_confirmed": "on",
        }
        from io import BytesIO
        from tempfile import TemporaryDirectory
        from pathlib import Path
        from django.core.files.uploadedfile import SimpleUploadedFile
        from django.core.files.storage import FileSystemStorage
        from unittest.mock import patch
        from PIL import Image

        buffer = BytesIO()
        Image.new("RGB", (60, 60)).save(buffer, "PNG")
        payload["pictures-0-image"] = SimpleUploadedFile("test.png", buffer.getvalue(), "image/png")
        with TemporaryDirectory() as directory, patch.object(
            Picture._meta.get_field("image"), "storage", FileSystemStorage(location=directory)
        ):
            response = self.client.post(f"{url}{sample.pk}/change/", payload)
            self.assertEqual(response.status_code, 302)
            sample.refresh_from_db()
            frame.refresh_from_db()
            self.assertEqual(sample.title, "A revised profile")
            self.assertTrue(frame.path().is_relative_to(Path(directory)))
            self.assertTrue(frame.path().exists())

    def test_nonlocal_preview_is_denied(self):
        from .middleware import LocalPreview
        from django.test import RequestFactory

        req = RequestFactory().get("/", REMOTE_ADDR="192.0.2.1")
        self.assertEqual(LocalPreview(lambda _: None)(req).status_code, 403)


urlpatterns = [
    path("demo/art/<int:pk>/<str:size>/", views.artwork, name="demo-art"),
    path("demo/<slug:slug>/", views.detail, name="demo-detail"),
]
