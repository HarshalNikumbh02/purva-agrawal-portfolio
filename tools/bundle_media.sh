#!/usr/bin/env sh
# Rebuilds bundled_media/, the images and resume that ship with the site. Run it after changing core/seed/.
set -e
work=$(mktemp -d)
rm -rf bundled_media
DEBUG=1 DATABASE_URL= SQLITE_FILE="$work/seed.sqlite3" MEDIA_ROOT="$PWD/bundled_media" sh -c \
  "python3 manage.py migrate -v0 && python3 manage.py seed_portfolio"
rm -rf "$work"
