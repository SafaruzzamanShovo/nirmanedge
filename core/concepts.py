"""Curated excerpts for local design review only. No publication workflow."""
from django.conf import settings
from django.http import Http404, HttpRequest, HttpResponse
from django.shortcuts import render
from django.views.decorators.cache import never_cache

# Source: docs/CONTENT_INVENTORY.md. No credentials or customer data.
SERVICES = [
    ("Structural Design", "Concrete and steel structures for homes, workplaces and industrial buildings."),
    ("Architectural Design", "Spatial planning, elevations and building drawings."),
    ("Interior Solution", "Furniture layouts, lighting and material selection."),
    ("Detail Engineering Assessment", "Engineering analysis, calculations and technical documentation."),
    ("Project Vetting", "Review of structural and architectural drawings for safety and feasibility."),
    ("MEP Design", "Mechanical, electrical and plumbing layouts, including HVAC planning."),
    ("Soil Investigation", "Borehole investigations, soil testing and foundation recommendations."),
    ("Land Surveying", "Topographic surveys, boundary surveys and site measurements."),
    ("Plan Approval", "Engineering documents for municipal and city corporation applications."),
    ("Construction Management", "Site supervision, quality control, scheduling and contractor coordination."),
]
TEAM = [
    ("Md.Nazmul Shakib", "Founder & CEO, Structural Engineer"),
    ("Shariful Islam Badhon", "Managing Director"),
    ("Nur Hossain Ridoy", "Structural Engineer"),
    ("Md. Shakib Hossen", "Structural Engineer"),
    ("Gazi Md. Safi Rayhan", "Mechanical Engineer"),
    ("Muzahidur Rashid", "Electrical Engineer"),
    ("Md Tofayel Ahmed", "Quality Control Expert"),
    ("Md Shahoriar kobir", "Quality Control Expert"),
]
VALUES = [
    ("Precision", "Check the details that shape a plan."),
    ("Quality", "Review the work at each stage."),
    ("Reliability", "Take responsibility for commitments."),
    ("Safety", "Keep people and site conditions in view."),
]


@never_cache
def concept(request: HttpRequest, variant: str) -> HttpResponse:
    if not settings.DEBUG or request.META.get("REMOTE_ADDR") not in {
        "127.0.0.1", "::1",
    }:
        raise Http404
    context = {
        "variant": variant,
        "services": SERVICES,
        "team": TEAM,
        "values": VALUES,
        "sections": "practice services projects people".split(),
    }
    return render(request, f"concepts/{variant}.html", context)
