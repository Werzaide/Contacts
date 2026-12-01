# Contacts

A Django web application for browsing, searching and managing contacts. It uses SQLite and includes user registration, login and an admin interface. Contact owners can edit and delete their own visible contacts.

Visible contacts are public, even without an account. Use fictional or authorized data for demonstrations.

## Run locally

Requires Python 3.12 (recommended) and Git. In PowerShell:

```powershell
git clone https://github.com/Werzaide/Contacts.git
cd Contacts
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
$env:DJANGO_SECRET_KEY = .\.venv\Scripts\python.exe -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
$env:DJANGO_DEBUG = "1"
.\.venv\Scripts\python.exe manage.py migrate
.\.venv\Scripts\python.exe manage.py runserver
```

Open [localhost:8000](http://127.0.0.1:8000) and register an account. On Linux or macOS, activate the environment with `source .venv/bin/activate`, use `python` instead of the Windows executable path, and set the variables with `export`.

See [development notes](docs/DEVELOPMENT.md) for persistent local settings, admin access and sample data.

## Tests

With the same environment variables set:

```powershell
.\.venv\Scripts\python.exe manage.py check
.\.venv\Scripts\python.exe manage.py test
```

The tests cover search, visibility and access to contact forms. SQLite databases, uploaded photos and local configuration are excluded from Git.

## Layout

- `contact/`: models, forms, views, templates and tests.
- `project/`: Django settings and URL configuration.
- `base_templates/` and `base_static/`: shared templates and CSS.
- `utils/`: sample contact generator.

This project is intended for local development. Review Django's [deployment checklist](https://docs.djangoproject.com/en/5.2/howto/deployment/checklist/) before hosting it publicly.
