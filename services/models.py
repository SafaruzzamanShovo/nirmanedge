from django.db import models

from core.models import Content, Illustrated


class Service(Content):
    category = models.CharField(
        max_length=12, choices=[(s, s) for s in ("Design", "Review", "Site")],
    )
    brief = models.TextField()


class ServiceImage(Illustrated):
    image_required = True
    service = models.ForeignKey(Service, on_delete=models.CASCADE, related_name="images")