# API service aka (Backend) of Todolist Website called Fusion

- Backend for Fusion website: todolist tracker

## Features

Project has two models: Category и Task. User I got from `Django`.

**Relationships:**
- One use has many categories;
- One use has many tasks;
- One category might have many tasks, but task might not have a category

**Category model:**
- user: ForeignKey to User. Owner, on_delete=CASCADE
- name: CharField, up to 50 symbols. Required, unique
- created_at: DateTimeField, added automatically

**Task model:**
- user: ForeignKey to User. Owner, on_delete=CASCADE
- category: ForeignKey to Category. Not required, on_delete=SET_NULL
- title: CharField, up to 200 symbols. required
- description: TextField. Not required
- status: CharField with choices. choices: todo, in_progress, done. By default: todo
- priority: PositiveSmallIntegerField with choices. 1 low, 2 middle, 3 high. By default: 2
- deadline: DateField. Not required
- created_at, updated_at: DateTimeField. Added automatically
- completed_at: DateTimeField. Blank, until task is completed, added by server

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

