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
│   ├── models.py                                # users/categories & task models
│   ├── serializers.py                           # serializers for them
│   ├── tests.py                                 # Didnt use this file
│   ├── urls.py                                  # Routes urls from views
│   └── views.py                                 # API views
```

## Tech Stack

**[Python 3.14.7](https://www.python.org/downloads/release/python-3147/):** Backend is written in this version of Python
    
**[Django REST framework](https://github.com/encode/django-rest-framework):** toolkit for building WEB API on top of Django


