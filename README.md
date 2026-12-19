# API service aka (Backend) of Todolist Website called Fusion

- Backend for Fusion website: todolist tracker

## Features

Project has two models: Category и Task. User I got from `Django`.

**Relationships:**
- One user has many categories;
- One user has many tasks;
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

## Endpoints

### Authentication

| Method | Address | Description | Access |
|---|---|---|---|
| POST | `/api/auth/register/` | Registrations: `username`, `email`, `password` | without token |
| POST | `/api/auth/login/` | Log-in: `username`, `password` | without token |
| POST | `/api/auth/logout/` | Log-out, `token` is deleted| with token|
| GET | `/api/auth/me/` | Data of current user | with token |

### Category

| Method | Address | Description | Access |
|---|---|---|---|
| GET | `api/categories` | Get categories by filtering | with token |
| POST | `api/categories` | Create new category | with token |
| GET | `api/categories{id}` | Get categories by id | with token |
| PATCH | `api/categories{id}` | Partially update category by id | with token |
| DELETE | `api/categories{id}` | Delete category by id | with token |

### Stats

| Method | Address | Description | Access |
|---|---|---|---|
| GET | `/api/stats/daily/` |  get daily summary | with token |
| GET | `/api/stats/summary/` |  get tasks summary| with token |

### Tasks

| Method | Address | Description | Access |
|---|---|---|---|
| GET | `api/tasks` | Get tasks by filtering | with token |
| POST | `api/tasks` | Create new task | with token |
| GET | `api/tasks{id}` | Get tasks by id | with token |
| PATCH | `api/tasks{id}` | Partially update task by id | with token |
| DELETE | `api/tasks{id}` | Delete task by id | with token |

### Working with token

* after you login through `/api/auth/login/` in swagger you get the token from response and authorize like that:
* Token "your token here"


## Setup & Deployment

**1: Clone the repository** 
```shell
git clone https://github.com/AZAA-brat/Todolist-API
cd Todolist-API
```

**2: Create virtual environment:**

for Mac
```shell
python3 -m venv .venv
source .venv/bin/activate
```
for Windows
```shell
python -m venv .venv
.venv/Scripts/activate
```

**3: Install dependencies:**

```shell
pip install -r requirements.txt
```

**4: Setup .env keys**

- Create .env file first,
```shell
touch .env
```
- Then:
  - `SECRET_KEY`: run the script below:
```shell
python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
```
  - `DEBUG`: True, locally
  - `ALLOWED_HOSTS`: localhost,127.0.0.1, has a default, so optional
  - `CORS_ALLOWED_ORIGINS`: Allowed Frontend address, empty is fine unless you have one
  - `DATABASE_URL:` not needed locally, without it sqlite used
**5: Run the whole thing**

For mac:
```shell
python3 manage.py migrate
python3 manage.py createsuperuser 
python3 manage.py runserver
```
For win:
```shell
py manage.py migrate
py manage.py createsuperuser
py manage.py runserver
```

**`createsuperuser` is optional, it's just an access to admin**
