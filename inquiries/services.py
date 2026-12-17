from datetime import timedelta
from functools import partial
from ipaddress import ip_address

from django.conf import settings
from django.core.mail import send_mail
from django.db import transaction
from django.db.models import F
from django.http import HttpRequest
from django.utils import timezone
from django.utils.crypto import salted_hmac

from .forms import SubmissionForm
from .models import Submission, SubmissionWindow


class RateLimited(Exception):
    pass


def client_address(request: HttpRequest) -> str:
    """Return the peer address, or the hop recorded by the single trusted proxy."""
    peer = request.META.get("REMOTE_ADDR") or "unknown"
    if not settings.TRUST_PROXY:
        return peer
    # Earlier entries come from the visitor and can be forged.
    recorded = request.META.get("HTTP_X_FORWARDED_FOR", "").rpartition(",")[2].strip()
    try:
        return str(ip_address(recorded))
    except ValueError:
        return peer


def reserve_slot(identity: str) -> None:
    """One database counter per identity per fixed window, shared across workers."""
    now = timezone.now()
    seconds = settings.INQUIRY_WINDOW_SECONDS
    period = int(now.timestamp()) // seconds
    key = salted_hmac(
        "inquiries.limit", f"{period}:{identity}", algorithm="sha256",
    ).hexdigest()
    SubmissionWindow.objects.get_or_create(
        key=key, defaults={"expires_at": now + timedelta(seconds=seconds)},
    )
    updated = SubmissionWindow.objects.filter(
        pk=key, count__lt=settings.INQUIRY_LIMIT,
    ).update(count=F("count") + 1)
    if not updated:
        raise RateLimited


def notify(kind: str, pk: int) -> None:
    send_mail(
        f"NirmanEdge | New {kind}",
        f"Review {kind} #{pk} in the staff admin.",
        settings.DEFAULT_FROM_EMAIL, [settings.INQUIRY_NOTIFY_TO],
    )


@transaction.atomic
def submit(form: SubmissionForm, address: str) -> Submission:
    SubmissionWindow.objects.filter(expires_at__lte=timezone.now()).delete()
    reserve_slot("ip:" + address)
    reserve_slot("email:" + form.cleaned_data["email"].casefold())
    entry = form.save()
    if settings.INQUIRY_NOTIFY_TO:
        transaction.on_commit(
            partial(notify, entry._meta.verbose_name, entry.pk), robust=True,
        )
    return entry