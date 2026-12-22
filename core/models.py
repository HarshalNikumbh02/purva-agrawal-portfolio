from django.core.exceptions import ValidationError
from django.core.validators import FileExtensionValidator, RegexValidator
from django.db import models
from django.urls import reverse
from django.utils.text import slugify

from .images import make_variants


hex_colour = RegexValidator(r"^#[0-9A-Fa-f]{6}$", "Use a six-digit colour such as #583C55.")


class Ordered(models.Model):
    order = models.PositiveIntegerField(default=0, help_text="Lower numbers come first.")

    class Meta:
        abstract = True
        ordering = ["order", "pk"]


class ImageVariantsMixin:
    """Generates responsive copies whenever the image in `image_field` changes."""
    image_field = "image"

    def save(self, *args, **kwargs):
        super().save(*args, **kwargs)
        field = getattr(self, self.image_field)
        if field:
            make_variants(field)


def pairs(text):
    """Turn 'Title: detail' lines into dictionaries for templates."""
    rows = []
    for line in text.splitlines():
        if line.strip():
            title, _, detail = line.partition(":")
            rows.append({"title": title.strip(), "detail": detail.strip()})
    return rows


class Profile(ImageVariantsMixin, models.Model):
    image_field = "photo"

    name = models.CharField(max_length=80)
    role = models.CharField(max_length=80)
    location = models.CharField(max_length=80, blank=True)
    email = models.EmailField()
    phone = models.CharField(max_length=30, blank=True, help_text="Shown on the resume page only.")
    headline = models.CharField(max_length=140, help_text="The large sentence at the top of the homepage.")
    intro = models.TextField(help_text="One or two sentences under the headline.")
    summary = models.TextField(help_text="Professional summary. Keep it identical to the resume PDF.")
    about_lead = models.TextField(help_text="Opening statement on the About page.")
    about_body = models.TextField(help_text="Leave an empty line between paragraphs.")
    philosophy = models.TextField(blank=True, help_text="One principle per line, written as 'Title: explanation'.")
    availability = models.CharField(max_length=160, blank=True)
    work_note = models.CharField(max_length=240, blank=True, help_text="A line at the end of the Work page.")
    photo = models.ImageField(upload_to="profile/", blank=True, width_field="photo_width", height_field="photo_height")
    photo_width = models.PositiveIntegerField(null=True, blank=True, editable=False)
    photo_height = models.PositiveIntegerField(null=True, blank=True, editable=False)
    photo_alt = models.CharField(max_length=160, blank=True, help_text="Describe the photo for people who can't see it.")
    seo_description = models.CharField(max_length=170, help_text="Search result text for the homepage.")

    class Meta:
        verbose_name = verbose_name_plural = "personal profile"

    def __str__(self):
        return self.name

    def clean(self):
        if self.photo and not self.photo_alt:
            raise ValidationError({"photo_alt": "Add a short description of the photo."})
        if not self.pk and Profile.objects.exists():
            raise ValidationError("There is already a profile. Edit that one instead.")

    @property
    def about_opening(self):
        return self.about_body.replace("\r\n", "\n").split("\n\n")[0]

    @property
    def principles(self):
        return pairs(self.philosophy)


class SocialLink(Ordered):
    label = models.CharField(max_length=40)
    url = models.URLField()
    description = models.CharField(max_length=100, blank=True)
    visible = models.BooleanField(default=True)
    show_on_resume = models.BooleanField(default=True)

    def __str__(self):
        return self.label


class Category(Ordered):
    name = models.CharField(max_length=60, unique=True)
    slug = models.SlugField(unique=True)

    class Meta(Ordered.Meta):
        verbose_name = "project category"
        verbose_name_plural = "project categories"

    def __str__(self):
        return self.name


class ProjectQuerySet(models.QuerySet):
    def published(self):
        return self.filter(status=Project.Status.PUBLISHED)


class Project(ImageVariantsMixin, Ordered):
    image_field = "cover"

    class Status(models.TextChoices):
        DRAFT = "draft", "Draft (hidden from visitors)"
        PUBLISHED = "published", "Published"

    class Art(models.TextChoices):
        METER = "meter", "Graded meter"
        RIPPLE = "ripple", "Water ripples"
        STEPS = "steps", "Rising steps"
        PLAN = "plan", "Floor plan"
        TIMETABLE = "timetable", "Timetable"
        SKETCH = "sketch", "Sketch and landmarks"
        LAYERS = "layers", "Stacked layers"

    class Group(models.TextChoices):
        CASE = "case", "Case study"
        EXPLORATION = "exploration", "Design exploration (small assignment or practice)"

    title = models.CharField(max_length=80)
    subtitle = models.CharField(max_length=120)
    slug = models.SlugField(unique=True, help_text="Used in the web address: /work/your-slug/")
    status = models.CharField(max_length=10, choices=Status, default=Status.DRAFT)
    group = models.CharField(max_length=12, choices=Group, default=Group.CASE)
    tint = models.CharField("page colour", max_length=7, default="#E5DDF5", validators=[hex_colour],
                            help_text="Background of the project's header. Use a pale colour.")
    ink = models.CharField("accent colour", max_length=7, default="#533775", validators=[hex_colour],
                           help_text="Headings and buttons. Use a dark colour so white text stays readable on it.")
    featured = models.BooleanField(default=False, help_text="Show on the homepage. Three or four works best.")
    categories = models.ManyToManyField(Category, related_name="projects", blank=True)
    headline = models.CharField(max_length=160, help_text="The one-sentence idea behind the project.")
    summary = models.TextField(help_text="Two or three sentences for the case study introduction.")
    project_type = models.CharField(max_length=80, help_text="For example: Independent concept project")
    role = models.CharField(max_length=120, blank=True)
    contribution = models.TextField(blank=True, help_text="For group work: exactly what you did yourself.")
    date_label = models.CharField("date", max_length=40, blank=True)
    duration = models.CharField(max_length=40, blank=True)
    tools = models.CharField(max_length=120, blank=True)
    disclaimer = models.CharField(max_length=220, blank=True, help_text="For example: not commissioned by the brand.")
    external_url = models.URLField("external link", blank=True)
    external_label = models.CharField(max_length=60, blank=True, help_text="For example: See the screens on Behance")
    cover = models.ImageField(upload_to="projects/covers/", blank=True, width_field="cover_width",
                              height_field="cover_height", help_text="A real design image, 2000 px wide or more. "
                              "Until you add one, the site draws an abstract cover.")
    cover_width = models.PositiveIntegerField(null=True, blank=True, editable=False)
    cover_height = models.PositiveIntegerField(null=True, blank=True, editable=False)
    cover_alt = models.CharField(max_length=200, blank=True)
    cover_art = models.CharField("abstract cover", max_length=10, choices=Art, default=Art.LAYERS)
    show_on_resume = models.BooleanField(default=False, help_text="List on the resume page. Match the resume PDF.")
    resume_order = models.PositiveIntegerField(default=0)
    resume_text = models.TextField(blank=True, help_text="Bullet text exactly as in the resume PDF.")
    seo_title = models.CharField(max_length=70, blank=True)
    seo_description = models.CharField(max_length=170, blank=True)
    private_notes = models.TextField(blank=True, help_text="Never shown on the site.")
    updated = models.DateTimeField(auto_now=True)

    objects = ProjectQuerySet.as_manager()

    def __str__(self):
        return f"{self.title}: {self.subtitle}"

    def get_absolute_url(self):
        return reverse("project", args=[self.slug])

    def save(self, *args, **kwargs):
        self.slug = self.slug or slugify(self.title)
        super().save(*args, **kwargs)

    def clean(self):
        if self.cover and not self.cover_alt:
            raise ValidationError({"cover_alt": "Describe the cover image for people who can't see it."})
        if self.external_url and not self.external_label:
            raise ValidationError({"external_label": "Say where the link goes."})


class CaseSection(Ordered):
    class Kind(models.TextChoices):
        TEXT = "text", "Text"
        POINTS = "points", "Titled points (one 'Title: detail' per line)"
        FLOW = "flow", "User flow (one step per line, in order)"
        COMPARE = "compare", "Before and after (first two images)"
        GALLERY = "gallery", "Image gallery"
        FEATURES = "features", "Design decisions (each image with its own title and text)"
        TABLE = "table", "Table (cells separated by |, first line is the heading)"
        PALETTE = "palette", "Colours (one '#583C55 Name: use' per line)"

    project = models.ForeignKey(Project, on_delete=models.CASCADE, related_name="sections")
    title = models.CharField(max_length=100)
    kind = models.CharField(max_length=10, choices=Kind, default=Kind.TEXT)
    body = models.TextField(blank=True, help_text="Leave an empty line between paragraphs.")
    points = models.TextField(blank=True, help_text="For points, flows, tables and colours.")
    published = models.BooleanField(default=False, help_text="Hidden until you tick this.")

    class Meta(Ordered.Meta):
        verbose_name = "case study section"

    def __str__(self):
        return f"{self.project.title}: {self.title}"

    @property
    def rows(self):
        return pairs(self.points)

    @property
    def table(self):
        rows = [[c.strip() for c in line.split("|")] for line in self.points.splitlines() if line.strip()]
        return {"head": rows[0], "body": rows[1:]} if rows else None

    @property
    def palette(self):
        return [{"hex": r["title"][:7], "name": r["title"][7:].strip(), "use": r["detail"]}
                for r in self.rows if hex_colour.regex.match(r["title"][:7])]

    @property
    def anchor(self):
        return slugify(self.title)


class ProjectMedia(ImageVariantsMixin, Ordered):
    class Frame(models.TextChoices):
        PLAIN = "plain", "No frame"
        PHONE = "phone", "Phone"
        DESKTOP = "desktop", "Desktop browser"

    project = models.ForeignKey(Project, on_delete=models.CASCADE, related_name="media")
    section = models.ForeignKey(CaseSection, on_delete=models.SET_NULL, null=True, blank=True, related_name="media",
                                help_text="Where the image appears. Images without a section go in a gallery at the end.")
    image = models.ImageField(upload_to="projects/", width_field="width", height_field="height")
    width = models.PositiveIntegerField(null=True, blank=True, editable=False)
    height = models.PositiveIntegerField(null=True, blank=True, editable=False)
    alt = models.CharField("description for screen readers", max_length=200)
    title = models.CharField(max_length=80, blank=True, help_text="Only for design decisions.")
    text = models.TextField(blank=True, help_text="Only for design decisions: what you changed and why.")
    principle = models.CharField(max_length=60, blank=True, help_text="For example: Hick’s law")
    caption = models.CharField(max_length=200, blank=True)
    frame = models.CharField(max_length=10, choices=Frame, default=Frame.PLAIN)

    class Meta(Ordered.Meta):
        verbose_name = "project image"

    def __str__(self):
        return self.alt

    def clean(self):
        if self.section_id and self.project_id and self.section.project_id != self.project_id:
            raise ValidationError({"section": "Choose a section from the same project."})


class Experience(Ordered):
    parent = models.ForeignKey("self", on_delete=models.CASCADE, null=True, blank=True, related_name="projects",
                               limit_choices_to={"parent": None},
                               help_text="For client projects: the freelance role they belong to.")
    title = models.CharField(max_length=120)
    organisation = models.CharField(max_length=120, blank=True)
    dates = models.CharField(max_length=60)
    bullets = models.TextField(help_text="One bullet per line.")
    published = models.BooleanField(default=True)

    class Meta(Ordered.Meta):
        verbose_name_plural = "experience"

    def __str__(self):
        return " | ".join(filter(None, [self.title, self.organisation]))

    @property
    def bullet_list(self):
        return [b.strip() for b in self.bullets.splitlines() if b.strip()]

    @property
    def visible_projects(self):
        return [p for p in self.projects.all() if p.published]


class Education(Ordered):
    qualification = models.CharField(max_length=120)
    institution = models.CharField(max_length=160)
    dates = models.CharField(max_length=40)

    class Meta(Ordered.Meta):
        verbose_name_plural = "education"

    def __str__(self):
        return self.qualification


class Certification(Ordered):
    name = models.CharField(max_length=120)
    issuer = models.CharField(max_length=120)
    dates = models.CharField(max_length=40)
    url = models.URLField("certificate link", blank=True)

    def __str__(self):
        return self.name


class SkillGroup(Ordered):
    name = models.CharField(max_length=60)
    description = models.CharField(max_length=200, blank=True)

    def __str__(self):
        return self.name


class Skill(Ordered):
    group = models.ForeignKey(SkillGroup, on_delete=models.CASCADE, related_name="skills")
    name = models.CharField(max_length=60)

    def __str__(self):
        return self.name


class ProcessStep(Ordered):
    title = models.CharField(max_length=60)
    text = models.CharField(max_length=260)

    def __str__(self):
        return self.title


class Resume(models.Model):
    file = models.FileField(upload_to="resume/", validators=[FileExtensionValidator(["pdf"])])
    active = models.BooleanField(default=True, help_text="The site offers the active resume. Activating one retires the rest.")
    uploaded = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-uploaded", "-pk"]
        verbose_name = "resume PDF"

    def __str__(self):
        return self.file.name.rsplit("/", 1)[-1]

    def clean(self):
        if self.file and not self.file._committed:
            head = self.file.read(5)
            self.file.seek(0)
            if head != b"%PDF-":
                raise ValidationError({"file": "This file isn't a PDF. Export your resume as PDF and try again."})

    def save(self, *args, **kwargs):
        super().save(*args, **kwargs)
        if self.active:
            Resume.objects.exclude(pk=self.pk).update(active=False)


class ContactMessage(models.Model):
    name = models.CharField(max_length=80)
    email = models.EmailField()
    message = models.TextField(max_length=4000)
    received = models.DateTimeField(auto_now_add=True)
    read = models.BooleanField(default=False)
    email_sent = models.BooleanField("forwarded by email", default=False)
    sender_hash = models.CharField(max_length=64, blank=True, editable=False, db_index=True)

    class Meta:
        ordering = ["-received"]

    def __str__(self):
        return f"{self.name}, {self.received:%d %b %Y}"
