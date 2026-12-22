# Purva Agrawal, UI/UX design portfolio

Django 5.2 LTS, Django templates, Bootstrap 5 grid, custom CSS design system, plain JavaScript, Three.js and GSAP.

## Run it on your computer

You need Python 3.10 or newer.

**Windows:** double-click `start_windows.bat`. Run `create_admin_windows.bat` once to create your admin login.

**macOS or Linux:**

```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
python manage.py migrate
python manage.py seed_portfolio      # loads your content into an empty database
python manage.py createsuperuser     # your admin login
python manage.py runserver
```

Site: http://127.0.0.1:8000 and admin: http://127.0.0.1:8000/admin/

## Edit content (no code)

| To do this | Go to |
|---|---|
| Change the headline, intro, about text or photo | Personal profile |
| Replace the resume PDF | Resume PDFs, Add. The newest active file is used. Also update Experience so the page matches |
| Add real screens to a case study | Projects, open one, scroll to Project images. Every image needs a description |
| Add a section (research, wireframes, testing) | Projects, open one. Drafted sections with prompts are waiting; fill one in and tick Published |
| Show a before and after | Set the section kind to Before and after, and attach two images to it (before first) |
| Replace an abstract cover | Projects, Cover. Use an image 2000 px wide or more |
| Give a project its own colours | Projects, page colour and accent colour |
| Explain a design decision next to a screen | Set the section kind to Design decisions; give each image a title, text and principle |
| Add a small assignment | Projects, set Group to Design exploration. The Design explorations section appears once one is published |
| Publish a hidden project | Projects, change its status to Published |
| Read enquiries | Contact messages |

Drafts can be previewed at their normal address while you are signed in to the admin.

## Updating from the first version

Copy your old `db.sqlite3` and `media` folder into this project, then run `python manage.py migrate` and
`python manage.py seed_portfolio --refresh-projects`. This replaces the projects and resume PDF, and keeps your profile, login and messages.
If you hadn't edited anything yet, just use this folder on its own.

## Replacing the screen images

The TruePick and Aqualogica images were captured from your public Behance pages, about 1,280 px wide. Exporting the same frames
from Figma at 2x and uploading them in the admin will make them sharper. The four hero layers are files in `static/img/hero/`.

## Live site

The site runs on Vercel (free Hobby plan) with a Neon PostgreSQL database and Vercel Blob for uploads.

- **Changing content:** use the admin. Public pages are cached for up to 5 minutes, so changes appear after a short wait.
- **Changing code:** push to `main` and Vercel rebuilds the site by itself. Other branches get a private preview.
- **Undoing a release:** in Vercel, open Deployments, pick an earlier one and choose Instant Rollback.
- `build.py` runs on every deployment: it applies migrations and loads the starting content only if the database is empty.
- After changing `core/seed/`, run `tools/bundle_media.sh` and commit `bundled_media/`.
- Uploads through the admin must be under 4.5 MB each, which is Vercel's request limit.
- **Admin login:** set `DJANGO_SUPERUSER_USERNAME` and `DJANGO_SUPERUSER_PASSWORD` in Vercel, redeploy, sign in, then delete both variables.

| Variable | Needed for |
|---|---|
| `DATABASE_URL`, `DATABASE_URL_UNPOOLED` | Added by the Neon integration |
| `BLOB_STORE_ID` or `BLOB_READ_WRITE_TOKEN` | Added when a public Blob store is connected |
| `SITE_URL` | The address used for search engines and link previews |
| `SECRET_KEY` | Optional. Without it, a key is derived from the secret database address |

The previous Lovable version is kept in the `lovable-version` branch.

## Other hosts

The site needs somewhere that keeps two things between deploys: the database and the `media` folder (uploads).

### PythonAnywhere (simplest, disk is persistent, SQLite is fine)

1. Upload and unzip the project in your home folder. In a Bash console, inside the project: `mkvirtualenv portfolio --python=python3.13 && pip install -r requirements.txt`
2. Copy `.env.example` to `.env` and set `DEBUG=False`, a new `SECRET_KEY`, `ALLOWED_HOSTS=yourname.pythonanywhere.com`,
   `CSRF_TRUSTED_ORIGINS=https://yourname.pythonanywhere.com` and `SSL_REDIRECT=False`.
3. Run `python manage.py migrate`, `python manage.py seed_portfolio`, `python manage.py collectstatic` and `python manage.py createsuperuser`.
4. Web tab: add a web app with manual configuration, set the virtualenv, and in the WSGI file put:
   ```python
   import os, sys
   sys.path.insert(0, "/home/yourname/portfolio")
   os.environ["DJANGO_SETTINGS_MODULE"] = "config.settings"
   from django.core.wsgi import get_wsgi_application
   application = get_wsgi_application()
   ```
5. Turn on Force HTTPS and reload.

### Render, or any host that runs `start.sh` (PostgreSQL)

Push to GitHub and create a Blueprint from `render.yaml`. After the first deploy run `python manage.py createsuperuser` in the shell.
For a custom domain, add it to `ALLOWED_HOSTS` and `CSRF_TRUSTED_ORIGINS`.

### After going live

- Set `HSTS_SECONDS=31536000` once https works.
- For email forwarding, fill in the `EMAIL_` settings and `CONTACT_RECIPIENT`. Until then, enquiries are stored in the admin only, and the site says so honestly.
- Submit `/sitemap.xml` in Google Search Console.

## For developers

```
config/      settings and URLs            templates/   base, components, pages, covers
core/        models, admin, views, tests  static/      built files that get served
frontend/    source CSS and JavaScript    tools/       draws artwork and still images
```

- Tests: `python manage.py test`
- After editing `frontend/`: `npm install && npm run build`. Node isn't needed otherwise.
- Design tokens live in `frontend/css/tokens.css`.
- `start.sh` seeds only an empty database, so it never overwrites admin edits.
- Fonts (Petrona, Hanken Grotesk) are under the SIL Open Font License. Three.js, GSAP, Bootstrap and Lucide keep their own licences.
