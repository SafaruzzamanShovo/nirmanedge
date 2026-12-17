import json

from django import template
from django.templatetags.static import static
from django.urls import reverse
from django.utils.html import format_html
from django.utils.safestring import mark_safe
from django.utils.text import Truncator

from core.seo import PAGES, absolute, indexable

register = template.Library()
PARENTS = {
    "service": ("services", "Services"), "project": ("projects", "Projects"),
    "article": ("blog", "Blog"), "advisor": ("team", "Team"),
    "consultation": ("contact", "Contact"),
}


@register.simple_tag(takes_context=True)
def metadata(context) -> dict:
    request = context["request"]
    route = request.resolver_match.url_name
    site = context["site"]
    brand = site.brand if site else "NirmanEdge"
    company = site.title if site else "NirmanEdge Engineering Consultants"
    record = site if route == "home" else context.get("seo")
    title, summary = PAGES.get(route, (context["title"], ""))
    if record:
        if route == "service":
            title = f"{record.title} in Cumilla"
        if route == "advisor":
            summary = f"Meet {record.title}, {record.role} at {company} in Cumilla."
        if route != "home":
            description = record.summary if route == "project" else record.description
            summary = description or summary or f"Explore {title} from {company}."
        title = record.seo_title or title
        summary = record.meta_description or summary

    path = reverse("core:" + route, kwargs=request.resolver_match.captured_kwargs)
    page = context.get("page")
    if page is not None and page.number > 1 and not {"q", "category", "tag", "status"}.intersection(request.GET):
        path += f"?page={page.number}"
        title += f" · Page {page.number}"
        summary = f"Page {page.number}. {summary}"
    url = absolute(path)
    image = absolute(static("images/share.jpg"))
    alt = f"{company}, Cumilla, Bangladesh"
    if route == "project" and record.gallery:
        cover = record.gallery[0]
        if cover.asset:
            image = cover.image_url
            if image.startswith("/"):
                image = absolute(image)
            alt = cover.image_alt

    graph = []
    if route != "home":
        crumbs = [("Home", absolute(reverse("core:home")))]
        if route in PARENTS:
            parent, name = PARENTS[route]
            crumbs.append((name, absolute(reverse("core:" + parent))))
        crumbs.append((title, url))
        graph.append({"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": pos, "name": label, "item": link}
            for pos, (label, link) in enumerate(crumbs, 1)
        ]})
    if site and route in ("home", "contact", "about"):
        graph.append({
            "@type": "LocalBusiness", "@id": absolute("/#business"),
            "name": company, "url": absolute("/"), "image": image,
            "email": site.email, "telephone": site.phones.partition("\n")[0].strip().replace(" ", ""),
            "address": {"@type": "PostalAddress", "streetAddress": site.address,
                        "addressLocality": "Cumilla", "addressCountry": "BD"},
        })
    return {
        "title": title if brand.casefold() in title.casefold() else f"{title} | {brand}",
        "description": Truncator(" ".join(summary.split())).chars(170),
        "url": url, "image": image, "alt": alt, "site": company,
        "type": "article" if route == "article" else "website",
        "index": indexable(request), "graph": graph,
    }


@register.simple_tag
def structured_data(graph: list) -> str:
    # JSON data only. Escape HTML delimiters even in administrator-supplied text.
    data = json.dumps({"@context": "https://schema.org", "@graph": graph})
    data = data.translate({60: r"\u003C", 62: r"\u003E", 38: r"\u0026"})
    return format_html('<script type="application/ld+json">{}</script>', mark_safe(data))