from dataclasses import dataclass


@dataclass(frozen=True)
class Image:
    key: str
    width: int
    height: int
    alt: str
    caption: str

    @property
    def src(self) -> str:
        return f"images/{self.key}-{self.width}.webp"

    @property
    def medium(self) -> str:
        return f"images/{self.key}-1024.webp"

    @property
    def preview(self) -> str:
        if self in PROPOSAL_IMAGES:
            return f"images/{self.key}-560.webp"
        return self.small

    @property
    def small(self) -> str:
        return f"images/{self.key}-640.webp"


DUSK = Image("dusk", 1672, 941, "A concrete gallery at dusk", "Concrete at dusk")
COURT = Image("court", 1672, 941, "Light through a brick screen", "Courtyard light")
FINS = Image("concrete", 1774, 887, "Concrete fins in sunlight", "Façade rhythm")
STUDIES = (DUSK, COURT, FINS)
PROPOSAL_IMAGES = (
    Image("p5", 1280, 1600, "Proposed building seen from the corner", "Corner view"),
    Image("p1", 1395, 1600, "Proposed building from the front", "Front elevation"),
    Image("p2", 1600, 1573, "Aerial view of the proposal", "Aerial view"),
    Image("p3", 1600, 900, "Roof-level view of the proposal", "Roof level"),
    Image("p4", 1600, 900, "Street view of the proposed entrance", "Street entrance"),
)
ASSETS = {item.key: item for item in (*STUDIES, *PROPOSAL_IMAGES)}