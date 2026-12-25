"""SQLite persistence for the ShopSphere demo application."""
import os
import sqlite3
from pathlib import Path

DB_PATH = os.getenv("SHOPSPHERE_DB", str(Path(__file__).resolve().parent.parent / "shopsphere.db"))

SCHEMA = """
PRAGMA foreign_keys = ON;
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    email TEXT NOT NULL UNIQUE,
    password TEXT NOT NULL,
    role TEXT NOT NULL DEFAULT 'customer'
);
CREATE TABLE IF NOT EXISTS products (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    description TEXT NOT NULL DEFAULT '',
    category TEXT NOT NULL,
    price REAL NOT NULL CHECK(price >= 0),
    stock INTEGER NOT NULL CHECK(stock >= 0),
    active INTEGER NOT NULL DEFAULT 1
);
CREATE TABLE IF NOT EXISTS carts (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER NOT NULL UNIQUE REFERENCES users(id)
);
CREATE TABLE IF NOT EXISTS cart_items (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    cart_id INTEGER NOT NULL REFERENCES carts(id) ON DELETE CASCADE,
    product_id INTEGER NOT NULL REFERENCES products(id),
    quantity INTEGER NOT NULL CHECK(quantity > 0),
    UNIQUE(cart_id, product_id)
);
CREATE TABLE IF NOT EXISTS orders (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER NOT NULL REFERENCES users(id),
    status TEXT NOT NULL,
    total REAL NOT NULL,
    created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
);
CREATE TABLE IF NOT EXISTS order_items (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    order_id INTEGER NOT NULL REFERENCES orders(id) ON DELETE CASCADE,
    product_id INTEGER NOT NULL REFERENCES products(id),
    product_name TEXT NOT NULL,
    unit_price REAL NOT NULL,
    quantity INTEGER NOT NULL
);
CREATE TABLE IF NOT EXISTS payments (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    order_id INTEGER NOT NULL UNIQUE REFERENCES orders(id),
    status TEXT NOT NULL,
    amount REAL NOT NULL,
    payment_method TEXT NOT NULL
);
"""

SEED_PRODUCTS = [
    ("Wireless Mouse", "Ergonomic wireless mouse", "Accessories", 799.00, 25),
    ("Mechanical Keyboard", "Compact mechanical keyboard", "Accessories", 2499.00, 12),
    ("USB-C Hub", "Six-port USB-C hub", "Accessories", 1599.00, 8),
    ("Laptop Stand", "Adjustable aluminium stand", "Office", 1199.00, 0),
    ("27-inch Monitor", "Full HD office monitor", "Electronics", 12999.00, 5),
]

def connect():
    conn = sqlite3.connect(DB_PATH, timeout=10)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    return conn

def init_db():
    with connect() as conn:
        conn.executescript(SCHEMA)
        count = conn.execute("SELECT COUNT(*) FROM products").fetchone()[0]
        if count == 0:
            conn.executemany(
                "INSERT INTO products(name, description, category, price, stock) VALUES (?, ?, ?, ?, ?)",
                SEED_PRODUCTS,
            )
        # Demo accounts are for local practice only; never reuse these credentials.
        if conn.execute("SELECT COUNT(*) FROM users").fetchone()[0] == 0:
            conn.execute(
                "INSERT INTO users(name,email,password,role) VALUES (?,?,?,?)",
                ("Demo Customer", "customer@shopsphere.example.com", "DemoPass123!", "customer"),
            )
            conn.execute(
                "INSERT INTO users(name,email,password,role) VALUES (?,?,?,?)",
                ("Demo Admin", "admin@shopsphere.example.com", "AdminPass123!", "admin"),
            )
        for row in conn.execute("SELECT id FROM users"):
            conn.execute("INSERT OR IGNORE INTO carts(user_id) VALUES (?)", (row["id"],))

def reset_db():
    """Reset tables to a known state. Intended for local tests only."""
    with connect() as conn:
        for table in ("payments", "order_items", "orders", "cart_items", "carts", "products", "users"):
            conn.execute(f"DELETE FROM {table}")
        conn.execute("DELETE FROM sqlite_sequence")
        conn.executemany(
            "INSERT INTO users(name,email,password,role) VALUES (?,?,?,?)",
            [
                ("Demo Customer", "customer@shopsphere.example.com", "DemoPass123!", "customer"),
                ("Demo Admin", "admin@shopsphere.example.com", "AdminPass123!", "admin"),
            ],
        )
        conn.executemany(
            "INSERT INTO products(name, description, category, price, stock) VALUES (?, ?, ?, ?, ?)",
            SEED_PRODUCTS,
        )
        conn.execute("INSERT INTO carts(user_id) VALUES (1)")
        conn.execute("INSERT INTO carts(user_id) VALUES (2)")
