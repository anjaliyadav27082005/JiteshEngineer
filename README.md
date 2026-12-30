# Jitesh Interiors

Django website with a SQLite database (`db.sqlite3`). Quote requests are saved
to the database, and homepage details, services, and gallery items can be
managed in Django admin.

## Run locally

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Open `http://127.0.0.1:8000/` for the site and
`http://127.0.0.1:8000/admin/` to manage the site and its quote requests.
After signing in, update the single Site settings record, add or edit services,
and manage gallery projects by entering their public image URLs, category, and
description. Services marked active appear in the quote form; featured active
services also appear as cards.

## Deploy to Vercel

1. Import the repository in Vercel.
2. Set `DJANGO_SECRET_KEY` to a secure random value.
3. Set `DJANGO_DEBUG=0`.
4. Set `DJANGO_ALLOWED_HOSTS` to your Vercel domain, for example
   `your-project.vercel.app` or `your-domain.com`. The `.vercel.app` suffix is
   allowed automatically on Vercel.
5. Set `DJANGO_CSRF_TRUSTED_ORIGINS` to the full HTTPS origin(s), for example
   `https://your-project.vercel.app`.
6. Configure `DATABASE_URL` with a persistent PostgreSQL database. SQLite is
   suitable for local development only and is not persistent on Vercel.

Vercel runs `python manage.py migrate` and `collectstatic` from `vercel.json`
during deployment.

The homepage includes a responsive mobile navigation, a project-image slider
driven by active gallery items, and scroll reveal animations. The quote form
validates submissions in the browser and on the server, saves to
`POST /api/quotes/`, and then opens WhatsApp. For deployment, set
`DJANGO_SECRET_KEY` to a private random value, set `DJANGO_DEBUG=0`, and set
`DJANGO_ALLOWED_HOSTS` to the site's hostnames. Do not use the development
secret key in production.
