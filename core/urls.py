from django.conf import settings
from django.urls import path, re_path

from blog import views as blog
from inquiries.views import contact
from projects import views as projects
from services import views as services
from team import views as team

from . import seo, views

app_name = "core"
urlpatterns = [
    path("favicon.ico", views.favicon, name="favicon"),
    path("sitemap.xml", seo.sitemap, name="sitemap"),
    path("robots.txt", seo.robots, name="robots"),
    re_path(r"^(?P<path>about|services|project|why-us|contact-us|project/kamal-palace)/$",
            seo.legacy_slash),
    path("", views.home, name="home"),
    path("about", views.about, name="about"),
    path("why-us", views.why, name="why"),
    path("services", services.service_list, name="services"),
    path("services/<slug:slug>", services.service_detail, name="service"),
    path("project", projects.project_list, name="projects"),
    path("project/<slug:slug>", projects.project_detail, name="project"),
    path("team", team.team, name="team"),
    path("advisor", team.advisor, name="advisor"),
    path("blog", blog.blog, name="blog"),
    path("blog/<slug:slug>", blog.article, name="article"),
    path("contact-us", contact, name="contact"),
    path("contact-us/consultation", contact, {"consultation": True}, name="consultation"),
]

if getattr(settings, "LOCAL_CONCEPTS", False):
    from .concepts import concept

    urlpatterns += [
        path(f"concept-{key}/", concept, {"variant": key}, name=f"concept-{key}")
        for key in "abc"
    ]