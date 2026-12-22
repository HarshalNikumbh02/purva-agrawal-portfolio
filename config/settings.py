"""Settings for Purva Agrawal's portfolio. Everything secret or host-specific comes from the environment."""
import hashlib
import hmac
import os
import secrets
from pathlib import Path

import dj_database_url
from django.core.exceptions import ImproperlyConfigured

BASE_DIR = Path(__file__).resolve().parent.parent


def load_env_file(path):
    """Read KEY=value lines from .env without overriding real environment variables."""
    if not path.exists():
        return
    for line in path.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if line and not line.startswith("#") and "=" in line:
            key, value = line.split("=", 1)
            os.environ.setdefault(key.strip(), value.strip().strip("'\""))


load_env_file(BASE_DIR / ".env")


def env_bool(name, default=False):
    return os.environ.get(name, str(default)).strip().lower() in {"1", "true", "yes", "on"}


def env_list(name, default=""):
    return [v.strip() for v in os.environ.get(name, default).split(",") if v.strip()]


DEBUG = env_bool("DEBUG", False)
ON_VERCEL = bool(os.environ.get("VERCEL"))
DATABASE_URL = os.environ.get("DATABASE_URL", "")
SECRET_KEY = os.environ.get("SECRET_KEY", "")
if not SECRET_KEY and ON_VERCEL and DATABASE_URL:
    # Vercel keeps DATABASE_URL secret and stable, so a key derived from it needs no copying and is never displayed.
    SECRET_KEY = hmac.new(DATABASE_URL.encode(), b"django secret key", hashlib.sha512).hexdigest()
elif not SECRET_KEY and ON_VERCEL and (BASE_DIR / ".build-secret").exists():
    SECRET_KEY = (BASE_DIR / ".build-secret").read_text().strip()
elif not SECRET_KEY and ON_VERCEL:
    SECRET_KEY = secrets.token_urlsafe(64)  # only while Vercel inspects the project during a build
if not SECRET_KEY:
    if not DEBUG:
        raise ImproperlyConfigured("Set SECRET_KEY in the environment (see .env.example).")
    SECRET_KEY = "local-development-only-key-not-for-production-use-0123456789"

ALLOWED_HOSTS = env_list("ALLOWED_HOSTS", "localhost,127.0.0.1,[::1]")
CSRF_TRUSTED_ORIGINS = env_list("CSRF_TRUSTED_ORIGINS")
if os.environ.get("RENDER_EXTERNAL_HOSTNAME"):
    ALLOWED_HOSTS.append(os.environ["RENDER_EXTERNAL_HOSTNAME"])
    CSRF_TRUSTED_ORIGINS.append("https://" + os.environ["RENDER_EXTERNAL_HOSTNAME"])

for variable in ("VERCEL_URL", "VERCEL_BRANCH_URL", "VERCEL_PROJECT_PRODUCTION_URL"):
    if os.environ.get(variable):
        ALLOWED_HOSTS.append(os.environ[variable])
        CSRF_TRUSTED_ORIGINS.append("https://" + os.environ[variable])
# The one address search engines should index, for example https://purva-agrawal-portfolio.vercel.app
SITE_URL = os.environ.get("SITE_URL", "").rstrip("/")

INSTALLED_APPS = [
    "django.contrib.admin",
    "django.contrib.auth",
    "django.contrib.contenttypes",
    "django.contrib.sessions",
    "django.contrib.messages",
    "whitenoise.runserver_nostatic",
    "django.contrib.staticfiles",
    "django.contrib.sitemaps",
    "core",
]

MIDDLEWARE = [
    "django.middleware.security.SecurityMiddleware",
    "core.middleware.PublicPageCache",
    "django.middleware.gzip.GZipMiddleware",
    "whitenoise.middleware.WhiteNoiseMiddleware",
    "django.contrib.sessions.middleware.SessionMiddleware",
    "django.middleware.common.CommonMiddleware",
    "django.middleware.csrf.CsrfViewMiddleware",
    "django.contrib.auth.middleware.AuthenticationMiddleware",
    "django.contrib.messages.middleware.MessageMiddleware",
    "django.middleware.clickjacking.XFrameOptionsMiddleware",
]

ROOT_URLCONF = "config.urls"
WSGI_APPLICATION = "config.wsgi.application"

TEMPLATES = [{
    "BACKEND": "django.template.backends.django.DjangoTemplates",
    "DIRS": [BASE_DIR / "templates"],
    "APP_DIRS": True,
    "OPTIONS": {"context_processors": [
        "django.template.context_processors.request",
        "django.contrib.auth.context_processors.auth",
        "django.contrib.messages.context_processors.messages",
        "core.context_processors.site",
    ]},
}]

SQLITE_FILE = Path(os.environ.get("SQLITE_FILE") or BASE_DIR / "db.sqlite3")
# Without a permanent database the site still shows its built-in content, but can't store messages or edits.
READ_ONLY = ON_VERCEL and not DATABASE_URL
DATABASES = {"default": dj_database_url.parse(
    DATABASE_URL or f"sqlite:///{SQLITE_FILE}", conn_max_age=60 if ON_VERCEL else 600, conn_health_checks=True)}
if DATABASE_URL.startswith("postgres"):
    DATABASES["default"]["DISABLE_SERVER_SIDE_CURSORS"] = True  # needed behind a connection pooler such as Neon's
elif READ_ONLY:
    DATABASES["default"]["NAME"] = f"file:{SQLITE_FILE}?mode=ro&immutable=1"
    DATABASES["default"]["OPTIONS"] = {"uri": True}

AUTH_PASSWORD_VALIDATORS = [{"NAME": f"django.contrib.auth.password_validation.{n}"} for n in (
    "UserAttributeSimilarityValidator", "MinimumLengthValidator",
    "CommonPasswordValidator", "NumericPasswordValidator")]

LANGUAGE_CODE = "en"
TIME_ZONE = "Asia/Kolkata"
USE_I18N = True
USE_TZ = True
DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"

STATIC_URL = "/static/"
STATIC_ROOT = BASE_DIR / "staticfiles"
BUNDLED_MEDIA = BASE_DIR / "bundled_media"
STATICFILES_DIRS = [BASE_DIR / "static"]
if ON_VERCEL:
    STATICFILES_DIRS.append(("media", BUNDLED_MEDIA))
MEDIA_URL = "/media/"
MEDIA_ROOT = Path(os.environ.get("MEDIA_ROOT", BASE_DIR / "media"))
# Uploads are few and small, so Django can serve them itself. Turn off if a CDN or nginx does it.
SERVE_MEDIA = env_bool("SERVE_MEDIA", True)
STORAGES = {
    "default": {"BACKEND": "core.storage.BundledAndBlobStorage" if ON_VERCEL and not env_bool("LOCAL_MEDIA")
                else "django.core.files.storage.FileSystemStorage"},
    "staticfiles": {"BACKEND": "django.contrib.staticfiles.storage.StaticFilesStorage" if DEBUG
                    else "whitenoise.storage.CompressedManifestStaticFilesStorage"},
}

if READ_ONLY:
    SESSION_ENGINE = "django.contrib.sessions.backends.signed_cookies"

# Email is optional. Without EMAIL_HOST, enquiries are only stored in the admin.
EMAIL_HOST = os.environ.get("EMAIL_HOST", "")
EMAIL_PORT = int(os.environ.get("EMAIL_PORT") or 587)
EMAIL_HOST_USER = os.environ.get("EMAIL_HOST_USER", "")
EMAIL_HOST_PASSWORD = os.environ.get("EMAIL_HOST_PASSWORD", "")
EMAIL_USE_TLS = env_bool("EMAIL_USE_TLS", True)
EMAIL_TIMEOUT = 10
DEFAULT_FROM_EMAIL = os.environ.get("DEFAULT_FROM_EMAIL") or EMAIL_HOST_USER or "portfolio@localhost"
CONTACT_RECIPIENT = os.environ.get("CONTACT_RECIPIENT", "")
CONTACT_MAX_PER_HOUR = 5

X_FRAME_OPTIONS = "DENY"
SECURE_REFERRER_POLICY = "strict-origin-when-cross-origin"
if not DEBUG:
    HTTPS = env_bool("HTTPS", True)
    SECURE_PROXY_SSL_HEADER = ("HTTP_X_FORWARDED_PROTO", "https")
    SECURE_SSL_REDIRECT = env_bool("SSL_REDIRECT", HTTPS)
    SESSION_COOKIE_SECURE = HTTPS
    CSRF_COOKIE_SECURE = HTTPS
    SECURE_HSTS_SECONDS = int(os.environ.get("HSTS_SECONDS") or 0)

LOGGING = {
    "version": 1, "disable_existing_loggers": False,
    "handlers": {"console": {"class": "logging.StreamHandler"}},
    "loggers": {"core": {"handlers": ["console"], "level": "INFO"}},
}
