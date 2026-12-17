from django.db import models
from PIL import Image

from core.models import Content, Illustrated, PublicQuerySet


class Department(Content):
    pass


def plain_backdrop(upload, *, white: bool) -> bool:
    """Whether the upper edges of a portrait are see-through, or white where that is allowed."""
    upload.seek(0)
    with Image.open(upload) as source:
        photo = source.convert("RGBA").resize((40, 50))
    upload.seek(0)
    edge = [photo.getpixel((x, y)) for x in (1, 38) for y in (1, 8, 16)]
    return all(a < 20 or (white and min(r, g, b) > 232) for r, g, b, a in edge)


class Person(Illustrated):
    role = models.CharField(max_length=150)
    # Set from each upload. These portraits blend into the coloured tile behind them.
    cutout = models.BooleanField(default=False, editable=False)
    white_backdrop = True

    class Meta(Illustrated.Meta):
        abstract = True

    def save(self, *args, **kwargs):
        if self.image and not self.image._committed:
            self.cutout = plain_backdrop(self.image, white=self.white_backdrop)
        return super().save(*args, **kwargs)

    @property
    def initials(self) -> str:
        return "".join(part[0].upper() for part in self.title.split()[-2:])


class MemberQuerySet(PublicQuerySet):
    def published(self):
        return super().published().filter(department__in=Department.objects.published())


class TeamMember(Person):
    department = models.ForeignKey(Department, on_delete=models.PROTECT, related_name="members")
    objects = MemberQuerySet.as_manager()


class Advisor(Person):
    # This portrait stands on a dark card, so only a transparent picture can rise out of it.
    white_backdrop = False
    education = models.TextField(blank=True, help_text="Verified timeline, one dated entry per line")
    memberships = models.TextField(blank=True)
    specialization = models.TextField(blank=True)
    training = models.TextField(blank=True, help_text="Confirmed international training")
    experience = models.TextField(blank=True)