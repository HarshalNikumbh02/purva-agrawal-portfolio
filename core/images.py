"""Creates WebP versions of uploaded images so templates can offer responsive sizes."""
import io
from pathlib import PurePosixPath

from django.core.files.base import ContentFile
from PIL import Image, ImageOps

WIDTHS = (640, 1080, 1600, 2200)


def variant_name(name, width):
    path = PurePosixPath(name)
    return str(path.with_name(f"{path.stem}-{width}.webp"))


def variant_widths(original_width):
    """Every standard width below the original, plus the original itself (capped)."""
    if not original_width:
        return []
    top = min(original_width, WIDTHS[-1])
    return [w for w in WIDTHS if w < top] + [top]


def make_variants(field):
    storage = field.storage
    with storage.open(field.name) as handle:
        image = ImageOps.exif_transpose(Image.open(handle))
        image = image.convert("RGBA" if "A" in image.getbands() or "transparency" in image.info else "RGB")
    for width in variant_widths(image.width):
        name = variant_name(field.name, width)
        if storage.exists(name):
            continue
        height = max(1, round(image.height * width / image.width))
        buffer = io.BytesIO()
        image.resize((width, height), Image.LANCZOS).save(buffer, "WEBP", quality=84, method=5)
        storage.save(name, ContentFile(buffer.getvalue()))
