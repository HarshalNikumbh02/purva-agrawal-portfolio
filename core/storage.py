"""Media storage for hosts without a permanent disk, such as Vercel.

Files that ship with the site are served as static files from the CDN. Anything uploaded later in the
admin goes to Vercel Blob. Files keep the same names either way, so the database never needs to know which is which.
"""
import os
from pathlib import Path
from urllib.parse import quote

from django.conf import settings
from django.core.exceptions import ImproperlyConfigured
from django.core.files.base import ContentFile, File
from django.core.files.storage import Storage
from django.templatetags.static import static
from django.utils.deconstruct import deconstructible


@deconstructible
class BundledAndBlobStorage(Storage):
    @property
    def bundle(self):
        return Path(settings.BUNDLED_MEDIA)

    def _local(self, name):
        path = (self.bundle / name).resolve()
        return path if path.is_relative_to(self.bundle.resolve()) and path.is_file() else None

    @property
    def store_id(self):
        store = os.environ.get("BLOB_STORE_ID", "").removeprefix("store_")
        token = os.environ.get("BLOB_READ_WRITE_TOKEN", "")
        if not store and token.count("_") >= 4:
            store = token.split("_")[3]
        if not store:
            raise ImproperlyConfigured("File uploads need Vercel Blob. Connect a public Blob store to this project.")
        return store.lower()

    def _open(self, name, mode="rb"):
        if path := self._local(name):
            return File(path.open("rb"), name=name)
        from vercel.blob import sync as blob
        return ContentFile(blob.get_blob(self.url(name), access="public").body, name=name)

    def _save(self, name, content):
        self.store_id  # fail with a clear message before uploading
        from vercel.blob import sync as blob
        content.seek(0)
        blob.put_blob(name, content.read(), access="public", content_type=getattr(content, "content_type", None))
        return name

    def exists(self, name):
        if self._local(name):
            return True
        if not (os.environ.get("BLOB_STORE_ID") or os.environ.get("BLOB_READ_WRITE_TOKEN")):
            return False
        from vercel.blob import BlobNotFoundError, sync as blob
        try:
            blob.head_blob(self.url(name))
            return True
        except BlobNotFoundError:
            return False

    def delete(self, name):
        if not self._local(name):
            from vercel.blob import sync as blob
            blob.delete_blob(self.url(name))

    def url(self, name):
        name = str(name).replace("\\", "/")
        if self._local(name):
            return static(f"media/{name}")
        return f"https://{self.store_id}.public.blob.vercel-storage.com/{quote(name)}"

    def size(self, name):
        if path := self._local(name):
            return path.stat().st_size
        from vercel.blob import sync as blob
        return blob.head_blob(self.url(name)).size
