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

**[Python 3.14.7](https://www.python.org/downloads/release/python-3147/):** Backend is written in this version of Python
    
**[Django REST framework](https://github.com/encode/django-rest-framework):** toolkit for building WEB API on top of Django


