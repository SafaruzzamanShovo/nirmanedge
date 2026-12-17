from pathlib import Path
from uuid import uuid4

from django.core.exceptions import ValidationError
from django.core.validators import RegexValidator
from django.db import models
from django.templatetags.static import static
from django.utils import timezone
from PIL import Image

from .images import ASSETS


def upload_path(instance, filename: str) -> str:
    return f"editorial/{uuid4().hex}{Path(filename).suffix.lower()}"


def validate_image(value) -> None:
    if getattr(value, "_committed", False):
        return
    if value.size > 8 * 1024 * 1024:
        raise ValidationError("Images must be at most 8 MB.")
    formats = {".jpg": "JPEG", ".jpeg": "JPEG", ".png": "PNG", ".webp": "WEBP"}
    try:
        value.seek(0)
        with Image.open(value) as img:
            if img.format != formats.get(Path(value.name).suffix.lower()):
                raise ValidationError("Use a JPEG, PNG or WebP with a matching extension.")
            if img.width * img.height > 24_000_000 or getattr(img, "is_animated", False):
                raise ValidationError("Choose a still image under 24 megapixels.")
            img.verify()
        value.seek(0)
        with Image.open(value) as img:
            img.load()
    except (OSError, ValueError, SyntaxError, Image.DecompressionBombError) as exc:
        raise ValidationError("The image is damaged or unreadable.") from exc
    finally:
        value.seek(0)


class Record(models.Model):
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        abstract = True

    def save(self, *args, **kwargs):
        self.full_clean()
        return super().save(*args, **kwargs)


class PublicQuerySet(models.QuerySet):
    def published(self):
        return self.filter(is_published=True, publish_at__lte=timezone.now())


class Content(Record):
    seed_key = models.CharField(max_length=140, unique=True, null=True, editable=False)
    title = models.CharField(max_length=180)
    slug = models.SlugField(max_length=180, unique=True)
    description = models.TextField(blank=True)
    position = models.PositiveIntegerField(default=0)
    is_published = models.BooleanField(default=False)
    publish_at = models.DateTimeField(default=timezone.now)
    seo_title = models.CharField(max_length=150, blank=True)
    meta_description = models.CharField(max_length=320, blank=True)

    objects = PublicQuerySet.as_manager()

    class Meta:
        abstract = True
        ordering = ("position", "pk")
        indexes = [models.Index(fields=["is_published", "publish_at"])]


    def __str__(self):
        return self.title


class Illustrated(Content):
    image = models.ImageField(
        upload_to=upload_path, validators=[validate_image], blank=True,
        help_text="Only upload cleared, public derivatives without private metadata.",
    )
    bundled_image = models.CharField(
        max_length=30, choices=[(key, img.caption) for key, img in ASSETS.items()],
        blank=True, help_text="Used when no file is uploaded.",
    )
    image_alt = models.CharField(max_length=250, blank=True)
    rights_confirmed = models.BooleanField(default=False)
    image_credit = models.CharField(max_length=200, blank=True)
    image_required = False

    class Meta(Content.Meta):
        abstract = True

    def clean(self):
        super().clean()
        if self.image and not self.rights_confirmed:
            raise ValidationError({"rights_confirmed": "Confirm upload rights first."})
        if not self.is_published:
            return
        if self.image or self.bundled_image:
            if not self.image_alt.strip() or not self.rights_confirmed:
                raise ValidationError("Confirm image rights and supply alternative text.")
        elif self.image_required:
            raise ValidationError("A published image needs an upload or bundled asset.")

    @property
    def asset(self):
        if not self.rights_confirmed or not self.image_alt:
            return None
        if self.image:
            return self.image
        return ASSETS.get(self.bundled_image)

    @property
    def image_url(self) -> str:
        if not self.asset:
            return ""
        return self.image.url if self.image else static(self.asset.src)


class SiteSettings(Content):
    singleton = models.BooleanField(default=True, unique=True, editable=False)
    brand = models.CharField(max_length=60)
    subtitle = models.CharField(max_length=100)
    location = models.CharField(max_length=120)
    address = models.CharField(max_length=250)
    email = models.EmailField()
    phones = models.TextField(help_text="One business number per line.")
    whatsapp = models.URLField(validators=[RegexValidator(r"^https://wa\.me/\d+$")])
    headline = models.CharField(max_length=90)
    emphasis = models.CharField(max_length=90)
    practice_title = models.CharField(max_length=180)
    practice_text = models.TextField()
    about_heading = models.CharField(max_length=160, default="From the site to the structure.")
    about_text = models.TextField(blank=True)
    services_intro = models.TextField(
        default="Choose a discipline to see its scope and what to bring to a first discussion."
    )
    team_intro = models.TextField(
        default="Meet the people working across management, structural design, building services and quality control."
    )
    contact_heading = models.CharField(max_length=100, default="Discuss a project")
    why_intro = models.TextField(blank=True)

    class Meta(Content.Meta):
        verbose_name_plural = "site settings"
        permissions = [
            ("publish_content", "Can publish all website content"),
            ("publish_editorial", "Can publish general editorial content"),
        ]
        constraints = [models.CheckConstraint(
            condition=models.Q(singleton=True), name="one_site_settings",
        )]

    def clean(self):
        super().clean()
        check = RegexValidator(r"^\+?[0-9 ]{7,24}$", "Use digits and spaces.")
        for phone in (self.phones or "").splitlines():
            check(phone)


class HeroSlide(Illustrated):
    image_required = True


class CoreValue(Content):
    pass


class ProcessStep(Content):
    pass


class Strength(Content):
    """A reason clients choose the practice."""
