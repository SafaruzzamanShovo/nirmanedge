from datetime import timedelta
from io import StringIO

from django.contrib.auth.models import Group, User
from django.core import mail
from django.core.management import call_command
from django.test import Client, TestCase, override_settings
from django.utils import timezone

from core.models import CoreValue
from services.models import Service

from .models import ConsultationRequest, Inquiry


@override_settings(INQUIRY_NOTIFY_TO="")
class ContactTests(TestCase):
    url = "/contact-us"
    data = {
        "name": "Demo", "email": "test@example.com", "service": "",
        "message": "Synthetic enquiry for tests only.",
    }

    def test_success_redirect_and_csrf(self):
        self.assertEqual(Client(enforce_csrf_checks=True).post(self.url, self.data).status_code, 403)
        response = self.client.post(self.url, self.data, follow=True)
        self.assertContains(response, "received your enquiry")
        self.assertIn("no-store", response["Cache-Control"])
        self.client.get(self.url)
        self.assertEqual(Inquiry.objects.count(), 1)
        self.assertFalse(mail.outbox)

    def test_invalid_and_spam(self):
        Service.objects.create(title="Hidden", slug="hidden", category="Site", brief="Example")
        for change in ({"service": "hidden"}, {"website": "bot"}, {"message": " " * 20},
                       {"email": "invalid"}, {"message": "https://x " * 5}):
            response = self.client.post(self.url, {**self.data, **change})
            self.assertContains(response, "Check your details")
        self.assertFalse(Inquiry.objects.exists())

    @override_settings(INQUIRY_LIMIT=1)
    def test_shared_limit(self):
        self.client.post(self.url, self.data)
        data = {**self.data, "preferred_date": timezone.localdate().isoformat()}
        response = self.client.post(self.url + "/consultation", data)
        self.assertEqual(response.status_code, 429)
        self.assertFalse(ConsultationRequest.objects.exists())
        response = self.client.post(self.url, self.data, REMOTE_ADDR="192.0.2.7")
        self.assertEqual(response.status_code, 429)
        self.assertEqual(Inquiry.objects.count(), 1)

    @override_settings(INQUIRY_LIMIT=1)
    def test_limit_behind_proxy(self):
        def send(number, forwarded):
            data = {**self.data, "email": f"visitor{number}@example.com"}
            return self.client.post(
                self.url, data, headers={"X-Forwarded-For": forwarded},
            ).status_code

        with self.settings(TRUST_PROXY=True):
            self.assertEqual(send(1, "192.0.2.1"), 302)
            self.assertEqual(send(2, "192.0.2.2"), 302)
            # A forged leading entry cannot reset the limit.
            self.assertEqual(send(3, "198.51.100.9, 192.0.2.1"), 429)
            # Malformed values share the proxy's own address.
            self.assertEqual(send(4, "invalid"), 302)
            self.assertEqual(send(5, ""), 429)
        # Without a trusted proxy the header is ignored.
        self.assertEqual(send(6, "192.0.2.77"), 429)

    @override_settings(INQUIRY_NOTIFY_TO="desk@example.com")
    def test_consultation_and_notification(self):
        url = self.url + "/consultation"
        yesterday = timezone.localdate() - timedelta(days=1)
        invalid = self.client.post(url, {**self.data, "preferred_date": yesterday})
        self.assertContains(invalid, "Choose today")
        self.assertFalse(ConsultationRequest.objects.exists())
        with self.captureOnCommitCallbacks(execute=True):
            response = self.client.post(url, {**self.data, "preferred_date": timezone.localdate()})
            self.assertEqual(response.status_code, 302)
            self.assertFalse(mail.outbox)
        self.assertEqual(ConsultationRequest.objects.count(), 1)
        self.assertEqual(len(mail.outbox), 1)
        self.assertNotIn(self.data["message"], mail.outbox[0].body)

    def test_roles_and_crafted_publication(self):
        call_command("setup_roles", stdout=StringIO())
        user = User.objects.create_user("editor", is_staff=True)
        user.groups.add(Group.objects.get(name="Editors"))
        self.client.force_login(user)
        path = "/admin/inquiries/inquiry/"
        self.assertEqual(self.client.get(path).status_code, 403)
        self.client.post("/admin/core/corevalue/add/", {
            "title": "Draft", "slug": "draft", "position": "1",
            "is_published": "on", "_save": "Save",
        })
        draft = CoreValue.objects.get()
        self.assertFalse(draft.is_published)
        draft.is_published = True
        draft.save()
        change = f"/admin/core/corevalue/{draft.pk}/change/"
        self.assertEqual(self.client.post(change, {}).status_code, 403)
        user.groups.set([Group.objects.get(name="Publishers")])
        self.assertContains(self.client.get(change), "is_published")
        self.assertEqual(self.client.get(path).status_code, 403)
        user.groups.set([Group.objects.get(name="Inquiry handlers")])
        Inquiry.objects.create(**{k: v for k, v in self.data.items() if k != "service"})
        self.assertNotContains(self.client.get(path), self.data["email"])
        entry = Inquiry.objects.get()
        inbox_url = f"{path}{entry.pk}/change/"
        self.assertContains(self.client.get(inbox_url), self.data["email"])
        response = self.client.post(inbox_url, {"status": "closed", "email": "changed@example.com"})
        self.assertEqual(response.status_code, 302)
        entry.refresh_from_db()
        self.assertEqual(entry.status, "closed")
        self.assertEqual(entry.email, self.data["email"])
        self.assertEqual(self.client.get(change).status_code, 403)