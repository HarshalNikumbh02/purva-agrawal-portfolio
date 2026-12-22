#!/usr/bin/env sh
# Production start: prepare the database, load starting content into an empty one, then serve.
set -e
python manage.py migrate --noinput
python manage.py seed_portfolio
exec gunicorn config.wsgi --bind "0.0.0.0:${PORT:-8000}" --workers "${WEB_CONCURRENCY:-2}"
