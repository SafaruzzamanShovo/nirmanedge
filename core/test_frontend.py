from datetime import timedelta
from io import BytesIO, StringIO
from tempfile import TemporaryDirectory

from django.core.exceptions import ValidationError
from django.core.files.uploadedfile import SimpleUploadedFile
from django.core.management import call_command
from django.test import RequestFactory, TestCase, override_settings
from django.urls import reverse
from django.utils import timezone
from django.views.defaults import server_error
from PIL import Image

from blog.models import Article, Tag
from core.models import HeroSlide, SiteSettings
from projects.models import Project, ProjectImage
from services.models import Service, ServiceImage
from team.models import Department, TeamMember


class Pages(TestCase):
    @classmethod
    def setUpTestData(cls):
        call_command("seed_nirmanedge", stdout=StringIO())

    def test_pages(self):
        for name in ("home", "about", "why", "blog", "services", "team",
                     "advisor", "contact", "consultation", "projects"):
            with self.subTest(name=name):
                response = self.client.get(reverse(f"core:{name}"))
                self.assertContains(response, "<h1", count=1)
                self.assertNotContains(response, "Development preview")

    def test_detail_pages(self):
        self.assertEqual(Service.objects.count(), 10)
        for name, items in (("service", Service.objects.all()), ("article", Article.objects.all())):
            for item in items:
                response = self.client.get(reverse(f"core:{name}", args=[item.slug]))
                self.assertEqual(response.status_code, 200)
                self.assertEqual(response.context[name], item)
        response = self.client.get("/project/kamal-palace")
        self.assertContains(response, "Proposed")
        self.assertContains(response, "data-caption=", count=5)

    @override_settings(DEBUG=False)
    def test_missing_details_and_error(self):
        for path in ("/services/unknown", "/project/unknown", "/blog/unknown"):
            self.assertContains(self.client.get(path), "Page not found", status_code=404)
        error = server_error(RequestFactory().get("/"))
        self.assertContains(error, "Something went wrong", status_code=500)

    def test_seed_preserves_admin_changes(self):
        service = Service.objects.first()
        service.slug = "renamed"
        service.title = "Edited"
        service.is_published = False
        service.save()
        settings = SiteSettings.objects.get()
        settings.email = "edited@example.com"
        settings.save()
        article = Article.objects.first()
        article.tags.clear()
        project = Project.objects.get()
        project.services.add(service)
        out = StringIO()
        call_command("seed_nirmanedge", stdout=out)
        self.assertIn("Created 0 ", out.getvalue())
        self.assertEqual(Service.objects.get(pk=service.pk).title, "Edited")
        self.assertEqual(SiteSettings.objects.get().email, settings.email)
        self.assertFalse(article.tags.exists())
        self.assertTrue(project.services.filter(pk=service.pk).exists())
        self.assertEqual(Service.objects.count(), 10)
        self.assertEqual(ProjectImage.objects.count(), 5)

    def test_visibility(self):
        for model, prefix in ((Project, "/project/"), (Service, "/services/"), (Article, "/blog/")):
            item = model.objects.first()
            item.is_published = False
            item.save()
            for scheduled in (False, True):
                if scheduled:
                    item.is_published = True
                    item.publish_at = timezone.now() + timedelta(days=2)
                    item.save()
                self.assertNotContains(self.client.get(prefix[:-1]), item.title)
                self.assertEqual(self.client.get(prefix + item.slug).status_code, 404)

    def test_hidden_relations_and_client_privacy(self):
        service = Service.objects.first()
        project = Project.objects.get()
        project.services.add(service)
        project.client_name = "Synthetic client"
        project.save()
        Service.objects.filter(pk=service.pk).update(is_published=False)
        ProjectImage.objects.update(is_published=False)
        response = self.client.get("/project/kamal-palace")
        self.assertNotContains(response, "Synthetic client")
        self.assertNotContains(response, service.title)
        self.assertNotContains(response, "data-caption=")
        self.assertNotContains(self.client.get("/project?q=Synthetic"), project.title)
        project.client_permission = True
        project.save()
        self.assertContains(self.client.get("/project/kamal-palace"), "Synthetic client")
        Department.objects.update(is_published=False)
        self.assertNotContains(self.client.get("/team"), TeamMember.objects.first().title)
        Tag.objects.update(is_published=False)
        self.assertNotContains(self.client.get("/blog?tag=planning"), Article.objects.first().title)
        project.category.is_published = False
        project.category.save()
        self.assertEqual(self.client.get("/project/kamal-palace").status_code, 404)

    def test_filter_pagination_and_queries(self):
        for i in range(8):
            Project.objects.create(
                title=f"Demo {i}", slug=f"demo-{i}", year=2026, location="Sample",
                is_published=True, status=Project.Status.ONGOING,
            )
        with self.assertNumQueries(5):
            response = self.client.get("/project?q=Demo&status=ongoing&page=2")
        self.assertEqual(len(response.context["projects"]), 2)
        self.assertNotContains(response, "Kamal Palace")
        self.assertContains(response, "status=ongoing")
        with self.assertNumQueries(4):
            self.client.get("/project/kamal-palace")
        self.assertContains(self.client.get("/project?category=residential"), "Kamal Palace")
        self.assertNotContains(self.client.get("/project?status=completed"), "Kamal Palace")
        self.assertContains(self.client.get("/blog?q=brief"), "project brief")

    def test_media_validation(self):
        slide = HeroSlide.objects.first()
        slide.image_alt = ""
        with self.assertRaises(ValidationError):
            slide.save()
        slide.image_alt = "Example"
        slide.rights_confirmed = False
        with self.assertRaises(ValidationError):
            slide.save()
        slide.rights_confirmed = True
        slide.image = SimpleUploadedFile("invalid.png", b"broken", "image/png")
        with self.assertRaises(ValidationError):
            slide.save()

    def test_valid_upload_and_draft_gallery(self):
        service = Service.objects.first()
        url = reverse("core:service", args=[service.slug])
        data = BytesIO()
        Image.new("RGB", (60, 40), "white").save(data, "PNG")
        with TemporaryDirectory() as root, self.settings(MEDIA_ROOT=root):
            item = ServiceImage.objects.create(
                service=service, title="Sample", slug="sample",
                image=SimpleUploadedFile("example.png", data.getvalue(), "image/png"),
                image_alt="Synthetic sample", rights_confirmed=True,
            )
            self.assertNotContains(self.client.get(url), "Synthetic sample")
            item.is_published = True
            item.save()
            self.assertContains(self.client.get(url), "Synthetic sample")
            self.assertContains(self.client.get(url), item.image.url)

    def test_whatsapp_consultation(self):
        for name in ("contact", "consultation"):
            response = self.client.get(reverse(f"core:{name}"))
            self.assertContains(
                response, 'href="https://wa.me/8801620602180?text=Hello%20NirmanEdge', count=2,
            )
        # The opening text must stay valid in the query string of any stored link.
        SiteSettings.objects.update(whatsapp="https://wa.me/8801000000000")
        self.assertContains(self.client.get(reverse("core:contact")), "wa.me/8801000000000?text=")

    def test_dynamic_home(self):
        settings = SiteSettings.objects.get()
        settings.headline = "Revised headline"
        settings.save()
        self.assertContains(self.client.get("/"), "Revised headline")
        HeroSlide.objects.update(is_published=False)
        self.assertNotContains(self.client.get("/"), 'class="slide active"')
        self.assertNotContains(self.client.get("/"), "dusk-1672")