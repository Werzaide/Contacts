# Development

## Local settings

Set `DJANGO_SECRET_KEY`, `DJANGO_DEBUG` and optionally `DJANGO_ALLOWED_HOSTS` in the environment. Alternatively, create `project/local_settings.py` (ignored by Git), which takes precedence:

```python
SECRET_KEY = "replace-with-a-generated-key"
DEBUG = True
ALLOWED_HOSTS = ["localhost", "127.0.0.1", "[::1]"]
```

Generate a key using `python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"` in the virtual environment. Keep it private and disable debug mode outside local development.

## Administration

```bash
python manage.py createsuperuser
```

Visit `/admin/` to manage contacts and categories.

## Sample data

```bash
python -m pip install -r requirements-dev.txt
python utils/create_contacts.py
```

The generator deletes existing contacts and categories before creating fictional ones. Run it only against a disposable development database.

The original setup commands are in [archive/initial-commands.md](archive/initial-commands.md).
