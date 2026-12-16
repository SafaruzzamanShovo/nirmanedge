from dataclasses import dataclass

from core.images import PROPOSAL_IMAGES, Image


@dataclass(frozen=True)
class Project:
    slug: str
    name: str
    status: str
    year: int
    location: str
    summary: str
    images: tuple[Image, ...]


PROJECTS = (
    Project(
        "kamal-palace", "Kamal Palace", "Proposed", 2026,
        "Kuchaitoli, Cumilla Sadar",
        "Kamal Palace is a proposed two-unit residential building in Kuchaitoli, Cumilla Sadar. The project page lists 2026.",
        PROPOSAL_IMAGES,
    ),
)