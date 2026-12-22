"""Vercel build step: prepares the database. Static files are collected by Vercel afterwards."""
import os
import secrets
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def manage(*args, **env):
    subprocess.run([sys.executable, str(ROOT / "manage.py"), *args], check=True, cwd=ROOT, env={**os.environ, **env})


def main():
    # Seeding writes the same files that already ship in bundled_media, so they go to a throwaway folder
    seed_env = {"LOCAL_MEDIA": "1", "MEDIA_ROOT": tempfile.mkdtemp()}
    if os.environ.get("DATABASE_URL"):
        direct = os.environ.get("DATABASE_URL_UNPOOLED")
        key = {"SECRET_KEY": os.environ.get("SECRET_KEY") or "build-step-only"}
        database = {"DATABASE_URL": direct} if direct else {}
        manage("migrate", "--noinput", **key, **database)
        manage("seed_portfolio", **key, **database, **seed_env)
        if os.environ.get("DJANGO_SUPERUSER_USERNAME") and os.environ.get("DJANGO_SUPERUSER_PASSWORD"):
            manage("ensure_admin", **key, **database)
    else:
        (ROOT / ".build-secret").write_text(secrets.token_urlsafe(64))
        content = ROOT / "db.sqlite3"
        content.unlink(missing_ok=True)
        local = {"VERCEL": "", "DEBUG": "1", "SQLITE_FILE": str(content)}
        manage("migrate", "--noinput", **local)
        manage("seed_portfolio", **local, **seed_env)
        print("No DATABASE_URL yet: this build shows the built-in content and has no admin or contact storage.")


if __name__ == "__main__":
    main()
