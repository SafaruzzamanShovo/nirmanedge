import json
import re
from datetime import timedelta
from html import unescape
from xml.etree import ElementTree

from django.core.management import call_command
from django.test import TestCase, override_settings
from django.utils import timezone

from blog.models import Category
from projects.models import Project
from services.models import Service
from team.models import Advisor

from .models import SiteSettings


@override_settings(ALLOW_INDEXING=True, PUBLIC_ORIGIN="https://testserver")
class SearchTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        call_command("seed_nirmanedge")

    def sitemap(self):
        response = self.client.get("/sitemap.xml")
        self.assertEqual(response.status_code, 200)
        return [node.text for node in ElementTree.fromstring(response.content).findall(".//{*}loc")]

    def graph(self, html):
        return json.loads(re.search(
            r'<script type="application/ld\+json">(.*?)</script>', html
        ).group(1))["@graph"]

    def test_all_public_destinations(self):
        self.assertContains(self.client.get("/robots.txt"), "Sitemap: https://testserver/sitemap.xml")
        urls = self.sitemap()
        self.assertEqual(len(set(urls)), 23)
        titles, descriptions = set(), set()
        for url in urls:
            with self.subTest(url=url):
                response = self.client.get(url)
                self.assertEqual(response.status_code, 200)
                self.assertNotIn("X-Robots-Tag", response)
                html = response.content.decode()
                self.assertEqual(html.count('rel="canonical"'), 1)
                self.assertIn(f'rel="canonical" href="{url}"', html)
                self.assertIn(f'property="og:url" content="{url}"', html)
                self.assertIn('property="og:image" content="https://testserver/', html)
                self.assertEqual(html.count("<h1"), 1)
                titles.add(re.search("<title>(.+?)</title>", html).group(1))
                descriptions.add(re.search('name="description" content="([^"]+)"', html).group(1))
                if url != "https://testserver/":
                    crumb = self.graph(html)[0]["itemListElement"][-1]
                    self.assertEqual(crumb["item"], url)
        self.assertEqual(len(titles), len(urls))
        self.assertEqual(len(descriptions), len(urls))

    def test_project_summary_omits_audit_note(self):
        response = self.client.get("/project/kamal-palace")
        self.assertContains(response, "residential building with two units on each floor")
        self.assertNotContains(response, "The project page lists")

    def test_local_facts_and_safe_json(self):
        site = SiteSettings.objects.get()
        html = self.client.get("/contact-us").content.decode()
        business = self.graph(html)[1]
        self.assertEqual(business["email"], site.email)
        self.assertIn(business["telephone"], html)
        self.assertIn(business["address"]["streetAddress"], unescape(html))
        self.assertNotIn("aggregateRating", business)
        service = Service.objects.first()
        service.seo_title = "</script><script>Demo</script>"
        service.save()
        html = self.client.get("/services/" + service.slug).content.decode()
        self.assertNotIn(service.seo_title, html)
        self.assertEqual(self.graph(html)[0]["itemListElement"][-1]["name"], service.seo_title)

    @override_settings(ALLOW_INDEXING=False, DEBUG=False)
    def test_staging(self):
        self.assertEqual(self.client.get("/sitemap.xml").status_code, 404)
        self.assertNotContains(self.client.get("/robots.txt"), "Sitemap:")
        for path in ("/", "/services", "/admin/login/", "/missing"):
            self.assertIn("noindex", self.client.get(path)["X-Robots-Tag"])

    def test_hidden_objects(self):
        Project.objects.update(is_published=False)
        Service.objects.update(publish_at=timezone.now() + timedelta(days=1))
        Category.objects.update(is_published=False)
        Advisor.objects.update(is_published=False)
        self.assertEqual(len(self.sitemap()), 9)
        for path in ("/project/kamal-palace", "/project/kamal-palace/", "/advisor"):
            self.assertEqual(self.client.get(path).status_code, 404)

    def test_redirects(self):
        self.assertRedirects(self.client.get("/about/?ref=guide"), "/about?ref=guide", 301)
        project = Project.objects.get()
        project.slug = "updated"
        project.save()
        for path in ("/project/kamal-palace", "/project/kamal-palace/"):
            self.assertRedirects(self.client.get(path), "/project/updated", 301)

    def test_pagination_and_search(self):
        for i in range(6):
            Project.objects.create(title=f"Test {i}", slug=f"test-{i}", year=2026,
                                   location="Example", is_published=True)
        page = self.client.get("/project?page=2&utm_source=example")
        self.assertContains(page, 'rel="canonical" href="https://testserver/project?page=2"')
        results = self.client.get("/project?q=Test")
        self.assertIn("noindex", results["X-Robots-Tag"])
        self.assertContains(results, 'rel="canonical" href="https://testserver/project"')