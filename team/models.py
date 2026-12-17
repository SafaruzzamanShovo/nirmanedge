from django.db import models

from core.models import Content, Illustrated, PublicQuerySet


class Department(Content):
    pass


class Person(Illustrated):
    role = models.CharField(max_length=150)

    class Meta(Illustrated.Meta):
        abstract = True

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
    education = models.TextField(blank=True, help_text="Verified timeline, one dated entry per line")
    memberships = models.TextField(blank=True)
    specialization = models.TextField(blank=True)
    training = models.TextField(blank=True, help_text="Confirmed international training")
    experience = models.TextField(blank=True)