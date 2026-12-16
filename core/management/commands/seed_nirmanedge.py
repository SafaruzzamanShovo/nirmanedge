"""Import the approved snapshot once per stable identity."""
from django.core.management.base import BaseCommand
from django.db import transaction
from django.utils.text import slugify

from blog.content import ARTICLES
from blog.models import Article, Category, Tag
from core.images import STUDIES, Image
from core.models import Content, CoreValue, HeroSlide, ProcessStep, SiteSettings
from projects.content import PROJECTS
from projects.models import Project, ProjectCategory, ProjectImage
from services.content import SERVICES
from services.models import Service
from team.content import ADVISOR, TEAM
from team.models import Advisor, Department, TeamMember


def asset_fields(image: Image) -> dict:
    return {
        "bundled_image": image.key,
        "image_alt": image.alt,
        "rights_confirmed": True,
    }


class Command(BaseCommand):
    help = "Insert missing approved NirmanEdge content without updating existing records."

    def insert(self, model: type[Content], key: str, title: str, **fields):
        existing = model.objects.filter(seed_key=key).first()
        if existing:
            return existing, False
        slug = fields.pop("slug", slugify(title))
        if model.objects.filter(slug=slug).exists() or (
            model is SiteSettings and model.objects.exists()
        ):
            self.stdout.write(f"Skipped existing {model.__name__} for {key}")
            return None, False
        obj = model.objects.create(
            seed_key=key, title=title, slug=slug,
            is_published=fields.pop("is_published", True), **fields,
        )
        self.created += 1
        return obj, True

    @transaction.atomic
    def handle(self, *args, **options):
        self.created = 0
        self.insert(
            SiteSettings, "company", "NirmanEdge Engineering Consultants",
            brand="NirmanEdge", subtitle="Engineering Consultants",
            location="Cumilla, Bangladesh",
            address="8/3, Cumilla Heart, Pubali Chattar, Kandirpar, Cumilla",
            email="nirmanedge@gmail.com", whatsapp="https://wa.me/8801620602180",
            phones="+88 01402 536 486\n+88 01710 330 386\n+88 01521 301 685",
            headline="Engineering", emphasis="that endures",
            practice_title="Engineering and architecture in Cumilla, Bangladesh.",
            practice_text="NirmanEdge Engineering Consultants brings site investigation, building design and construction management together.",
            description="NirmanEdge Engineering Consultants is an engineering consultancy based in Cumilla, Bangladesh.",
            about_text="A building begins with a piece of land. Surveying describes its boundaries, soil investigation explores the ground and architectural planning looks at how people will use the space.\n\nOur services also cover structural and MEP design, project review, plan approval assistance and construction management.",
            why_intro="A single building raises questions across several disciplines. Choose the expertise that fits your next decision.",
            meta_description="Engineering and architectural services in Cumilla, Bangladesh.",
        )
        for i, image in enumerate(STUDIES):
            self.insert(
                HeroSlide, image.key, image.caption, position=i,
                image_credit="AI architectural study", **asset_fields(image),
            )
        # Review-only value statements from the original inventory.
        for i, title in enumerate(("Precision", "Quality", "Reliability", "Safety")):
            self.insert(CoreValue, slugify(title), title, position=i, is_published=False)
        steps = (
            ("Understanding a site", "Land surveying and soil investigation address two different questions. What are the boundaries of the plot, and what lies below it?"),
            ("Connecting design decisions", "A layout affects more than room sizes. Consider how the structure and the mechanical, electrical and plumbing systems fit within the same plan."),
            ("Reviewing a proposal", "Project vetting gives a separate review of architectural and structural drawings. For an existing building, an engineering assessment may be a better starting point."),
        )
        for i, (title, text) in enumerate(steps):
            self.insert(ProcessStep, slugify(title), title, description=text, position=i)
        for i, item in enumerate(SERVICES):
            self.insert(
                Service, item.slug, item.name, position=i,
                category=item.category, description=item.summary, brief=item.brief,
            )
        residential, _ = self.insert(ProjectCategory, "residential", "Residential")
        for item in PROJECTS:
            project, _ = self.insert(
                Project, item.slug, item.name, category=residential,
                location=item.location, year=item.year,
                status=Project.Status.PROPOSED, description=item.summary,
            )
            if project:
                for i, image in enumerate(item.images):
                    key = f"{item.slug}-{image.key}"
                    self.insert(
                        ProjectImage, key, image.caption, slug=key,
                        project=project, position=i, **asset_fields(image),
                    )
        groups = {}
        for i, person in enumerate(TEAM):
            if person.group not in groups:
                groups[person.group], _ = self.insert(
                    Department, slugify(person.group), person.group, position=i,
                )
            if groups[person.group]:
                self.insert(
                    TeamMember, slugify(person.name), person.name, role=person.role,
                    department=groups[person.group], position=i,
                )
        self.insert(Advisor, "advisor", ADVISOR.name, role=ADVISOR.role)
        category, _ = self.insert(Category, "guides", "Project guides")
        tag, _ = self.insert(Tag, "planning", "Planning")
        if category:
            for i, post in enumerate(ARTICLES):
                article, created = self.insert(
                    Article, post.slug, post.title, position=i, slug=post.slug,
                    category=category, description=post.lead,
                    body="\n\n".join(f"{h}\n{p}" for h, p in post.sections),
                    image_credit="AI architectural study", **asset_fields(post.image),
                )
                if created and tag:
                    article.tags.add(tag)
        self.stdout.write(self.style.SUCCESS(f"Created {self.created} content records."))