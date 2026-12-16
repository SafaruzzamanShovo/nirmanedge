from django.contrib.auth import get_user_model
from django.test import TestCase, override_settings
from django.urls import reverse


class SetupTests(TestCase):
    def test_home(self):
        response = self.client.get(reverse("core:home"))
        self.assertTemplateUsed(response, "core/home.html")
        for asset in ("main.css", "main.js"):
            self.assertContains(response, f"/static/build/{asset}")

    def test_admin_requires_login(self):
        response = self.client.get(reverse("admin:index"))
        self.assertRedirects(response, "/admin/login/?next=/admin/")

    def test_staff_without_user_permissions(self):
        staff = get_user_model().objects.create_user("teststaff", is_staff=True)
        self.client.force_login(staff)
        self.assertEqual(self.client.get(reverse("admin:index")).status_code, 200)
        response = self.client.get(reverse("admin:auth_user_changelist"))
        self.assertEqual(response.status_code, 403)

    @override_settings(DEBUG=False)
    def test_missing_page(self):
        response = self.client.get("/missing/")
        self.assertEqual(response.status_code, 404)
        self.assertTemplateUsed(response, "404.html")


class ConceptTests(TestCase):
    @override_settings(DEBUG=True)
    def test_local_concepts(self):
        for key in "abc":
            with self.subTest(key=key):
                url = reverse(f"core:concept-{key}")
                response = self.client.get(url)
                self.assertContains(response, "noindex")
                self.assertContains(response, "Kamal Palace", count=1)
                self.assertContains(response, "Proposed")
                self.assertContains(response, "<details>", count=10)
                self.assertNotContains(response, "Ph.D.")
                remote = self.client.get(url, REMOTE_ADDR="192.0.2.8")
                self.assertEqual(remote.status_code, 404)

    @override_settings(DEBUG=False)
    def test_production_hides_concepts(self):
        for key in "abc":
            url = reverse(f"core:concept-{key}")
            self.assertEqual(self.client.get(url).status_code, 404)
