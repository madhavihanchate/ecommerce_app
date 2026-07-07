# ShopEase - E-Commerce Web Application

A production-ready e-commerce web application built with Django, Django REST Framework, MySQL, and Bootstrap.

## Features

- **User Authentication** - JWT-based authentication with registration and login
- **Role-Based Access** - Admin and User roles with appropriate permissions
- **Product Management** - Full CRUD for products (Admin only)
- **Product Catalog** - Search, filter by category/price, sort by various fields
- **Shopping Cart** - Session-based cart with add/update/remove
- **Checkout** - Order placement with stock validation
- **Order Management** - Order history, detail view, and status tracking
- **Admin Panel** - Django admin for managing products, orders, and users
- **REST APIs** - Comprehensive REST API endpoints
- **Responsive UI** - Bootstrap 5 responsive design

## Tech Stack

| Component  | Technology            |
|------------|-----------------------|
| Backend    | Python 3, Django 5    |
| API        | Django REST Framework |
| Database   | MySQL                 |
| Auth       | JWT (SimpleJWT)       |
| Frontend   | HTML, CSS, Bootstrap 5, JavaScript |
| Filtering  | django-filter         |

## Project Structure

```
ecommerce_app/
├── accounts/          # User auth, profiles, roles
├── cart/              # Session-based shopping cart
├── ecom/              # Django project settings/urls
├── orders/            # Checkout, orders, status tracking
├── products/          # Product/category models, CRUD, filtering
├── templates/         # Base templates (home, navbar)
├── static/            # CSS, JS files
├── manage.py
├── requirements.txt
├── .env.example
└── README.md
```

## Setup Instructions

### Prerequisites

- Python 3.10+
- MySQL 8.0+
- pip (Python package manager)

### 1. Clone and Navigate

```bash
cd ecommerce_app
```

### 2. Create Virtual Environment

```bash
python -m venv venv
# Windows
venv\Scripts\activate
# Linux/Mac
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Database

Create a MySQL database:

```sql
CREATE DATABASE ecommerce_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
```

### 5. Configure Environment

Copy `.env.example` to `.env` and update the values:

```bash
cp .env.example .env
```

Edit `.env` with your MySQL credentials:

```env
SECRET_KEY=django-insecure-change-me-in-production
DEBUG=True
DJANGO_ALLOWED_HOSTS=localhost,127.0.0.1
DB_NAME=ecommerce_db
DB_USER=root
DB_PASSWORD=your_mysql_password
DB_HOST=localhost
DB_PORT=3306
JWT_ACCESS_TOKEN_LIFETIME_MINUTES=60
JWT_REFRESH_TOKEN_LIFETIME_DAYS=7
```

### 6. Run Migrations

```bash
python manage.py makemigrations accounts products orders
python manage.py migrate
```

### 7. Create Superuser

```bash
python manage.py createsuperuser
```

### 8. Collect Static Files

```bash
python manage.py collectstatic --noinput
```

### 9. Start Development Server

```bash
python manage.py runserver
```

Open http://127.0.0.1:8000/ in your browser.

### 10. (Optional) Load Sample Data

```bash
python manage.py shell
```

```python
from products.models import Category, Product
cat = Category.objects.create(name="Electronics", description="Electronic gadgets")
Product.objects.create(category=cat, name="Sample Product", description="A sample product", price=29.99, stock=100)
```

## API Endpoints

### Authentication

| Method | Endpoint               | Description        |
|--------|------------------------|--------------------|
| POST   | /api/auth/register/    | Register new user  |
| POST   | /api/auth/token/       | Obtain JWT tokens  |
| POST   | /api/auth/token/refresh/ | Refresh JWT token |
| GET    | /api/auth/me/          | Get current user   |

### Products

| Method | Endpoint                    | Description           |
|--------|-----------------------------|-----------------------|
| GET    | /api/products/              | List products         |
| POST   | /api/products/              | Create product (Admin)|
| GET    | /api/products/{slug}/       | Product detail        |
| PUT    | /api/products/{slug}/       | Update (Admin)        |
| DELETE | /api/products/{slug}/       | Delete (Admin)        |
| GET    | /api/products/categories/   | List categories       |

**Query params:** `?search=`, `?category=`, `?min_price=`, `?max_price=`, `?in_stock=true`, `?ordering=`

### Cart

| Method | Endpoint           | Description      |
|--------|--------------------|------------------|
| GET    | /api/cart/         | Get cart details |
| POST   | /api/cart/add/     | Add item         |
| POST   | /api/cart/update/  | Update quantity  |
| POST   | /api/cart/remove/  | Remove item      |

### Orders

| Method | Endpoint                | Description             |
|--------|-------------------------|-------------------------|
| GET    | /api/orders/            | List orders             |
| POST   | /api/orders/checkout/   | Place order             |
| GET    | /api/orders/{id}/       | Order detail            |
| PATCH  | /api/orders/{id}/status/| Update status (Admin)   |

## Roles

- **Admin**: Full access to product CRUD, order status updates, admin panel
- **User**: Browse products, manage cart, place orders, view own orders

Create admin users via `createsuperuser`. Regular users registered via the UI or API get the "User" role by default. To promote a user to admin, use the Django admin panel.
