from django.contrib.sitemaps import Sitemap
from django.urls import reverse

from .models import Project


class Pages(Sitemap):
    def items(self):
        return ["home", "work", "about", "resume", "contact"]

    def location(self, item):
        return reverse(item)


class Projects(Sitemap):
    def items(self):
        return Project.objects.published()

    def lastmod(self, project):
        return project.updated
