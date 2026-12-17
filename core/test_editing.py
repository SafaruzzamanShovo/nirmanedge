"""What an owner does every week: change a phone number, add a person, add project photos."""
import os
from io import BytesIO, StringIO
from tempfile import TemporaryDirectory
from unittest.mock import patch

from django.contrib.auth.models import User
from django.core.files.uploadedfile import SimpleUploadedFile
from django.core.management import CommandError, call_command
from django.test import TestCase, override_settings
from django.urls import reverse
from PIL import Image, ImageDraw

from projects.models import Project
from team.models import Department, TeamMember

from .dashboard import link, site_link
from .models import CoreValue, SiteSettings


def photo(name="photo.jpg", color="white", mode="RGB", size=(200, 250)):
    picture = Image.new(mode, size, color)
    ImageDraw.Draw(picture).ellipse((60, 70, 140, 240), fill="navy")
    data = BytesIO()
    picture.save(data, {"jpg": "JPEG", "png": "PNG"}[name.rpartition(".")[2]])
    return SimpleUploadedFile(name, data.getvalue(), "image/" + name.rpartition(".")[2])


class EditingTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        call_command("seed_nirmanedge", stdout=StringIO())
        cls.owner = User.objects.create_superuser("owner", password="a-long-test-password")

    def setUp(self):
        folder = TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        media = override_settings(MEDIA_ROOT=folder.name)
        media.enable()
        self.addCleanup(media.disable)
        self.client.force_login(self.owner)

    def form_data(self, url, **changes):
        """The values a browser would send back from the open form."""
        form = self.client.get(url).context["adminform"].form
        data = {}
        for name, field in form.fields.items():
            value = form.get_initial_for_field(field, name)
            if hasattr(field.widget, "decompress"):
                for i, part in enumerate(field.widget.decompress(value)):
                    data[f"{name}_{i}"] = part or ""
            elif value is True:
                data[name] = "on"
            elif value is not None and value is not False:
                data[name] = [getattr(v, "pk", v) for v in value] if isinstance(value, list) else value
        return {**data, **changes}

    def save(self, url, **changes):
        response = self.client.post(url, self.form_data(url, **changes))
        if response.status_code != 302:
            self.fail(response.context["adminform"].form.errors)

    def test_sign_in_opens_the_dashboard(self):
        self.client.logout()
        response = self.client.post("/admin/login/", {"username": "owner",
                                                      "password": "a-long-test-password"})
        self.assertRedirects(response, "/admin/")

    def test_contact_details_and_headings_reach_the_website(self):
        self.save(site_link(), phones="+880 1700 000000", whatsapp="https://wa.me/8801700000000",
                  hero_text="A new introduction.", services_heading="What we do",
                  closing_heading="Talk to us.")
        home = self.client.get("/")
        for text in ("+880 1700 000000", "https://wa.me/8801700000000?text=", "A new introduction.",
                     "What we do", "Talk to us."):
            self.assertContains(home, text)

    def test_add_a_person_with_only_the_basics(self):
        url = link(TeamMember, "add")
        self.assertNotContains(self.client.get(url), 'name="slug"')
        self.save(url, title="রহিম উদ্দিন", role="Engineer", department=Department.objects.first().pk,
                  image=photo(), rights_confirmed="on")
        person = TeamMember.objects.get(role="Engineer", title="রহিম উদ্দিন")
        self.assertTrue(person.slug)
        self.assertEqual(person.position, 8)
        self.assertTrue(person.cutout)
        self.assertEqual((person.image_width, person.image_height), (200, 250))
        self.assertContains(self.client.get("/team"), f'class="portrait" src="{person.image_url}"')

    def test_only_plain_portraits_blend(self):
        fields = dict(department=Department.objects.first(), role="Engineer", image_alt="Portrait",
                      rights_confirmed=True, is_published=True)
        for title, upload, expected in (
            ("Outdoor", photo(color="darkgreen"), False),
            ("Cutout", photo("cut.png", (0, 0, 0, 0), "RGBA"), True),
        ):
            person = TeamMember.objects.create(title=title, image=upload, **fields)
            self.assertEqual(person.cutout, expected, title)

    def test_same_title_gets_its_own_address(self):
        first, second = (CoreValue.objects.create(title="Care") for _ in range(2))
        self.assertEqual((first.slug, second.slug), ("care", "care-2"))

    def test_add_several_project_photos(self):
        project = Project.objects.get()
        url = link(Project, "change", project.pk)
        rows = {"images-TOTAL_FORMS": 0, "images-INITIAL_FORMS": 0}
        data = self.form_data(url, new_photos=[photo("a.jpg"), photo("b.jpg")], **rows)
        self.assertContains(self.client.post(url, data), "Tick this to add the photos.")
        self.assertEqual(project.images.count(), 5)
        data = self.form_data(url, new_photos=[photo("a.jpg"), photo("b.jpg")],
                              new_photos_allowed="on", **rows)
        self.assertEqual(self.client.post(url, data).status_code, 302)
        self.assertEqual(list(project.images.order_by("position").values_list("title", flat=True))[-2:],
                         ["View 6", "View 7"])
        self.assertContains(self.client.get("/project/kamal-palace"), "data-caption=", count=7)
        bad = SimpleUploadedFile("broken.jpg", b"not a photo", "image/jpeg")
        data = self.form_data(url, new_photos=[bad], new_photos_allowed="on", **rows)
        self.assertContains(self.client.post(url, data), "broken.jpg")

    def test_reorder_from_the_list(self):
        values = list(CoreValue.objects.order_by("position"))
        data = {"form-TOTAL_FORMS": len(values), "form-INITIAL_FORMS": len(values), "_save": "Save"}
        for i, value in enumerate(values):
            data[f"form-{i}-id"] = value.pk
            data[f"form-{i}-position"] = len(values) - i
        self.assertEqual(self.client.post(link(CoreValue), data).status_code, 302)
        self.assertEqual(list(CoreValue.objects.order_by("position")), values[::-1])

    def test_view_on_site_links_work(self):
        from django.contrib import admin

        from .models import Content
        for model, options in admin.site._registry.items():
            item = model.objects.first() if issubclass(model, Content) else None
            if item and hasattr(options, "shown_on"):
                with self.subTest(model=model):
                    self.assertEqual(self.client.get(options.view_on_site(item)).status_code, 200)

    @override_settings(UPLOADS_READY=False)
    def test_clear_message_without_photo_storage(self):
        url = link(TeamMember, "add")
        data = self.form_data(url, title="Someone", role="Engineer", image=photo(),
                              department=Department.objects.first().pk, rights_confirmed="on")
        self.assertContains(self.client.post(url, data), "Photo storage is not connected yet")


class SetupSiteTests(TestCase):
    def run_setup(self, **variables):
        with patch.dict(os.environ, variables):
            call_command("setup_site", stdout=StringIO())

    def test_first_release_then_repeat(self):
        with self.assertRaises(CommandError):
            self.run_setup(ADMIN_USERNAME="owner", ADMIN_PASSWORD="1234")
        self.run_setup(ADMIN_USERNAME="owner", ADMIN_PASSWORD="a-long-test-password")
        self.assertTrue(self.client.login(username="owner", password="a-long-test-password"))
        self.assertEqual(self.client.get(reverse("core:home")).status_code, 200)
        CoreValue.objects.all().delete()
        SiteSettings.objects.update(address="Edited")
        self.run_setup(ADMIN_USERNAME="second", ADMIN_PASSWORD="another-long-password")
        self.assertFalse(CoreValue.objects.exists())
        self.assertEqual(SiteSettings.objects.get().address, "Edited")
        self.assertEqual(User.objects.count(), 1)

    def test_preview_build_leaves_the_database_alone(self):
        self.run_setup(VERCEL_ENV="preview")
        self.assertFalse(SiteSettings.objects.exists())
