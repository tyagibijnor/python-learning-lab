# JSONPlaceholder API Practice

## Overview

A beginner-friendly Python project to practise REST API operations using [JSONPlaceholder](https://jsonplaceholder.typicode.com/).

This project uses Python's `requests` library to send HTTP requests and understand how REST APIs work.

## Learning Objectives

Practise the following HTTP methods:

| Method | Purpose |
|---|---|
| GET | Retrieve posts |
| POST | Create a post |
| PUT | Update a complete post |
| PATCH | Update selected fields |
| DELETE | Delete a post |

## Project Structure

```text
JSONPlaceholder-API-Practice/
├── api_test.py
├── requirements.txt
└── README.md
```

## Requirements

- Python 3
- Internet connection
- Python `requests` library

## Installation

Install the required package:

```bash
python -m pip install -r requirements.txt
```

## Run the Project

```bash
python api_test.py
```

## API Base URL

```text
https://jsonplaceholder.typicode.com/posts
```

## Expected Results

The script demonstrates:

1. Fetching all posts.
2. Fetching a single post.
3. Creating a new post.
4. Updating a complete post.
5. Partially updating a post.
6. Deleting a post.

## Important Note

JSONPlaceholder is a fake online REST API for testing and learning.

POST, PUT, PATCH and DELETE requests return simulated responses. Changes are not permanently stored on the server.

## Technologies Used

- Python
- REST API
- HTTP Methods
- Requests Library
- JSON

## Learning Purpose

This project is a practical introduction to REST API testing before implementing and testing APIs using Django REST Framework.

---

**Author:** Navneet Tyagi

**GitHub:** https://github.com/tyagibijnor
