## API service aka (Backend) of Todolist Website called Fusion

## Project Structure:
```
Todolist API/
├── config/                                      # Main folder, settings, deployment
│   ├── __init__.py                              # Marks directory as package
│   ├── asgi.py                                  # Async server entry point
│   ├── settings.py                              # Project wide configuration
│   ├── urls.py                                  # Routes URLs to views 
│   └── wsgi.py                                  # Sync server entry point
├── tasks/                                       # Category/task flow folder
│   ├── migrations/                              # Migration files' folder
│   ├── __init__.py                              # Marks directory as package
│   ├── admin.py                                 # Admin page 
│   ├── apps.py                                  # Apps name
│   ├── filters.py                               # Filters for tasks 
│   ├── models.py                                # Users/categories & task models
│   ├── serializers.py                           # Serializers for them
│   ├── tests.py                                 # Didnt use this file
│   ├── urls.py                                  # Routes urls from views
│   └── views.py                                 # API views
├── users/                                       # Log-in(out), registration flow
│   ├── migrations/                              # Migration files' folder
│   ├── __init__.py                              # Marks directory as package
│   ├── admin.py                                 # Admin page 
│   ├── apps.py                                  # Apps name
│   ├── models.py                                # Nothing in it
│   ├── serializers.py                           # Four serializers for users
│   ├── tests.py                                 # Didnt use this file
│   ├── urls.py                                  # Routes urls from views
│   └── views.py                                 # API views
├── .env.example                                 # DB, secret key, etc. variables 
├── .gitignore                                   # You know what this is for
├── build.sh                                     # For deployment
├── manage.py                                    # Main command-line script
├── README.md                                    # Project description
├── requirements.txt                             # Project requirements
└── Todo-List API.yaml                           # Swagger documentation file
```

## Tech Stack

- **[Python 3.14.7](https://www.python.org/downloads/release/python-3147/):** Backend is written in this version of Python
- **[Django](github.com/django/django):** Python web framework
- **[Django REST framework](https://github.com/encode/django-rest-framework):** toolkit for building WEB API on top of Django
- **[Django-filter](https://github.com/carltongibson/django-filter):** filter querysets from url parameters
- **[dj_database_url](https://github.com/django-commons/dj-database-url):** configures database from `DATABASE_URL
- **[drf-spectacular](https://github.com/tfranzel/drf-spectacular):** OpenAPI schemas for DRF.
- **[gunicorn](https://gunicorn.org/):** Production WSGI server for Python.
- **[whitenoise](https://whitenoise.readthedocs.io/en/stable/):** Serves static files directly.
- **[python-dotenv](https://pypi.org/project/python-dotenv/):** Loads .env variables into environment.
- **[psycopg](https://pypi.org/project/psycopg/):** PostgreSQL adapter for Python.
- **[psycopg[binary]](https://pypi.org/project/psycopg/):** Psycopg with precompiled binary extras.

