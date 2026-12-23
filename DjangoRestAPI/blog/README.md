# Django REST API – Blog Post Management System

## Project Overview

This project is a RESTful API developed using Django and Django REST Framework (DRF) for managing blog posts.

It supports authenticated users in creating, viewing, updating and deleting their own blog posts.

The API also provides filtering, searching, ordering and pagination functionality.

## Technologies Used

- Python 3
- Django 6.0.1
- Django REST Framework 3.18.3
- django-filter 26.2
- SQLite3
- Token Authentication
- Session Authentication

## Project Structure

```text
DjangoRestAPI/
└── blog/
    ├── blog/
    │   ├── __init__.py
    │   ├── settings.py
    │   ├── urls.py
    │   ├── wsgi.py
    │   └── asgi.py
    │
    ├── helloworld/
    │   ├── migrations/
    │   ├── __init__.py
    │   ├── admin.py
    │   ├── apps.py
    │   ├── models.py
    │   ├── views.py
    │   ├── serializers.py
    │   ├── permissions.py
    │   ├── filters.py
    │   └── tests.py
    │
    ├── manage.py
    ├── db.sqlite3
    └── requirements.txt
```

## Features

### 1. CRUD Operations

Authenticated users can:

- Create new blog posts.
- View their own posts.
- Retrieve individual posts.
- Update their own posts.
- Partially update their own posts.
- Delete their own posts.

### 2. Authentication

The API supports:

- Token Authentication
- Session Authentication

Only authenticated users can access the post API.

### 3. User Permissions

- Users can access only their own posts through the API.
- Users cannot update or delete posts belonging to other users.
- The post owner is assigned automatically when creating a post.

### 4. Filtering

Posts can be filtered by creation date.

Example:

```text
/api/posts/?created_on_after=2026-12-01&created_on_before=2026-12-23
```

### 5. Searching

Search posts by title or content.

Example:

```text
/api/posts/?search=Django
```

### 6. Ordering

Posts can be ordered by ID.

Ascending:

```text
/api/posts/?ordering=id
```

Descending:

```text
/api/posts/?ordering=-id
```

### 7. Pagination

The API returns five posts per page.

Example:

```text
/api/posts/?page=1
```

## Installation and Setup

### Prerequisites

- Python 3
- pip
- Virtual environment

### 1. Navigate to the project directory

```bash
cd DjangoRestAPI/blog
```

### 2. Create and activate a virtual environment

```bash
python -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure the Django Secret Key

The actual Django secret key must not be committed to GitHub.

Generate a private `.env` file:

```bash
python -c "from django.core.management.utils import get_random_secret_key; from pathlib import Path; Path('.env').write_text(\"DJANGO_SECRET_KEY='\" + get_random_secret_key() + \"'\\n\"); print('Secret key generated.')"
```

Load the environment variable:

```bash
set -a
source .env
set +a
```

The `.env` file is excluded from Git using `.gitignore`.

### 5. Apply database migrations

```bash
python manage.py migrate
```

### 6. Create a superuser

```bash
python manage.py createsuperuser
```

### 7. Start the development server

```bash
python manage.py runserver
```

The application will be available at:

```text
http://127.0.0.1:8000/
```

## API Endpoints

Base URL:

```text
http://127.0.0.1:8000/api/
```

| HTTP Method | Endpoint | Description |
|---|---|---|
| GET | `/api/posts/` | List own posts |
| POST | `/api/posts/` | Create a post |
| GET | `/api/posts/1/` | Retrieve a post |
| PUT | `/api/posts/1/` | Update complete post |
| PATCH | `/api/posts/1/` | Partially update a post |
| DELETE | `/api/posts/1/` | Delete a post |

## Authentication

### Token Authentication

Obtain an authentication token:

```bash
curl -X POST http://127.0.0.1:8000/api/token/ \
-H "Content-Type: application/json" \
-d '{"username":"YOUR_USERNAME","password":"YOUR_PASSWORD"}'
```

Use the returned token in API requests:

```bash
curl http://127.0.0.1:8000/api/posts/ \
-H "Authorization: Token YOUR_TOKEN"
```

### Session Authentication

The browsable API supports login through:

```text
http://127.0.0.1:8000/api-auth/login/
```

## Testing

Automated API tests are implemented using Django REST Framework's API testing utilities.

Run the tests:

```bash
python manage.py test helloworld
```

The test suite covers:

- Authentication
- Post creation
- Post retrieval
- Post updates
- Partial updates
- Post deletion
- User ownership permissions
- Search functionality
- Date filtering
- Ordering
- Pagination

## Django Admin

Access the Django Admin interface:

```text
http://127.0.0.1:8000/admin/
```

Log in using your superuser credentials.

## Important Notes

- This project is developed for educational and assignment purposes.
- The SQLite database is used for local development.
- The actual Django secret key and other private credentials must never be committed to GitHub.
- Users can access and manage only their own posts through the API.

---

**Author:** Navneet Tyagi

**GitHub:** https://github.com/tyagibijnor

**Repository:** https://github.com/tyagibijnor/python-learning-lab