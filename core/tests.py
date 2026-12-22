import io
import re
import shutil
import tempfile
import time
from pathlib import Path
from unittest import mock

from django.contrib.auth import get_user_model
from django.core import mail
from django.core.files.uploadedfile import SimpleUploadedFile
from django.core.management import call_command
from django.test import TestCase, override_settings
from django.urls import reverse
from PIL import Image

from core.models import CaseSection, ContactMessage, Profile, Project, ProjectMedia, Resume

MEDIA = tempfile.mkdtemp()
SEED_PDF = Path(__file__).parent / "seed/Purva_Agrawal_UIUX_Resume.pdf"


def picture(name="shot.png", size=(1800, 1200)):
    buffer = io.BytesIO()
    Image.new("RGB", size, "#6A4A91").save(buffer, "PNG")
    return SimpleUploadedFile(name, buffer.getvalue(), "image/png")


@override_settings(MEDIA_ROOT=MEDIA, SECURE_SSL_REDIRECT=False, STORAGES={
    "default": {"BACKEND": "django.core.files.storage.FileSystemStorage"},
    "staticfiles": {"BACKEND": "django.contrib.staticfiles.storage.StaticFilesStorage"}})
class SiteCase(TestCase):
    @classmethod
    def setUpTestData(cls):
        call_command("seed_portfolio", stdout=io.StringIO())

    @classmethod
    def tearDownClass(cls):
        super().tearDownClass()
        shutil.rmtree(MEDIA, ignore_errors=True)


class PageTests(SiteCase):
    def test_every_internal_link_works(self):
        queue, seen = ["/"], set()
        while queue:
            url = queue.pop()
            if url in seen:
                continue
            seen.add(url)
            response = self.client.get(url)
            self.assertEqual(response.status_code, 200, url)
            if "html" in response["Content-Type"]:
                html = response.content.decode()
                self.assertEqual(len(re.findall(r"<h1[ >]", html)), 1, url)
                for href in re.findall(r'<a [^>]*href="([^"]+)"', html):
                    href = href.split("#")[0]
                    if href.startswith("?"):
                        href = url.split("?")[0] + href
                    if href.startswith("/"):
                        queue.append(href)
        for slug in ("truepick", "aqualogica", "brightstep", "chronocampus", "crimesketch-id", "fixora"):
            self.assertIn(f"/work/{slug}/", seen)

    def test_drafts_are_hidden_from_visitors(self):
        Project.objects.create(title="Hidden", subtitle="x", slug="hidden", headline="x", summary="x", project_type="x")
        for project in Project.objects.filter(status="draft"):
            self.assertEqual(self.client.get(project.get_absolute_url()).status_code, 404)
        page = self.client.get("/work/truepick/").content.decode() + self.client.get("/work/").content.decode()
        self.assertNotIn("DRAFT:", page)
        self.assertNotIn("Hidden", page)
        self.assertNotIn("hidden", self.client.get("/sitemap.xml").content.decode())

    def test_every_resume_project_is_public_with_its_exact_name(self):
        work = self.client.get("/work/").content.decode()
        for title, subtitle in (
            ("Aqualogica", "E-commerce Experience Redesign"), ("TruePick", "Smart Shopping Platform"),
            ("BrightStep", "Responsive Educational Web App"), ("ChronoCampus", "College Timetable Management System"),
            ("CrimeSketch ID", "AI-Based Facial Sketch Matching System")):
            project = Project.objects.published().get(title=title, subtitle=subtitle)
            self.assertIn(f'href="{project.get_absolute_url()}"', work)
            self.assertContains(self.client.get(project.get_absolute_url()), subtitle)

    def test_explorations_appear_only_once_published(self):
        self.assertNotContains(self.client.get("/work/"), "Design explorations")
        Project.objects.create(title="Small", subtitle="Practice", slug="small", headline="x", summary="x", project_type="x",
                               group="exploration", status="published")
        self.assertContains(self.client.get("/work/"), "Design explorations")
        self.assertEqual(self.client.get("/work/small/").status_code, 200)

    def test_refresh_replaces_projects_but_keeps_profile_and_messages(self):
        Profile.objects.update(headline="Edited")
        ContactMessage.objects.create(name="A", email="a@example.com", message="Hello there")
        Project.objects.filter(slug="truepick").delete()
        call_command("seed_portfolio", "--refresh-projects", stdout=io.StringIO())
        self.assertTrue(Project.objects.filter(slug="truepick").exists())
        self.assertEqual(Profile.objects.get().headline, "Edited")
        self.assertEqual(ContactMessage.objects.count(), 1)

    def test_fixora_demo_credentials_never_appear(self):
        self.assertNotIn("fixora@", self.client.get("/work/fixora/").content.decode().lower())

    def test_site_survives_an_empty_database(self):
        Project.objects.all().delete()
        Profile.objects.all().delete()
        for name in ("home", "work", "about", "resume", "contact"):
            self.assertEqual(self.client.get(reverse(name)).status_code, 200, name)

    def test_unknown_category_and_page_are_404(self):
        self.assertEqual(self.client.get("/work/?category=nope").status_code, 404)
        self.assertEqual(self.client.get("/nope/").status_code, 404)

    def test_seed_never_overwrites_edits(self):
        Profile.objects.update(headline="Edited")
        call_command("seed_portfolio", stdout=io.StringIO())
        self.assertEqual(Profile.objects.get().headline, "Edited")


class ResumeTests(SiteCase):
    def test_pdf_is_served_unchanged(self):
        original = SEED_PDF.read_bytes()
        view, download = self.client.get("/resume/view/"), self.client.get("/resume/download/")
        self.assertEqual(b"".join(view.streaming_content), original)
        self.assertEqual(b"".join(download.streaming_content), original)
        self.assertTrue(view["Content-Disposition"].startswith("inline"))
        self.assertTrue(download["Content-Disposition"].startswith("attachment"))

    def test_new_resume_replaces_old_and_fake_pdf_is_rejected(self):
        new = Resume.objects.create(file=SimpleUploadedFile("new.pdf", b"%PDF-1.7 new"))
        self.assertEqual(list(Resume.objects.filter(active=True)), [new])
        with self.assertRaises(Exception):
            Resume(file=SimpleUploadedFile("fake.pdf", b"hello")).full_clean()


class ContactTests(SiteCase):
    def send(self, wait=True, **changes):
        self.client.get("/contact/")  # clears any thank-you message from an earlier send
        html = self.client.get("/contact/").content.decode()
        stamp = re.search(r'name="opened" value="([^"]+)"', html).group(1)
        data = {"name": "Asha Rao", "email": "asha@example.com", "message": "We have a junior role open.",
                "opened": stamp, "website": "", **changes}
        now = time.time() + (5 if wait else 0)
        with mock.patch("django.core.signing.time.time", return_value=now):
            return self.client.post("/contact/", data)

    def test_message_is_stored_and_claim_is_honest(self):
        self.assertEqual(self.send().status_code, 302)
        self.assertFalse(ContactMessage.objects.get().email_sent)
        page = self.client.get("/contact/").content.decode()
        self.assertIn("Thank you, Asha", page)
        self.assertNotIn("has been sent to my email", page)
        self.assertNotIn("Thank you", self.client.get("/contact/").content.decode())

    @override_settings(EMAIL_HOST="smtp.example.com", CONTACT_RECIPIENT="p@example.com")
    def test_email_success_and_failure(self):
        self.send(name="Asha\nRao")
        self.assertEqual(len(mail.outbox), 1)
        self.assertEqual(mail.outbox[0].reply_to, ["asha@example.com"])
        with mock.patch("core.views.EmailMessage.send", side_effect=OSError), self.assertLogs("core.views", "ERROR"):
            self.send()
        self.assertEqual(sorted(ContactMessage.objects.values_list("email_sent", flat=True)), [False, True])

    def test_invalid_input_explains_itself(self):
        response = self.send(name="", email="nope", message="hi")
        self.assertEqual(response.status_code, 422)
        for text in ("Enter your name.", "Check the email address", "at least 10 characters"):
            self.assertContains(response, text, status_code=422)
        self.assertFalse(ContactMessage.objects.exists())

    def test_spam_is_blocked(self):
        self.assertEqual(self.send(website="http://spam").status_code, 422)
        self.assertEqual(self.send(wait=False).status_code, 422)
        self.assertEqual(self.send(opened="forged").status_code, 422)
        self.assertFalse(ContactMessage.objects.exists())
        for _ in range(5):
            self.send()
        self.assertContains(self.send(), "several messages", status_code=422)
        self.assertEqual(ContactMessage.objects.count(), 5)

    def test_csrf_is_enforced(self):
        from django.test import Client
        self.assertEqual(Client(enforce_csrf_checks=True).post("/contact/", {}).status_code, 403)


class MediaAndAdminTests(SiteCase):
    def test_images_get_responsive_versions(self):
        project = Project.objects.get(slug="truepick")
        project.cover, project.cover_alt = picture("cover.png"), "Product page"
        project.save()
        section = CaseSection.objects.filter(project=project, kind="compare").first() or CaseSection.objects.create(
            project=project, title="Before and after", kind="compare", published=True)
        for alt in ("Old page", "New page"):
            ProjectMedia.objects.create(project=project, section=section, image=picture(), alt=alt)
        ProjectMedia.objects.create(project=project, image=picture(size=(400, 800)), alt="Phone screen", frame="phone")
        html = self.client.get("/work/truepick/").content.decode()
        for url in set(re.findall(r"/media/[^\s\"]+", html)):
            self.assertEqual(self.client.get(url).status_code, 200, url)
        self.assertIn("640w", html)
        self.assertIn("data-compare", html)
        self.assertIn('alt="Phone screen"', html)
        self.assertNotIn("Cover illustration", html)

    def test_admin_pages_open(self):
        self.client.force_login(get_user_model().objects.create_superuser("purva", "p@example.com", "x"))
        from django.contrib import admin
        for model in admin.site._registry:
            base = f"admin:{model._meta.app_label}_{model._meta.model_name}"
            self.assertEqual(self.client.get(reverse(base + "_changelist")).status_code, 200, base)
            if obj := model.objects.first():
                self.assertEqual(self.client.get(reverse(base + "_change", args=[obj.pk])).status_code, 200, base)
        draft = Project.objects.create(title="Hidden", subtitle="x", slug="hidden", headline="x", summary="x", project_type="x")
        self.assertContains(self.client.get(draft.get_absolute_url()), "Draft preview")


class HostingTests(SiteCase):
    def test_public_pages_are_cached_but_forms_and_signed_in_pages_are_not(self):
        self.assertIn("s-maxage", self.client.get("/work/truepick/")["Cache-Control"])
        self.assertNotIn("s-maxage", self.client.get("/contact/").get("Cache-Control", ""))
        self.client.force_login(get_user_model().objects.create_superuser("p", "p@example.com", "x"))
        self.assertNotIn("s-maxage", self.client.get("/work/truepick/").get("Cache-Control", ""))

    def test_bundled_storage(self):
        from core.storage import BundledAndBlobStorage
        storage = BundledAndBlobStorage()
        name = Project.objects.get(slug="truepick").cover.name
        self.assertTrue(storage.exists(name), "bundled_media is out of date: run tools/bundle_media.sh")
        self.assertEqual(storage.url(name), f"/static/media/{name}")
        self.assertFalse(storage.exists("../manage.py"))
        with mock.patch.dict("os.environ", {"BLOB_READ_WRITE_TOKEN": "vercel_blob_rw_AbC123_secret"}):
            self.assertEqual(storage.url("projects/new one.png"), "https://abc123.public.blob.vercel-storage.com/projects/new%20one.png")

    @override_settings(READ_ONLY=True)
    def test_without_a_database_the_contact_page_points_to_email(self):
        page = self.client.get("/contact/")
        self.assertContains(page, "Email is the best way")
        self.assertNotContains(page, "<form")

    def test_uploads_go_to_blob_and_come_back(self):
        from types import SimpleNamespace

        from django.core.files.base import ContentFile
        from vercel.blob import BlobNotFoundError

        from core.storage import BundledAndBlobStorage
        saved = {}

        def head(url):
            if url not in saved:
                raise BlobNotFoundError()
            return SimpleNamespace(size=len(saved[url]))

        storage = BundledAndBlobStorage()
        with mock.patch.dict("os.environ", {"BLOB_READ_WRITE_TOKEN": "vercel_blob_rw_abc_secret"}), \
                mock.patch("vercel.blob.sync.head_blob", head), \
                mock.patch("vercel.blob.sync.put_blob", lambda name, body, **k: saved.__setitem__(storage.url(name), body)), \
                mock.patch("vercel.blob.sync.get_blob", lambda url, **k: SimpleNamespace(body=saved[url])):
            name = storage.save("projects/new.png", ContentFile(b"image"))
            self.assertEqual(storage.open(name).read(), b"image")
            self.assertNotEqual(storage.save("projects/new.png", ContentFile(b"two")), name)
