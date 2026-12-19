# 🍋 Little Lemon – Restaurant Management System

A restaurant management and table booking web application built using **Python, Django, Django REST Framework, and MySQL**.

Little Lemon allows customers to explore restaurant menu items and book tables online. It also provides RESTful APIs for managing menu items and reservations, along with authentication and an administrative dashboard.

## Website previews

The following screenshots show the refreshed layouts for the main pages. They are local UI previews; live menu content depends on the Django database configured in your environment.

### Home

![Little Lemon home page visual preview](docs/screenshots/home.svg)

### About

![Little Lemon about page preview](docs/screenshots/about.webp)

### Menu

![Little Lemon menu page preview](docs/screenshots/menu.webp)

### Book a table

![Little Lemon booking page preview](docs/screenshots/booking.webp)

---

## 📌 Project Overview

The project demonstrates Django web development, database integration, REST API development, authentication, and automated testing.

It combines a customer-facing restaurant website with backend functionality for managing restaurant operations.

## ✨ Features

### 1. Restaurant Website

- Restaurant homepage.
- About page.
- Dynamic menu page.
- Online table booking form.
- Booking success page.
- Navigation between website pages.

### 2. Menu Management

- Retrieve all menu items.
- Add new menu items.
- Retrieve individual menu items.
- Update existing menu items.
- Delete menu items.

### 3. Table Booking

- Customers can submit table booking requests.
- Booking information is stored in the MySQL database.
- Administrators can view and manage bookings through Django Admin.
- REST API support for booking management.

### 4. Authentication and Authorization

- Token-based authentication.
- User registration using Djoser.
- User login and logout.
- Protected API endpoints.

### 5. Django Admin

- Manage menu items.
- View and manage table bookings.
- Manage database records through the Django administration interface.

### 6. Testing and Code Quality

- Automated model tests.
- API endpoint tests.
- Django system checks.
- Ruff for Python code quality and linting.

---

## 🛠️ Technology Stack

| Category | Technologies |
| --- | --- |
| Programming Language | Python |
| Backend Framework | Django |
| API Framework | Django REST Framework |
| Database | MySQL |
| Frontend | HTML, CSS, JavaScript |
| Templates | Django Templates |
| Authentication | DRF Token Authentication, Djoser |
| Testing | Django TestCase, DRF APIClient |
| Code Quality | Ruff |

---

## 📂 Project Structure

```text
littlelemon/
│
├── littlelemon/
│   ├── settings.py
│   ├── urls.py
│   └── ...
│
├── restaurant/
│   ├── migrations/
│   ├── static/
│   │   ├── css/
│   │   └── img/
│   │
│   ├── templates/
│   │   ├── index.html
│   │   ├── about.html
│   │   ├── menu.html
│   │   ├── book.html
│   │   └── booking_success.html
│   │
│   ├── tests/
│   │   ├── __init__.py
│   │   ├── test_models.py
│   │   └── test_views.py
│   │
│   ├── admin.py
│   ├── forms.py
│   ├── models.py
│   ├── serializers.py
│   ├── views.py
│   └── urls.py
│
├── manage.py
└── README.md
```

---

## ⚙️ Installation and Setup

Follow these steps to run the project locally.

### Prerequisites

Make sure you have installed:

- Python
- MySQL Server
- Git
- pip

### 1. Clone the Repository

```bash
git clone https://github.com/itshreyashkale/Little-Lemon.git
```

Navigate into the project directory:

```bash
cd littlelemon
```

### 2. Create a Virtual Environment

```bash
python -m venv env
```

Activate the virtual environment.

**Windows PowerShell:**

```powershell
.\env\Scripts\Activate.ps1
```

### 3. Install Dependencies

Install the required Python packages:

```bash
pip install django djangorestframework mysqlclient djoser
```

If you use a different MySQL database driver, install the driver configured in your Django settings.

### 4. Configure MySQL

Create a MySQL database for the project.

Example:

```sql
CREATE DATABASE littlelemon;
```

Update the `DATABASES` configuration in `littlelemon/settings.py` with your local MySQL credentials.

Do not commit database passwords or other secrets to GitHub.

### 5. Apply Database Migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

### 6. Create a Superuser

```bash
python manage.py createsuperuser
```

Follow the prompts to create your administrator account.

### 7. Run the Development Server

```bash
python manage.py runserver
```

Open the application:

**Website:**

```text
http://127.0.0.1:8000/restaurant/
```

**Django Admin:**

```text
http://127.0.0.1:8000/admin/
```

---

## 🔗 API Endpoints

The application provides REST APIs for menu management and table bookings.

### Menu API

| Method | Endpoint | Description |
| --- | --- | --- |
| GET | `/restaurant/menu/items/` | Retrieve all menu items |
| POST | `/restaurant/menu/items/` | Create a menu item |
| GET | `/restaurant/menu/items/<id>/` | Retrieve a specific menu item |
| PUT | `/restaurant/menu/items/<id>/` | Update a menu item |
| PATCH | `/restaurant/menu/items/<id>/` | Partially update a menu item |
| DELETE | `/restaurant/menu/items/<id>/` | Delete a menu item |

### Booking API

| Method | Endpoint | Description |
| --- | --- | --- |
| GET | `/restaurant/booking/tables/` | Retrieve bookings |
| POST | `/restaurant/booking/tables/` | Create a booking |
| GET | `/restaurant/booking/tables/<id>/` | Retrieve a specific booking |
| PUT | `/restaurant/booking/tables/<id>/` | Update a booking |
| PATCH | `/restaurant/booking/tables/<id>/` | Partially update a booking |
| DELETE | `/restaurant/booking/tables/<id>/` | Delete a booking |

### Authentication API

| Method | Endpoint | Description |
| --- | --- | --- |
| POST | `/auth/users/` | Register a user |
| POST | `/auth/token/login/` | Login and obtain an authentication token |
| POST | `/auth/token/logout/` | Logout |

### Token Authentication

For protected API requests, include the authentication token in the request header:

```http
Authorization: Token YOUR_AUTH_TOKEN
```

---

## 🧪 Running Tests

Run all automated tests:

```bash
python manage.py test
```

Run model tests:

```bash
python manage.py test restaurant.tests.test_models
```

Run API view tests:

```bash
python manage.py test restaurant.tests.test_views
```

Check the Django project configuration:

```bash
python manage.py check
```

Run Ruff:

```bash
python -m ruff check .
```

---

## 🎯 Learning Objectives

Through this project, I practiced:

- Understanding Django's Model-View-Template (MVT) architecture.
- Creating models and performing database operations using Django ORM.
- Working with MySQL database integration.
- Building RESTful APIs using Django REST Framework.
- Implementing CRUD operations.
- Understanding serializers, generic views, viewsets, and routers.
- Implementing token-based authentication.
- Managing users with Djoser.
- Creating Django forms and handling form submissions.
- Working with Django templates and static files.
- Writing automated tests for models and API endpoints.

---

## 🚀 Future Improvements

Potential improvements for the project include:

- Preventing double bookings for the same time slot.
- Adding booking availability checks.
- Implementing booking status management.
- Adding user-specific booking history.
- Implementing role-based permissions.
- Adding API filtering, searching, and pagination.
- Improving deployment, logging, and security.

---
