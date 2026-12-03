# NOVA — E-Commerce Web Application

A full-stack starter store built with Flask, SQLAlchemy, SQLite (default), Bootstrap, and vanilla JavaScript.

## Features
- Product catalog with category filters and product stock display
- Shopping cart saved in browser local storage
- User registration, login, logout, and password hashing
- Role-based access: User and Admin
- Admin product create, edit, and delete
- Checkout creates orders and deducts stock
- Users can view their own orders; admins can view all orders
- Admin can update order status: Processing, Shipped, Delivered, Cancelled
- JSON REST API under `/api`

## Requirements
- Python 3.10+
- pip

## Run on Windows (PowerShell)
1. Extract the ZIP.
2. Open PowerShell inside the extracted `ecommerce_web_app` folder.
3. Create a virtual environment:
   ```powershell
   py -m venv venv
   .\venv\Scripts\Activate.ps1
   ```
4. Install packages:
   ```powershell
   pip install -r requirements.txt
   ```
5. Start the website:
   ```powershell
   python app.py
   ```
6. Open `http://127.0.0.1:5000`.

The SQLite database (`store.db`) is created automatically on first run and sample products are inserted.

## Demo admin login
- Email: `admin@shopdemo.com`
- Password: `Admin@123`

Register a normal account using the Register page to test the User role.

## Database configuration
SQLite is the zero-configuration default. SQLAlchemy also supports MySQL and PostgreSQL.

For PostgreSQL:
```powershell
pip install "psycopg[binary]"
$env:DATABASE_URL="postgresql+psycopg://username:password@localhost:5432/ecommerce"
python app.py
```

For MySQL:
```powershell
pip install pymysql
$env:DATABASE_URL="mysql+pymysql://username:password@localhost:3306/ecommerce"
python app.py
```
Create the target database in your database server first. Set a strong `SECRET_KEY` environment variable before deployment.

## Main routes
- `/` — Store
- `/login`, `/register` — Authentication
- `/orders` — User order history and checkout entry
- `/admin` — Admin dashboard

## API endpoints
| Method | Endpoint | Access | Purpose |
|---|---|---|---|
| GET | `/api/products` | Public | List products |
| POST | `/api/products` | Admin | Create product |
| PUT | `/api/products/<id>` | Admin | Update product |
| DELETE | `/api/products/<id>` | Admin | Delete product |
| POST | `/api/register` | Public | Register |
| POST | `/api/login` | Public | Login |
| POST | `/api/logout` | Any | Logout |
| GET | `/api/me` | Public | Current session |
| POST | `/api/orders` | User/Admin | Checkout |
| GET | `/api/orders` | User/Admin | Own orders (admin sees all) |
| PATCH | `/api/orders/<id>` | Admin | Update order status |

## Notes before production
This is a learning/demo project, not a production-hardened commerce platform. Before public deployment, add CSRF protection, rate limiting, email verification/password reset, payment gateway integration, server-side cart persistence, database migrations, secure cookie settings, HTTPS, audit logging, and stronger input validation. Do not use the demo admin password in a deployed environment.
