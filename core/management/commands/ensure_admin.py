import os

from django.contrib.auth import get_user_model
from django.core.management.base import BaseCommand


class Command(BaseCommand):
    help = "Create the admin login from DJANGO_SUPERUSER_* variables. Does nothing if that user already exists."

    def handle(self, *args, **options):
        User = get_user_model()
        name = os.environ["DJANGO_SUPERUSER_USERNAME"]
        if User.objects.filter(username=name).exists():
            self.stdout.write("Admin login already exists, left unchanged.")
            return
        User.objects.create_superuser(name, os.environ.get("DJANGO_SUPERUSER_EMAIL", ""), os.environ["DJANGO_SUPERUSER_PASSWORD"])
        self.stdout.write("Admin login created.")
