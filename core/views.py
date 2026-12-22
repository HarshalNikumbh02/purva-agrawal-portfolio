import hashlib
import logging
from datetime import timedelta

from django.conf import settings
from django.core.mail import EmailMessage
from django.db.models import Prefetch
from django.http import FileResponse, Http404, HttpResponse
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse
from django.utils import timezone
from django.views.static import serve
from django.views.decorators.http import require_GET, require_http_methods

from .forms import ContactForm
from .models import (CaseSection, Category, Certification, ContactMessage, Education, Experience, ProcessStep,
                     Project, Resume, SkillGroup)

log = logging.getLogger(__name__)


def roles():
    return Experience.objects.filter(parent=None, published=True).prefetch_related("projects")


def home(request):
    return render(request, "core/home.html", {
        "projects": Project.objects.published().filter(featured=True)[:4],
        "more_projects": Project.objects.published().filter(featured=False, group=Project.Group.CASE),
        "hero_project": Project.objects.published().filter(slug="truepick").first(),
        "skill_groups": SkillGroup.objects.prefetch_related("skills"),
        "steps": ProcessStep.objects.all(),
        "roles": roles(),
    })


def work(request):
    projects = Project.objects.published().prefetch_related("categories")
    categories = Category.objects.filter(projects__in=projects).distinct()
    current = None
    if slug := request.GET.get("category"):
        current = get_object_or_404(categories, slug=slug)
        projects = projects.filter(categories=current)
    return render(request, "core/work.html", {
        "projects": [p for p in projects if p.group == Project.Group.CASE],
        "explorations": [p for p in projects if p.group == Project.Group.EXPLORATION],
        "categories": categories, "current": current})


def project_detail(request, slug):
    visible = Project.objects.all() if request.user.is_staff else Project.objects.published()
    project = get_object_or_404(visible.prefetch_related(
        "categories", "media",
        Prefetch("sections", CaseSection.objects.filter(published=True).prefetch_related("media"))), slug=slug)
    published = list(Project.objects.published().filter(group=project.group))
    following = None
    if project in published and len(published) > 1:
        following = published[(published.index(project) + 1) % len(published)]
    return render(request, "core/project.html", {
        "project": project, "sections": project.sections.all(), "next_project": following or next(
            (p for p in published if p != project), None),
        "loose_media": [i for i in project.media.all() if i.section_id is None],
    })


def about(request):
    return render(request, "core/about.html", {
        "roles": roles(), "education": Education.objects.all(), "certifications": Certification.objects.all(),
        "skill_groups": SkillGroup.objects.prefetch_related("skills"),
    })


def resume(request):
    return render(request, "core/resume.html", {
        "resume": Resume.objects.filter(active=True).first(), "roles": roles(),
        "projects": Project.objects.published().filter(show_on_resume=True).order_by("resume_order"),
        "skill_groups": SkillGroup.objects.prefetch_related("skills"),
        "education": Education.objects.all(), "certifications": Certification.objects.all(),
    })


@require_GET
def resume_file(request, download=False):
    current = Resume.objects.filter(active=True).first()
    if not current or not current.file.storage.exists(current.file.name):
        raise Http404("No resume has been uploaded yet.")
    return FileResponse(current.file.open("rb"), as_attachment=download,
                        filename="Purva_Agrawal_UIUX_Resume.pdf", content_type="application/pdf")


def sender_hash(request):
    """A salted fingerprint for rate limiting, so no IP address is stored."""
    # The last entry is the one added by the hosting provider's proxy; earlier ones can be faked.
    forwarded = request.META.get("HTTP_X_FORWARDED_FOR", "").split(",")[-1].strip()
    address = forwarded or request.META.get("REMOTE_ADDR", "")
    return hashlib.sha256(f"{settings.SECRET_KEY}{address}".encode()).hexdigest()


def forward_by_email(entry):
    """Returns True only when the mail server accepted the message."""
    if not (settings.EMAIL_HOST and settings.CONTACT_RECIPIENT):
        return False
    try:
        return EmailMessage(
            subject=f"Portfolio enquiry from {' '.join(entry.name.split())}",
            body=f"{entry.message}\n\n{entry.name}\n{entry.email}",
            to=[settings.CONTACT_RECIPIENT], reply_to=[entry.email]).send() == 1
    except Exception:
        log.exception("Could not forward contact message %s", entry.pk)
        return False


@require_http_methods(["GET", "HEAD", "POST"])
def contact(request):
    if settings.READ_ONLY:
        return render(request, "core/contact.html")
    form = ContactForm(request.POST or None)
    status = 200
    if request.method == "POST":
        if form.is_valid():
            who = sender_hash(request)
            recent = ContactMessage.objects.filter(
                sender_hash=who, received__gte=timezone.now() - timedelta(hours=1)).count()
            if form.looks_automated:
                form.add_error(None, "The form couldn't confirm this was sent by a person. "
                                     "Reload the page and try again, or email Purva directly.")
            elif recent >= settings.CONTACT_MAX_PER_HOUR:
                form.add_error(None, "You've sent several messages in the last hour. Try again later or email Purva directly.")
            else:
                entry = form.save(commit=False)
                entry.sender_hash = who
                entry.save()
                if forward_by_email(entry):
                    entry.email_sent = True
                    entry.save(update_fields=["email_sent"])
                request.session["contact_done"] = {"name": entry.name.split()[0], "emailed": entry.email_sent}
                return redirect(reverse("contact") + "#form")
        status = 422
    done = request.session.pop("contact_done", None) if request.method == "GET" else None
    return render(request, "core/contact.html", {"form": form, "done": done}, status=status)


@require_GET
def robots(request):
    lines = ["User-agent: *", "Disallow: /admin/", f"Sitemap: {settings.SITE_URL + reverse('sitemap') if settings.SITE_URL else request.build_absolute_uri(reverse('sitemap'))}", ""]
    return HttpResponse("\n".join(lines), content_type="text/plain")


def media(request, path):
    return serve(request, path, document_root=settings.MEDIA_ROOT)


def healthz(request):
    return HttpResponse("ok", content_type="text/plain")
