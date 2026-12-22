from pathlib import Path

from django import template
from django.conf import settings
from django.utils.html import format_html
from django.utils.safestring import mark_safe

from core.images import variant_name, variant_widths

register = template.Library()
_icons = {}


@register.simple_tag
def icon(name):
    """Inline a Lucide icon from static/icons."""
    if name not in _icons:
        _icons[name] = (Path(settings.BASE_DIR) / "static/icons" / f"{name}.svg").read_text(encoding="utf-8")
    return mark_safe(_icons[name])


@register.simple_tag
def responsive_image(field, alt, sizes="100vw", lazy=True, css=""):
    """An <img> with WebP srcset, intrinsic size and lazy loading."""
    # Use the sizes saved with the record, so showing a page never has to open the image file
    width = getattr(field.instance, field.field.width_field)
    height = getattr(field.instance, field.field.height_field)
    widths = variant_widths(width)
    storage = field.storage
    srcset = ", ".join(f"{storage.url(variant_name(field.name, w))} {w}w" for w in widths)
    middle = widths[min(1, len(widths) - 1)]
    return format_html(
        '<img src="{}" srcset="{}" sizes="{}" width="{}" height="{}" alt="{}" class="{}" decoding="async" {}>',
        storage.url(variant_name(field.name, middle)), srcset, sizes, width, height, alt, css,
        mark_safe('loading="lazy"' if lazy else 'fetchpriority="high"'))
