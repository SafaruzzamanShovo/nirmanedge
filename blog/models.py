from django.db import models

from core.models import Content, Illustrated, PublicQuerySet


class Category(Content):
    class Meta(Content.Meta):
        verbose_name_plural = "categories"


class Tag(Content):
    pass


class ArticleQuerySet(PublicQuerySet):
    def published(self):
        return super().published().filter(category__in=Category.objects.published())


class Article(Illustrated):
    category = models.ForeignKey(Category, on_delete=models.PROTECT, related_name="articles")
    tags = models.ManyToManyField(Tag, blank=True, related_name="articles")
    body = models.TextField(help_text="Separate sections with a blank line. First line is a heading.")
    objects = ArticleQuerySet.as_manager()

    @property
    def sections(self) -> list[tuple[str, str]]:
        result = []
        for paragraph in self.body.replace("\r\n", "\n").split("\n\n"):
            heading, separator, text = paragraph.strip().partition("\n")
            if heading:
                result.append((heading, text) if separator else ("", heading))
        return result