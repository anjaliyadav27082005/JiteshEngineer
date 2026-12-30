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

The homepage includes a responsive mobile navigation, a project-image slider
driven by active gallery items, and scroll reveal animations. The quote form
validates submissions in the browser and on the server, saves to
`POST /api/quotes/`, and then opens WhatsApp. For deployment, set
`DJANGO_SECRET_KEY` to a private random value, set `DJANGO_DEBUG=0`, and set
`DJANGO_ALLOWED_HOSTS` to the site's hostnames. Do not use the development
secret key in production.
