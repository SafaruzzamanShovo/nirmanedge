from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", include("core.urls")),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

if settings.DEMO_MODE:
    from demo import views

    urlpatterns += [
        path("demo/<slug:slug>/", views.detail, name="demo-detail"),
        path("demo/art/<int:pk>/<str:size>/", views.artwork, name="demo-art"),
    ]
