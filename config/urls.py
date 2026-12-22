from django.conf import settings
from django.contrib import admin
from django.contrib.sitemaps.views import sitemap
from django.urls import path

from core import sitemaps, views

urlpatterns = [
    path("", views.home, name="home"),
    path("work/", views.work, name="work"),
    path("work/<slug:slug>/", views.project_detail, name="project"),
    path("about/", views.about, name="about"),
    path("resume/", views.resume, name="resume"),
    path("resume/view/", views.resume_file, name="resume-view"),
    path("resume/download/", views.resume_file, {"download": True}, name="resume-download"),
    path("contact/", views.contact, name="contact"),
    path("robots.txt", views.robots, name="robots"),
    path("healthz/", views.healthz, name="healthz"),
    path("sitemap.xml", sitemap, {"sitemaps": {"pages": sitemaps.Pages, "projects": sitemaps.Projects}}, name="sitemap"),
    path("admin/", admin.site.urls),
]
if settings.SERVE_MEDIA:
    urlpatterns.append(path("media/<path:path>", views.media))
