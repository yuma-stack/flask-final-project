# 🛒 ShopKH – Flask E-Commerce

A full-stack e-commerce web application built with **Python Flask**, **SQLAlchemy**, and **Bootstrap 5**.

---

## Tech Stack

| Layer      | Technology                          |
|------------|-------------------------------------|
| Frontend   | HTML5, CSS3, Bootstrap 5, Vanilla JS |
| Backend    | Python 3.11+, Flask 3               |
| ORM        | Flask-SQLAlchemy                    |
| Auth       | Flask-Login + Flask-Bcrypt          |
| Migrations | Flask-Migrate (Alembic)             |
| Database   | MySQL or PostgreSQL                 |
| Templates  | Jinja2                              |

---

## Project Structure

```
ecommerce/
├── app/
│   ├── __init__.py          # App factory
│   ├── models.py            # SQLAlchemy models
│   ├── config.py            # Config classes
│   ├── blueprints/
│   │   ├── auth/            # Login, Register, Logout
│   │   ├── products/        # Product CRUD
│   │   ├── cart/            # Shopping cart
│   │   ├── orders/          # Checkout & order history
│   │   └── admin/           # Admin dashboard
│   ├── templates/           # Jinja2 HTML templates
│   └── static/              # CSS, JS, images
├── seed.py                  # Sample data seeder
├── run.py                   # App entry point
├── requirements.txt
└── .env.example
```

---

## Setup & Installation

### 1. Clone the project

```bash
git clone <repo-url>
cd ecommerce
```

### 2. Create virtual environment

```bash
python -m venv venv

# Windows
venv\Scripts\activate

# macOS / Linux
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

```bash
cp .env.example .env
```

Edit `.env` with your database credentials:

```env
SECRET_KEY=your-secret-key-here
DATABASE_URL=mysql+pymysql://root:password@localhost/ecommerce_db
```

### 5. Create the database

**MySQL:**
```sql
CREATE DATABASE ecommerce_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
```

**PostgreSQL:**
```sql
CREATE DATABASE ecommerce_db;
```

### 6. Run database migrations

```bash
flask db init
flask db migrate -m "initial migration"
flask db upgrade
```

### 7. Seed sample data

```bash
python seed.py
```

This creates:
- 2 categories (Electronics, Fashion)
- 5 products with images
- 1 admin user: `admin@shopkh.com` / `admin123`
- 1 regular user: `user@shopkh.com` / `user123`

### 8. Run the application

```bash
python run.py
```

Visit: **http://localhost:5000**

---

## Features

### Customer
- Browse and search products with pagination
- Filter by category
- Add to cart with quantity control
- Checkout and place orders
- Order history with status tracking

### Admin
- Dashboard with stats (products, orders, users)
- Full product CRUD (create, edit, delete)
- Manage categories
- Update order status (pending → processing → shipped → delivered)

---

## Demo Credentials

| Role  | Email               | Password  |
|-------|---------------------|-----------|
| Admin | admin@shopkh.com    | admin123  |
| User  | user@shopkh.com     | user123   |

---

## API Routes

| Method | Endpoint                       | Description           |
|--------|--------------------------------|-----------------------|
| GET    | /                              | Homepage              |
| GET    | /products/                     | Product list          |
| GET    | /products/\<id\>               | Product detail        |
| GET    | /cart/                         | View cart             |
| POST   | /cart/add                      | Add to cart           |
| POST   | /cart/update/\<id\>            | Update quantity       |
| POST   | /cart/remove/\<id\>            | Remove from cart      |
| GET    | /orders/checkout               | Checkout page         |
| POST   | /orders/checkout               | Place order           |
| GET    | /orders/                       | Order history         |
| GET    | /orders/\<id\>                 | Order detail          |
| GET    | /auth/login                    | Login/Register page   |
| POST   | /auth/login                    | Login                 |
| GET    | /auth/logout                   | Logout                |
| GET    | /admin/                        | Admin dashboard       |
| GET    | /products/create               | New product form      |
| GET    | /products/\<id\>/edit          | Edit product form     |
| POST   | /products/\<id\>/delete        | Delete product        |

---

Built with ❤️ using Flask + Bootstrap 5 | Phnom Penh, Cambodia
