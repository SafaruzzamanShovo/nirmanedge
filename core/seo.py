"""Shared public URL and crawler policy."""
from urllib.parse import urlsplit

from django.conf import settings
from django.http import Http404, HttpRequest, HttpResponse, HttpResponsePermanentRedirect
from django.shortcuts import render
from django.urls import reverse
from django.utils.cache import patch_vary_headers

from blog.models import Article
from projects.models import Project
from services.models import Service
from team.models import Advisor

PAGES = {
    "home": ("Engineering consultancy in Cumilla, Bangladesh",
             "Discuss structural design, architecture, site investigation and construction management with NirmanEdge Engineering Consultants in Cumilla."),
    "about": ("About NirmanEdge Engineering Consultants",
              "Learn how our Cumilla practice connects land surveying, soil investigation, architecture and structural design."),
    "services": ("Engineering and architectural services",
                 "Compare design, assessment and site services in Cumilla and find out what to bring to your first discussion."),
    "projects": ("Engineering projects and proposals",
                 "Explore the project portfolio by category and stage. Review locations, proposal images and project details."),
    "team": ("Our engineering and architecture team",
             "Meet the people working in management, engineering, building services, architecture and quality control at NirmanEdge."),
    "why": ("How we approach a building project",
            "Find out where to begin with a building project, from reviewing the site to choosing the right design services."),
    "blog": ("Building design and project guides",
             "Read practical guides to preparing a project brief and understanding a building design proposal."),
    "contact": ("Contact our Cumilla office",
                "Find the NirmanEdge office in Kandirpar, Cumilla. Call, email, use WhatsApp or send an engineering enquiry."),
    "consultation": ("Request an engineering consultation",
                     "Tell the Cumilla team about your project, choose a service and suggest a consultation date."),
}
DETAILS = {"service": Service, "project": Project, "article": Article}


def absolute(path: str) -> str:
    return settings.PUBLIC_ORIGIN + path


def public_host(request: HttpRequest) -> bool:
    return settings.ALLOW_INDEXING and request.get_host() == urlsplit(settings.PUBLIC_ORIGIN).netloc


def indexable(request: HttpRequest) -> bool:
    route = request.resolver_match
    return (
        public_host(request) and request.method in ("GET", "HEAD")
        and route is not None and route.namespace == "core"
        and route.url_name is not None and not route.url_name.startswith("concept-")
        and not {"q", "category", "tag", "status", "service"}.intersection(request.GET)
    )


class IndexPolicy:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        response = self.get_response(request)
        if response.status_code >= 400 or not indexable(request):
            response["X-Robots-Tag"] = "noindex, nofollow"
        patch_vary_headers(response, ["Host"])
        return response


def robots(request: HttpRequest) -> HttpResponse:
    # Allow crawlers to see noindex on non-public environments.
    body = "User-agent: *\nAllow: /\n"
    if public_host(request):
        body += "Sitemap: " + absolute(reverse("core:sitemap")) + "\n"
    return HttpResponse(body, content_type="text/plain; charset=utf-8")


def sitemap(request: HttpRequest) -> HttpResponse:
    if not public_host(request) and not settings.DEBUG:
        raise Http404
    paths = [reverse("core:" + key) for key in PAGES]
    if Advisor.objects.published().exists():
        paths.append(reverse("core:advisor"))
    for key, model in DETAILS.items():
        paths.extend(reverse("core:" + key, args=[slug])
                     for slug in model.objects.published().values_list("slug", flat=True))
    return render(request, "sitemap.xml", {"urls": [absolute(path) for path in paths]},
                  content_type="application/xml")


def permanent(request: HttpRequest, path: str) -> HttpResponse:
    query = request.GET.urlencode()
    return HttpResponsePermanentRedirect(path + ("?" + query if query else ""))


def legacy_slash(request: HttpRequest, path: str) -> HttpResponse:
    if request.method not in ("GET", "HEAD"):
        raise Http404
    if path == "project/kamal-palace":
        slug = Project.objects.published().filter(seed_key="kamal-palace").values_list(
            "slug", flat=True
        ).first()
        if not slug:
            raise Http404
        return permanent(request, reverse("core:project", args=[slug]))
    return permanent(request, "/" + path)