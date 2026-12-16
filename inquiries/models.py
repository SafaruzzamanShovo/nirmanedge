from django.core.exceptions import ValidationError
from django.core.validators import MinLengthValidator
from django.db import models
from django.utils import timezone

from core.models import Record


class Submission(Record):
    class Status(models.TextChoices):
        NEW = "new", "New"
        REVIEWING = "reviewing", "Reviewing"
        CLOSED = "closed", "Closed"

    name = models.CharField(max_length=80)
    email = models.EmailField(max_length=160)
    service = models.ForeignKey(
        "services.Service", on_delete=models.SET_NULL, null=True, blank=True,
    )
    message = models.TextField(max_length=750, validators=[MinLengthValidator(10)])
    is_read = models.BooleanField(default=False, db_index=True)
    status = models.CharField(max_length=12, choices=Status, default=Status.NEW)

    class Meta:
        abstract = True
        ordering = ("-created_at", "-pk")
        indexes = [models.Index(fields=["status", "-created_at"])]

    def __str__(self):
        return f"{self._meta.verbose_name} #{self.pk}"


class Inquiry(Submission):
    class Meta(Submission.Meta):
        verbose_name_plural = "inquiries"


class ConsultationRequest(Submission):
    preferred_date = models.DateField()

    def clean(self):
        super().clean()
        if self._state.adding and self.preferred_date and self.preferred_date < timezone.localdate():
            raise ValidationError({"preferred_date": "Choose today or a later date."})


class SubmissionWindow(models.Model):
    """Per-period opaque keys shared by every web worker."""
    key = models.CharField(primary_key=True, max_length=64)
    expires_at = models.DateTimeField(db_index=True)
    count = models.PositiveIntegerField(default=0)