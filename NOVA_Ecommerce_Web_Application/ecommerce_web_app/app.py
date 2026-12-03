import os
from datetime import datetime
from functools import wraps
from flask import Flask, render_template, request, jsonify, session, redirect, url_for, flash
from flask_sqlalchemy import SQLAlchemy
from werkzeug.security import generate_password_hash, check_password_hash

app = Flask(__name__)
app.config["SECRET_KEY"] = os.getenv("SECRET_KEY", "change-this-secret-key-before-deploying")
app.config["SQLALCHEMY_DATABASE_URI"] = os.getenv("DATABASE_URL", "sqlite:///store.db")
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
db = SQLAlchemy(app)

class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(150), unique=True, nullable=False)
    password_hash = db.Column(db.String(255), nullable=False)
    role = db.Column(db.String(20), default="user", nullable=False)

class Product(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(140), nullable=False)
    description = db.Column(db.Text, default="")
    price = db.Column(db.Float, nullable=False)
    image = db.Column(db.String(500), default="")
    stock = db.Column(db.Integer, default=0)
    category = db.Column(db.String(80), default="General")

class Order(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey("user.id"), nullable=False)
    customer_name = db.Column(db.String(100), nullable=False)
    address = db.Column(db.Text, nullable=False)
    total = db.Column(db.Float, nullable=False)
    status = db.Column(db.String(30), default="Processing")
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    items = db.relationship("OrderItem", backref="order", cascade="all, delete-orphan")

class OrderItem(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    order_id = db.Column(db.Integer, db.ForeignKey("order.id"), nullable=False)
    product_id = db.Column(db.Integer, db.ForeignKey("product.id"), nullable=False)
    product_name = db.Column(db.String(140), nullable=False)
    quantity = db.Column(db.Integer, nullable=False)
    unit_price = db.Column(db.Float, nullable=False)

def current_user():
    if "user_id" not in session:
        return None
    return db.session.get(User, session["user_id"])

def login_required(fn):
    @wraps(fn)
    def wrapper(*args, **kwargs):
        if not current_user():
            return jsonify({"error": "Please log in first."}), 401
        return fn(*args, **kwargs)
    return wrapper

def admin_required(fn):
    @wraps(fn)
    def wrapper(*args, **kwargs):
        user = current_user()
        if not user:
            return jsonify({"error": "Please log in first."}), 401
        if user.role != "admin":
            return jsonify({"error": "Admin access required."}), 403
        return fn(*args, **kwargs)
    return wrapper

def product_json(p):
    return {"id": p.id, "name": p.name, "description": p.description, "price": p.price,
            "image": p.image, "stock": p.stock, "category": p.category}

@app.context_processor
def inject_user():
    u = current_user()
    return {"logged_user": u}

@app.get("/")
def index():
    return render_template("index.html")

@app.get("/login")
def login_page():
    return render_template("login.html")

@app.get("/register")
def register_page():
    return render_template("register.html")

@app.get("/admin")
def admin_page():
    u = current_user()
    if not u:
        return redirect(url_for("login_page"))
    if u.role != "admin":
        flash("Admin access only.", "error")
        return redirect(url_for("index"))
    return render_template("admin.html")

@app.get("/orders")
def orders_page():
    if not current_user():
        return redirect(url_for("login_page"))
    return render_template("orders.html")

@app.post("/api/register")
def register():
    data = request.get_json(silent=True) or {}
    name, email, password = (data.get("name") or "").strip(), (data.get("email") or "").strip().lower(), data.get("password") or ""
    if not name or not email or len(password) < 6:
        return jsonify({"error": "Enter your name, a valid email, and a password of at least 6 characters."}), 400
    if User.query.filter_by(email=email).first():
        return jsonify({"error": "An account with this email already exists."}), 409
    user = User(name=name, email=email, password_hash=generate_password_hash(password), role="user")
    db.session.add(user); db.session.commit()
    session["user_id"] = user.id
    return jsonify({"message": "Account created.", "user": {"name": user.name, "role": user.role}})

@app.post("/api/login")
def login():
    data = request.get_json(silent=True) or {}
    email = (data.get("email") or "").strip().lower()
    user = User.query.filter_by(email=email).first()
    if not user or not check_password_hash(user.password_hash, data.get("password") or ""):
        return jsonify({"error": "Invalid email or password."}), 401
    session.clear(); session["user_id"] = user.id
    return jsonify({"message": "Welcome back.", "user": {"name": user.name, "role": user.role}})

@app.post("/api/logout")
def logout():
    session.clear()
    return jsonify({"message": "Logged out."})

@app.get("/api/me")
def me():
    u = current_user()
    return jsonify({"user": {"id": u.id, "name": u.name, "email": u.email, "role": u.role} if u else None})

@app.get("/api/products")
def products():
    return jsonify([product_json(p) for p in Product.query.order_by(Product.id.desc()).all()])

@app.post("/api/products")
@admin_required
def create_product():
    data = request.get_json(silent=True) or {}
    try:
        name = (data.get("name") or "").strip()
        price, stock = float(data.get("price", 0)), int(data.get("stock", 0))
        if not name or price < 0 or stock < 0: raise ValueError()
    except (ValueError, TypeError):
        return jsonify({"error": "Enter a product name, non-negative price and stock."}), 400
    p = Product(name=name, description=data.get("description", ""), price=price,
                stock=stock, image=data.get("image", ""), category=data.get("category", "General"))
    db.session.add(p); db.session.commit()
    return jsonify(product_json(p)), 201

@app.put("/api/products/<int:product_id>")
@admin_required
def update_product(product_id):
    p = db.session.get(Product, product_id)
    if not p: return jsonify({"error": "Product not found."}), 404
    data = request.get_json(silent=True) or {}
    try:
        if "name" in data: p.name = data["name"].strip()
        if "price" in data: p.price = float(data["price"])
        if "stock" in data: p.stock = int(data["stock"])
        if p.price < 0 or p.stock < 0 or not p.name: raise ValueError()
    except (ValueError, TypeError, AttributeError):
        return jsonify({"error": "Invalid product values."}), 400
    for key in ("description", "image", "category"):
        if key in data: setattr(p, key, data[key])
    db.session.commit()
    return jsonify(product_json(p))

@app.delete("/api/products/<int:product_id>")
@admin_required
def delete_product(product_id):
    p = db.session.get(Product, product_id)
    if not p: return jsonify({"error": "Product not found."}), 404
    db.session.delete(p); db.session.commit()
    return jsonify({"message": "Product deleted."})

@app.post("/api/orders")
@login_required
def create_order():
    data = request.get_json(silent=True) or {}
    items = data.get("items") or []
    customer_name, address = (data.get("customer_name") or "").strip(), (data.get("address") or "").strip()
    if not items or not customer_name or not address:
        return jsonify({"error": "Cart, customer name and delivery address are required."}), 400
    order = Order(user_id=session["user_id"], customer_name=customer_name, address=address, total=0)
    total = 0
    try:
        for item in items:
            pid, qty = int(item["product_id"]), int(item["quantity"])
            p = db.session.get(Product, pid)
            if not p or qty < 1 or p.stock < qty:
                raise ValueError("A product is unavailable or has insufficient stock. Please refresh your cart.")
            total += p.price * qty
            order.items.append(OrderItem(product_id=p.id, product_name=p.name, quantity=qty, unit_price=p.price))
            p.stock -= qty
        order.total = round(total, 2)
        db.session.add(order); db.session.commit()
    except (KeyError, ValueError, TypeError) as e:
        db.session.rollback()
        return jsonify({"error": str(e) or "Invalid cart."}), 400
    return jsonify({"message": "Order placed successfully.", "order_id": order.id}), 201

@app.get("/api/orders")
@login_required
def get_orders():
    u = current_user()
    query = Order.query.order_by(Order.created_at.desc())
    if u.role != "admin": query = query.filter_by(user_id=u.id)
    result = []
    for o in query.all():
        result.append({"id": o.id, "customer_name": o.customer_name, "address": o.address,
                       "total": o.total, "status": o.status, "created_at": o.created_at.strftime("%d %b %Y, %I:%M %p"),
                       "items": [{"name": i.product_name, "quantity": i.quantity, "price": i.unit_price} for i in o.items]})
    return jsonify(result)

@app.patch("/api/orders/<int:order_id>")
@admin_required
def update_order(order_id):
    o = db.session.get(Order, order_id)
    if not o: return jsonify({"error": "Order not found."}), 404
    status = (request.get_json(silent=True) or {}).get("status")
    if status not in ("Processing", "Shipped", "Delivered", "Cancelled"):
        return jsonify({"error": "Invalid order status."}), 400
    o.status = status; db.session.commit()
    return jsonify({"message": "Order status updated."})

def seed():
    if not User.query.filter_by(email="admin@shopdemo.com").first():
        db.session.add(User(name="Store Admin", email="admin@shopdemo.com",
                            password_hash=generate_password_hash("Admin@123"), role="admin"))
    if Product.query.count() == 0:
        demo = [
            ("Wireless Headphones", "Comfortable over-ear headphones with rich sound.", 2499, 18, "Electronics", "https://images.unsplash.com/photo-1505740420928-5e560c06d30e?w=700"),
            ("Smart Watch", "Track your day with a bright smart display.", 3299, 12, "Electronics", "https://images.unsplash.com/photo-1523275335684-37898b6baf30?w=700"),
            ("Everyday Backpack", "A durable backpack for work, college and travel.", 1499, 25, "Lifestyle", "https://images.unsplash.com/photo-1553062407-98eeb64c6a62?w=700"),
            ("Running Shoes", "Lightweight everyday trainers for active days.", 2899, 14, "Fashion", "https://images.unsplash.com/photo-1542291026-7eec264c27ff?w=700"),
            ("Desk Lamp", "Minimal LED desk lamp for your workspace.", 999, 30, "Home", "https://images.unsplash.com/photo-150C?auto=format&w=700"),
            ("Ceramic Coffee Mug", "A simple ceramic mug for your daily coffee.", 399, 40, "Home", "https://images.unsplash.com/photo-1514228742587-6b1558f04b13?w=700"),
        ]
        for name, desc, price, stock, cat, img in demo:
            db.session.add(Product(name=name, description=desc, price=price, stock=stock, category=cat, image=img))
    db.session.commit()

with app.app_context():
    db.create_all()
    seed()

if __name__ == "__main__":
    app.run(debug=os.getenv("FLASK_DEBUG", "1") == "1")
