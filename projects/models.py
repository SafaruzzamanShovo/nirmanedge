from django.core.exceptions import ValidationError
from django.core.validators import MaxValueValidator, MinValueValidator
from django.db import models

from core.models import Content, Illustrated, PublicQuerySet


class ProjectCategory(Content):
    class Meta(Content.Meta):
        verbose_name_plural = "project categories"


class ProjectQuerySet(PublicQuerySet):
    def published(self):
        return super().published().filter(
            models.Q(category__isnull=True)
            | models.Q(category__in=ProjectCategory.objects.published())
        )


class Project(Content):
    class Status(models.TextChoices):
        PROPOSED = "proposed", "Proposed"
        ONGOING = "ongoing", "Ongoing"
        COMPLETED = "completed", "Completed"

    category = models.ForeignKey(
        ProjectCategory, null=True, blank=True, on_delete=models.PROTECT,
        related_name="projects",
    )
    status = models.CharField(
        max_length=12, choices=Status, default=Status.PROPOSED, db_index=True,
    )
    client_name = models.CharField(max_length=180, blank=True)
    client_permission = models.BooleanField(default=False)
    location = models.CharField(max_length=180)
    year = models.PositiveSmallIntegerField(
        validators=[MinValueValidator(1000), MaxValueValidator(9999)], db_index=True,
    )
    project_type = models.CharField(max_length=120, blank=True)
    design_scope = models.TextField(blank=True)
    services = models.ManyToManyField("services.Service", blank=True, related_name="projects")
    objects = ProjectQuerySet.as_manager()

    class Meta(Content.Meta):
        permissions = [("publish_projects", "Can publish portfolio content")]
        constraints = [
            models.CheckConstraint(
                condition=models.Q(status__in=["proposed", "ongoing", "completed"]),
                name="valid_project_status",
            ),
            models.CheckConstraint(
                condition=models.Q(client_permission=False) | ~models.Q(client_name=""),
                name="client_permission_requires_name",
            ),
        ]

    def clean(self):
        super().clean()
        if self.client_permission and not self.client_name.strip():
            raise ValidationError({"client_name": "Enter the approved client name."})

    @property
    def summary(self) -> str:
        """Public description without the audit note on the year, shown separately."""
        return self.description.removesuffix(f" The project page lists {self.year}.")

    @property
    def public_client(self) -> str:
        return self.client_name if self.client_permission else ""


class ProjectImage(Illustrated):
    image_required = True
    project = models.ForeignKey(Project, on_delete=models.CASCADE, related_name="images")