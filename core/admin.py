from django import forms
from django.contrib import admin
from django.utils.html import format_html

from . import models as m

admin.site.site_header = "Purva Agrawal portfolio"
admin.site.site_title = "Portfolio admin"
admin.site.index_title = "Edit your site"


@admin.register(m.Profile)
class ProfileAdmin(admin.ModelAdmin):
    fieldsets = [
        ("Who you are", {"fields": ["name", "role", "location", "email", "phone", "availability", "work_note"]}),
        ("Homepage", {"fields": ["headline", "intro", "seo_description"]}),
        ("About page", {"fields": ["about_lead", "about_body", "philosophy", "photo", "photo_alt"]}),
        ("Resume page", {"fields": ["summary"]}),
    ]

    def has_add_permission(self, request):
        return not m.Profile.objects.exists()

    def has_delete_permission(self, request, obj=None):
        return False


class SectionInline(admin.StackedInline):
    model = m.CaseSection
    extra = 0
    fields = [("title", "kind"), ("order", "published"), "body", "points"]


class MediaInline(admin.StackedInline):
    model = m.ProjectMedia
    extra = 0
    fields = ["image", "alt", ("section", "frame", "order"), "caption", ("title", "principle"), "text"]

    def get_formset(self, request, obj=None, **kwargs):
        self.parent_project = obj
        return super().get_formset(request, obj, **kwargs)

    def formfield_for_foreignkey(self, db_field, request, **kwargs):
        if db_field.name == "section":
            project = getattr(self, "parent_project", None)
            kwargs["queryset"] = m.CaseSection.objects.filter(project=project) if project else m.CaseSection.objects.none()
        return super().formfield_for_foreignkey(db_field, request, **kwargs)


@admin.register(m.Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ["title", "project_type", "status", "featured", "order", "preview"]
    list_editable = ["status", "featured", "order"]
    list_filter = ["group", "status", "featured", "categories"]
    search_fields = ["title", "subtitle", "summary"]
    prepopulated_fields = {"slug": ["title"]}
    filter_horizontal = ["categories"]
    save_on_top = True
    inlines = [SectionInline, MediaInline]
    actions = ["publish", "unpublish"]
    fieldsets = [
        (None, {"fields": ["title", "subtitle", "slug", ("status", "featured", "order"), ("group", "tint", "ink"), "categories"]}),
        ("Story", {"fields": ["headline", "summary", "disclaimer"]}),
        ("Facts", {"fields": ["project_type", "role", "contribution", ("date_label", "duration"), "tools",
                              "external_url", "external_label"]}),
        ("Cover", {"fields": ["cover", "cover_alt", "cover_art"]}),
        ("Resume page", {"fields": ["show_on_resume", "resume_order", "resume_text"], "classes": ["collapse"]}),
        ("Search engines", {"fields": ["seo_title", "seo_description"], "classes": ["collapse"]}),
        ("Private", {"fields": ["private_notes"]}),
    ]

    @admin.display(description="preview")
    def preview(self, obj):
        return format_html('<a href="{}">Open page</a>', obj.get_absolute_url())

    @admin.action(description="Publish selected projects")
    def publish(self, request, queryset):
        queryset.update(status=m.Project.Status.PUBLISHED)

    @admin.action(description="Hide selected projects (draft)")
    def unpublish(self, request, queryset):
        queryset.update(status=m.Project.Status.DRAFT)


@admin.register(m.Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ["name", "order"]
    list_editable = ["order"]
    prepopulated_fields = {"slug": ["name"]}


@admin.register(m.Experience)
class ExperienceAdmin(admin.ModelAdmin):
    list_display = ["title", "organisation", "parent", "dates", "order", "published"]
    list_editable = ["order", "published"]


class SkillInline(admin.TabularInline):
    model = m.Skill
    extra = 1


@admin.register(m.SkillGroup)
class SkillGroupAdmin(admin.ModelAdmin):
    list_display = ["name", "order"]
    list_editable = ["order"]
    inlines = [SkillInline]


@admin.register(m.Resume)
class ResumeAdmin(admin.ModelAdmin):
    list_display = ["__str__", "active", "uploaded"]


class ReadOnlyMessageForm(forms.ModelForm):
    class Meta:
        model = m.ContactMessage
        fields = ["read"]


@admin.register(m.ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    form = ReadOnlyMessageForm
    list_display = ["name", "email", "received", "read", "email_sent"]
    list_filter = ["read"]
    search_fields = ["name", "email", "message"]
    readonly_fields = ["name", "email", "message", "received", "email_sent"]
    fields = ["name", "email", "message", "received", "email_sent", "read"]

    def has_add_permission(self, request):
        return False


@admin.register(m.SocialLink, m.Education, m.Certification, m.ProcessStep)
class OrderedAdmin(admin.ModelAdmin):
    list_display = ["__str__", "order"]
    list_editable = ["order"]
