# Project1

A simple Django project with one application, `app1`, serving a home page.

## Project structure

- `project1/` - Django project configuration
- `app1/` - Django application
- `db.sqlite3` - local SQLite database
- `manage.py` - Django management script

## Requirements

- Python 3.10+ (recommended)
- Django 6.0.x

## Setup

1. Create and activate a virtual environment:

```bash
python -m venv venv
venv\Scripts\activate
```

2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Apply migrations:

```bash
python manage.py migrate
```

4. Run the development server:

```bash
python manage.py runserver
```

5. Open the app in a browser:

- `http://127.0.0.1:8000/home/`

## Notes

- The project uses SQLite by default.
- `DEBUG` is enabled in `project1/settings.py`; disable it for production.
