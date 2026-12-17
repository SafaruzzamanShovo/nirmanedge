from pathlib import Path

from django.conf import settings
from django.core.files.storage import FileSystemStorage
from django.core.exceptions import ValidationError
from django.db import models
from django.urls import reverse

from core.models import Record, upload_path, validate_image


def private_storage():
    return FileSystemStorage(location=settings.BASE_DIR / "private-media" / "demo")


class SampleQuerySet(models.QuerySet):
    def visible(self):
        if not settings.DEMO_MODE or not settings.DEBUG:
            return self.none()
        return self.filter(is_published=True, pictures__position=0).prefetch_related("pictures")


class Sample(Record):
    """An isolated editorial collection. No links back from production models."""

    class Kind(models.TextChoices):
        PROJECT = "project", "Project"
        PERSON = "person", "Team profile"
        ARTICLE = "article", "Article"
        SERVICE = "service", "Service supplement"

    kind = models.CharField(max_length=12, choices=Kind.choices)
    slug = models.SlugField(unique=True, max_length=100)
    title = models.CharField(max_length=160)
    category = models.CharField(max_length=100, help_text="Discipline, topic or department")
    location = models.CharField(max_length=100, blank=True)
    year = models.PositiveSmallIntegerField(null=True, blank=True)
    role = models.CharField(max_length=130, blank=True)
    summary = models.TextField()
    body = models.TextField()
    scope = models.TextField(blank=True, help_text="Engineering scope or profile expertise")
    considerations = models.TextField(blank=True, help_text="Design considerations or benefits")
    deliverables = models.TextField(blank=True)
    process = models.TextField(blank=True)
    faq = models.TextField(blank=True, help_text="One question | answer pair per line")
    services = models.ManyToManyField("services.Service", blank=True)
    position = models.PositiveSmallIntegerField(default=0)
    is_featured = models.BooleanField(default=False)
    is_published = models.BooleanField(default=False, verbose_name="Visible in demo")
    content_source = models.CharField(max_length=180, default="Fictional editorial study")

    objects = SampleQuerySet.as_manager()

    class Meta:
        ordering = ("position", "pk")
        verbose_name = "demonstration entry"
        verbose_name_plural = "Demonstration content"

    def __str__(self):
        return f"Demo · {self.title}"

    def clean(self):
        if self.is_published:
            required = {"project": ["year", "location", "scope", "considerations"],
                        "person": ["role", "scope"],
                        "service": ["scope", "considerations", "deliverables", "process", "faq"]}
            missing = [f for f in required.get(self.kind, []) if not getattr(self, f)]
            if missing:
                raise ValidationError("Complete " + ", ".join(missing))
        if any(len(line.split("|")) != 2 or not all(x.strip() for x in line.split("|"))
               for line in self.faq.splitlines()):
            raise ValidationError({"faq": "Use one question | answer per line."})

    @property
    def questions(self):
        return [line.split("|") for line in self.faq.splitlines()]

    def get_absolute_url(self):
        return reverse("demo-detail", args=[self.slug])


class Picture(Record):
    sample = models.ForeignKey(Sample, related_name="pictures", on_delete=models.CASCADE)
    position = models.PositiveSmallIntegerField(help_text="Use zero for the cover")
    asset = models.SlugField(blank=True, editable=False)
    image = models.ImageField(storage=private_storage, upload_to=upload_path,
                              validators=[validate_image], blank=True)
    image_alt = models.CharField(max_length=220)
    image_source = models.CharField(max_length=200, default="Original AI illustration")
    rights_confirmed = models.BooleanField(default=False)

    class Meta:
        ordering = ("position",)
        constraints = [models.UniqueConstraint(fields=["sample", "position"], name="demo_frame")]

    def clean(self):
        if not (self.image or self.asset) or not self.rights_confirmed:
            raise ValidationError("Supply a cleared image and confirm rights.")

    def path(self, small=False) -> Path:
        if self.image:
            return Path(self.image.path)
        suffix = "-sm" if small else ""
        return settings.BASE_DIR / "demo" / "art" / f"{self.asset}{suffix}.webp"

    @property
    def width(self):
        return self.image.width if self.image else (400 if self.sample.kind == "person" else 740)

    @property
    def height(self):
        return self.image.height if self.image else (400 if self.sample.kind == "person" else 300)
