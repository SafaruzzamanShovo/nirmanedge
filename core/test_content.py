from io import StringIO

from django.core.management import call_command
from django.test import TestCase, override_settings
from django.urls import reverse

from core.content import ADVISOR, PREVIOUS_SITE, SITE, STRENGTHS, VALUES
from core.models import CoreValue, SiteSettings, Strength
from projects.content import PREVIOUS_SUMMARIES as PREVIOUS_PROJECTS
from projects.models import Project
from services.content import PREVIOUS_SUMMARIES
from services.models import Service
from team.models import Advisor, TeamMember


def run_import() -> str:
    out = StringIO()
    call_command("import_site_content", stdout=out)
    return out.getvalue()


@override_settings(DEMO_MODE=False)
class SiteContentTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        call_command("seed_nirmanedge", stdout=StringIO())

    def test_seeded_site_needs_no_import(self):
        self.assertIn("Updated 0 records", run_import())

    def test_import_replaces_old_seed_text_and_keeps_edits(self):
        SiteSettings.objects.update(headline=PREVIOUS_SITE["headline"], about_heading="Edited by staff")
        service = Service.objects.get(seed_key="structural-design")
        Service.objects.filter(pk=service.pk).update(description=PREVIOUS_SUMMARIES[service.seed_key])
        Service.objects.filter(seed_key="mep-design").update(description="Edited scope")
        TeamMember.objects.filter(seed_key="nur-hossain-ridoy").update(
            description="", bundled_image="", image_alt="", rights_confirmed=False)
        CoreValue.objects.filter(seed_key="quality").update(description="", is_published=False)
        Strength.objects.filter(seed_key="experienced-team").delete()
        Project.objects.update(description=PREVIOUS_PROJECTS["kamal-palace"])
        Advisor.objects.update(education="Edited education")

        run_import()

        site = SiteSettings.objects.get()
        self.assertEqual((site.headline, site.about_heading), (SITE["headline"], "Edited by staff"))
        service.refresh_from_db()
        self.assertNotEqual(service.description, PREVIOUS_SUMMARIES[service.seed_key])
        self.assertEqual(Service.objects.get(seed_key="mep-design").description, "Edited scope")
        self.assertIn("two units on each floor", Project.objects.get().description)
        person = TeamMember.objects.get(seed_key="nur-hossain-ridoy")
        self.assertIn("MIST", person.description)
        self.assertTrue(person.asset)
        self.assertTrue(CoreValue.objects.published().filter(seed_key="quality").exists())
        self.assertEqual(Strength.objects.count(), len(STRENGTHS))
        self.assertEqual(Advisor.objects.get().education, "Edited education")
        self.assertIn("Updated 0 records", run_import())

    def test_sections_are_public_and_respect_publication(self):
        home = self.client.get(reverse("core:home"))
        for title, _ in (*VALUES, *STRENGTHS):
            self.assertContains(home, title)
        self.assertContains(home, "images/people/nazmul-shakib.webp")
        self.assertContains(self.client.get(reverse("core:advisor")), ADVISOR["experience"].splitlines()[0])
        Strength.objects.update(is_published=False)
        CoreValue.objects.update(is_published=False)
        home = self.client.get(reverse("core:home"))
        self.assertNotContains(home, "Why clients choose")
        self.assertNotContains(home, "Core principles")
