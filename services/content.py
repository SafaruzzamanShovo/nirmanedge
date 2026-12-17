from dataclasses import dataclass

from django.utils.text import slugify


@dataclass(frozen=True)
class Service:
    name: str
    category: str
    summary: str
    brief: str

    @property
    def slug(self) -> str:
        return slugify(self.name)


SERVICES = (
    Service(
        "Structural Design", "Design",
        "RCC and steel structural design for residential, commercial and industrial buildings, following BNBC standards.",
        "Describe the intended use of each floor and any open spans. List the plans and site records you have.",
    ),
    Service(
        "Architectural Design", "Design",
        "Architectural planning with functional layouts, modern elevations, space optimization and complete building drawings.",
        "Tell us who will use the space, how rooms should connect and where the site is located.",
    ),
    Service(
        "Interior Solution", "Design",
        "Interior design for homes, offices and commercial spaces, including material selection, furniture layout and lighting concepts.",
        "List the rooms, activities and existing finishes or furniture you plan to keep.",
    ),
    Service(
        "Detailed Engineering Assessment", "Review",
        "Engineering assessment, analysis, calculations and technical documentation for construction projects.",
        "Explain the question you need answered. Note any changes to the building and previous reports.",
    ),
    Service(
        "Project Vetting", "Review",
        "Independent review of structural and architectural drawings for compliance, safety and project feasibility.",
        "Identify the drawing revisions, the decision they inform and any open questions.",
    ),
    Service(
        "MEP Design", "Design",
        "Mechanical, electrical and plumbing design, including electrical layouts, plumbing systems and HVAC planning.",
        "Describe occupancy, major equipment and available utility connections.",
    ),
    Service(
        "Soil Investigation", "Site",
        "Soil testing, borehole investigation and foundation recommendations for safe construction.",
        "Share the proposed use of the building and describe access to the site.",
    ),
    Service(
        "Land Surveying", "Site",
        "Digital land, topographic and boundary surveys and site measurement using modern survey equipment.",
        "Identify the plot, the purpose of the survey and any existing boundary records.",
    ),
    Service(
        "Plan Approval", "Review",
        "Assistance with City Corporation and Municipality plan approval, including the required engineering documents.",
        "Name the relevant authority and your submission stage. List any outstanding review comments.",
    ),
    Service(
        "Construction Management", "Site",
        "Site supervision, quality control, project scheduling and contractor coordination.",
        "Describe the current stage of construction, contractors involved and coordination needs.",
    ),
)

# Earlier seed wording, used only to recognise untouched records.
PREVIOUS_SUMMARIES = {
    "structural-design": "Design reinforced concrete and steel structures for residential, commercial and industrial buildings.",
    "architectural-design": "Plan layouts, elevations and space use, and prepare building drawings.",
    "interior-solution": "Plan furniture, lighting and finishes for homes, offices and commercial spaces.",
    "detailed-engineering-assessment": "Assess construction projects through technical analysis, calculations and documentation.",
    "project-vetting": "Review architectural and structural drawings for compliance, safety and feasibility.",
    "mep-design": "Plan mechanical, electrical and plumbing systems, including electrical layouts and HVAC.",
    "soil-investigation": "Investigate boreholes, test soil and recommend foundation options.",
    "land-surveying": "Measure sites and carry out digital, topographic and boundary surveys.",
    "plan-approval": "Prepare engineering documents and help with municipal and city corporation plan applications.",
    "construction-management": "Supervise site work, check quality, manage schedules and coordinate contractors.",
}
