from datetime import timedelta

from django.contrib.auth.models import Group, User
from django.core.management import call_command
from django.test import TestCase
from django.urls import reverse
from django.utils import timezone

from blog.models import Article
from inquiries.models import ConsultationRequest, Inquiry
from projects.models import Project, ProjectCategory, ProjectImage
from services.models import Service
from team.models import TeamMember

from .dashboard import SECTIONS, link
from .models import Content, CoreValue, HeroSlide, SiteSettings


class OfficeTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        call_command("seed_nirmanedge")
        call_command("setup_roles")
        cls.staff = User.objects.create_user("operator", is_staff=True)
        cls.project = Project.objects.get()
        cls.message = Inquiry.objects.create(
            name="Private sender", email="private@example.test", message="Confidential request",
        )
        cls.index = reverse("admin:index")

    def login(self, *roles):
        self.staff.groups.set(Group.objects.filter(name__in=roles))
        self.client.force_login(self.staff)

    def action(self, model, action, *records):
        return self.client.post(link(model), {
            "action": action, "_selected_action": [r.pk for r in records], "index": "0",
        }, follow=True)

    def test_dashboard_and_links(self):
        self.login("Administrator")
        Project.objects.create(title="Draft", slug="draft", year=2026, location="Test")
        response = self.client.get(self.index)
        self.assertNotContains(response, "Private sender")
        self.assertNotContains(response, "Confidential request")
        stats = response.context["stats"]
        self.assertEqual([item["count"] for item in stats],
                         [1, Service.objects.count(), TeamMember.objects.count(), 1])
        for item in stats:
            result = self.client.get(item["url"])
            self.assertEqual(result.context["cl"].result_count, item["count"])
        for _, url, _ in response.context["quick"]:
            self.assertEqual(self.client.get(url).status_code, 200)
        self.assertEqual(len(response.context["updates"]), 6)
        self.assertEqual(self.client.get(link(User)).status_code, 403)
        self.assertEqual(self.client.get(link(Group)).status_code, 403)

    def test_all_editorial_screens(self):
        self.login("Administrator")
        for _, entries in SECTIONS:
            for model, _, _ in entries:
                if not issubclass(model, Content):
                    continue
                with self.subTest(model=model):
                    self.assertEqual(self.client.get(link(model)).status_code, 200)
                    if model is not SiteSettings:
                        self.assertEqual(self.client.get(link(model, "add")).status_code, 200)
                    obj = model.objects.first()
                    if obj:
                        response = self.client.get(link(model, "change", obj.pk))
                        self.assertEqual(response.status_code, 200)
        settings = SiteSettings.objects.get()
        self.assertEqual(self.client.get(link(SiteSettings, "add")).status_code, 403)
        self.assertEqual(self.client.post(link(SiteSettings, "delete", settings.pk)).status_code, 403)
        self.assertContains(self.client.get(link(SiteSettings, "change", settings.pk)),
                            'name="team_intro"')

    def test_roles_and_forbidden_actions(self):
        for role, allowed, blocked in (
            ("Content Manager", Service, (Project, Inquiry, SiteSettings)),
            ("Project Manager", Project, (Article, Inquiry, Service)),
            ("Inquiry Manager", Inquiry, (Project, SiteSettings, Service)),
        ):
            self.login(role)
            dashboard = self.client.get(self.index)
            self.assertContains(dashboard, link(allowed))
            for model in blocked:
                self.assertNotContains(dashboard, link(model))
                self.assertEqual(self.client.post(link(model), {}).status_code, 403)
            self.assertEqual(self.client.post(link(allowed, "delete", allowed.objects.first().pk),
                                              {"post": "yes"}).status_code, 403)
        self.login("Project Manager", "Editors")
        draft = CoreValue.objects.create(title="Draft value", slug="draft-value", is_published=False)
        self.action(CoreValue, "publish", draft)
        draft.refresh_from_db()
        self.assertFalse(draft.is_published)
        self.assertEqual(self.client.post(link(Service, "change", Service.objects.first().pk),
                                          {}).status_code, 403)
        self.assertNotContains(self.client.get(link(Service)), 'value="publish"')
        self.action(Project, "unpublish", self.project)
        self.assertFalse(Project.objects.get().is_published)
        self.action(Project, "publish", self.project)
        self.assertTrue(Project.objects.get().is_published)

    def test_bulk_validation_and_dates(self):
        self.login("Content Manager")
        slide = HeroSlide.objects.first()
        self.action(HeroSlide, "unpublish", slide)
        invalid = HeroSlide.objects.create(title="No image", slug="missing")
        response = self.action(HeroSlide, "publish", slide, invalid)
        self.assertContains(response, "No changes saved")
        self.assertFalse(HeroSlide.objects.filter(pk__in=[slide.pk, invalid.pk],
                                                  is_published=True).exists())
        slide.refresh_from_db()
        slide.publish_at = timezone.now() + timedelta(days=3)
        slide.save()
        self.action(HeroSlide, "publish", slide)
        self.assertTrue(HeroSlide.objects.get(pk=slide.pk).is_published)
        self.assertFalse(HeroSlide.objects.published().filter(pk=slide.pk).exists())
        self.assertContains(self.client.get(link(HeroSlide) + "?visibility=scheduled"), slide.title)

    def test_inbox_changes_and_privacy(self):
        self.login("Inquiry Manager")
        other = ConsultationRequest.objects.create(
            name="Private sender", email="test@example.org", message="Confidential request",
            preferred_date=timezone.localdate(),
        )
        for row in (self.message, other):
            model = type(row)
            response = self.client.get(link(model), {"q": str(row.pk)})
            self.assertNotContains(response, row.name)
            self.assertNotContains(response, row.message)
            self.assertEqual(response.context["cl"].result_count, 1)
            self.assertEqual(self.client.get(link(model), {"q": "nonnumeric"}).status_code, 200)
            self.client.post(link(model, "change", row.pk), {
                "status": "reviewing", "message": "Forged submission", "is_read": "on",
            })
            row.refresh_from_db()
            self.assertEqual(row.message, "Confidential request")
            self.assertTrue(row.is_read)
            self.action(model, "mark_unread", row)
            row.refresh_from_db()
            self.assertFalse(row.is_read)
            self.assertEqual(row.status, "reviewing")
            self.action(model, "mark_read", row)
            row.refresh_from_db()
            self.assertTrue(row.is_read)
        self.assertEqual(self.client.get(self.index).context["stats"][0]["count"], 0)

    def test_inline_and_service_choices(self):
        self.login("Project Manager")
        hidden = Service.objects.create(title="Secret draft", slug="private",
                                        category="Design", brief="Example")
        url = link(Project, "change", self.project.pk)
        self.assertNotContains(self.client.get(url), hidden.title)
        self.project.services.add(hidden)
        response = self.client.get(url)
        self.assertNotContains(response, 'name="services"')
        self.assertContains(response, 'class="ne-thumb"', count=5)
        data = {
            "title": self.project.title, "slug": self.project.slug, "position": 0,
            "status": "proposed", "location": "Test", "year": 2026, "is_published": "on",
            "publish_at_0": "2026-01-01", "publish_at_1": "12:00",
            "images-TOTAL_FORMS": 1, "images-INITIAL_FORMS": 0,
            "images-0-title": "New image", "images-0-slug": "new-image", "images-0-position": 2,
            "images-0-bundled_image": self.project.images.first().bundled_image,
            "images-0-rights_confirmed": "on", "images-0-is_published": "on",
            "images-0-publish_at_0": "2026-01-01", "images-0-publish_at_1": "12:00",
        }
        del data["images-0-rights_confirmed"]
        self.assertContains(self.client.post(url, data), "Confirm image rights")
        self.assertEqual(ProjectImage.objects.count(), 5)
        data["images-0-rights_confirmed"] = "on"
        self.assertEqual(self.client.post(url, data).status_code, 302)
        added = self.project.images.get(slug="new-image")
        self.assertEqual((added.position, added.image_alt), (2, "New image"))
        self.assertTrue(self.project.services.filter(pk=hidden.pk).exists())

    def test_filters_search_and_pagination(self):
        self.login("Project Manager")
        self.project.category = ProjectCategory.objects.create(title="Hidden", slug="hidden")
        self.project.save()
        self.assertEqual(self.client.get(self.index).context["stats"][0]["count"], 0)
        self.assertContains(self.client.get(link(Project), {"visibility": "hidden",
                            "status": "proposed", "q": "Kamal"}), self.project.title)
        for i in range(21):
            ProjectCategory.objects.create(title=f"Example {i}", slug=f"eg-{i}", position=21-i)
        page = self.client.get(link(ProjectCategory), {"q": "Example", "p": 2})
        self.assertEqual([obj.title for obj in page.context["cl"].result_list], ["Example 0"])