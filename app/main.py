"""ShopSphere demo e-commerce API.

This is a QA learning target, not production commerce software.
"""
from fastapi import FastAPI, HTTPException, Header, Query
from pydantic import BaseModel, Field, EmailStr
from typing import Optional
from app.database import connect, init_db

app = FastAPI(
    title="ShopSphere API",
    description="Local e-commerce demo API for QA practice.",
    version="1.0.0",
)

@app.on_event("startup")
def startup():
    init_db()

class RegisterBody(BaseModel):
    name: str = Field(min_length=1, max_length=80)
    email: EmailStr
    password: str = Field(min_length=8, max_length=100)

class LoginBody(BaseModel):
    email: EmailStr
    password: str

class CartItemBody(BaseModel):
    product_id: int = Field(gt=0)
    quantity: int = Field(gt=0, le=20)

class QuantityBody(BaseModel):
    quantity: int = Field(gt=0, le=20)

class CheckoutBody(BaseModel):
    address: str = Field(min_length=10, max_length=250)
    payment_method: str = Field(pattern="^(demo_card|cash_on_delivery)$")

class ProductBody(BaseModel):
    name: str = Field(min_length=2, max_length=100)
    description: str = Field(default="", max_length=500)
    category: str = Field(min_length=2, max_length=60)
    price: float = Field(ge=0)
    stock: int = Field(ge=0)

def user_from_token(authorization: Optional[str], admin=False):
    if not authorization or not authorization.startswith("Bearer "):
        raise HTTPException(401, "Authentication required")
    token = authorization[7:]
    with connect() as db:
        row = db.execute("SELECT id,email,role FROM users WHERE email=?", (token,)).fetchone()
    if not row:
        raise HTTPException(401, "Invalid token")
    user = dict(row)
    if admin and user["role"] != "admin":
        raise HTTPException(403, "Administrator access required")
    return user

def cart_for(db, user_id):
    row = db.execute("SELECT id FROM carts WHERE user_id=?", (user_id,)).fetchone()
    if not row:
        cur = db.execute("INSERT INTO carts(user_id) VALUES (?)", (user_id,))
        return cur.lastrowid
    return row["id"]

@app.get("/health", tags=["System"])
def health():
    return {"status": "ok"}

@app.post("/api/auth/register", status_code=201, tags=["Authentication"])
def register(body: RegisterBody):
    with connect() as db:
        try:
            cur = db.execute(
                "INSERT INTO users(name,email,password,role) VALUES (?,?,?,'customer')",
                (body.name.strip(), body.email.lower(), body.password),
            )
            db.execute("INSERT INTO carts(user_id) VALUES (?)", (cur.lastrowid,))
        except Exception as exc:
            if "UNIQUE" in str(exc):
                raise HTTPException(409, "Email already registered")
            raise
    return {"id": cur.lastrowid, "name": body.name.strip(), "email": body.email.lower()}

@app.post("/api/auth/login", tags=["Authentication"])
def login(body: LoginBody):
    with connect() as db:
        user = db.execute(
            "SELECT id,email,role FROM users WHERE email=? AND password=?",
            (body.email.lower(), body.password),
        ).fetchone()
    if not user:
        raise HTTPException(401, "Invalid email or password")
    # Deliberately simple demo token. Not secure and not for production.
    return {"access_token": user["email"], "token_type": "bearer", "role": user["role"]}

@app.get("/api/products", tags=["Products"])
def list_products(
    category: Optional[str] = None,
    search: Optional[str] = None,
    min_price: Optional[float] = Query(default=None, ge=0),
    max_price: Optional[float] = Query(default=None, ge=0),
    sort: str = "name",
):
    allowed_sorts = {"name": "name", "price_asc": "price ASC", "price_desc": "price DESC"}
    if sort not in allowed_sorts:
        raise HTTPException(400, "Unsupported sort option")
    sql = "SELECT id,name,description,category,price,stock FROM products WHERE active=1"
    args = []
    if category:
        sql += " AND lower(category)=lower(?)"; args.append(category)
    if search:
        sql += " AND (lower(name) LIKE ? OR lower(description) LIKE ?)"
        args.extend([f"%{search.lower()}%", f"%{search.lower()}%"])
    if min_price is not None:
        sql += " AND price >= ?"; args.append(min_price)
    if max_price is not None:
        sql += " AND price <= ?"; args.append(max_price)
    sql += " ORDER BY " + allowed_sorts[sort]
    with connect() as db:
        rows = db.execute(sql, args).fetchall()
    return {"items": [dict(row) for row in rows], "count": len(rows)}

@app.get("/api/products/{product_id}", tags=["Products"])
def get_product(product_id: int):
    with connect() as db:
        row = db.execute(
            "SELECT id,name,description,category,price,stock FROM products WHERE id=? AND active=1",
            (product_id,),
        ).fetchone()
    if not row:
        raise HTTPException(404, "Product not found")
    return dict(row)

@app.get("/api/cart", tags=["Cart"])
def get_cart(authorization: Optional[str] = Header(default=None)):
    user = user_from_token(authorization)
    with connect() as db:
        cart_id = cart_for(db, user["id"])
        rows = db.execute(
            """SELECT p.id AS product_id,p.name,p.price,p.stock,ci.quantity,
                      (p.price * ci.quantity) AS line_total
               FROM cart_items ci JOIN products p ON p.id=ci.product_id
               WHERE ci.cart_id=? ORDER BY p.id""",
            (cart_id,),
        ).fetchall()
    items = [dict(r) for r in rows]
    return {"items": items, "count": len(items), "total": round(sum(x["line_total"] for x in items), 2)}

@app.post("/api/cart/items", status_code=201, tags=["Cart"])
def add_cart_item(body: CartItemBody, authorization: Optional[str] = Header(default=None)):
    user = user_from_token(authorization)
    with connect() as db:
        product = db.execute("SELECT id,stock FROM products WHERE id=? AND active=1", (body.product_id,)).fetchone()
        if not product:
            raise HTTPException(404, "Product not found")
        cart_id = cart_for(db, user["id"])
        existing = db.execute(
            "SELECT quantity FROM cart_items WHERE cart_id=? AND product_id=?",
            (cart_id, body.product_id),
        ).fetchone()
        new_quantity = body.quantity + (existing["quantity"] if existing else 0)
        if new_quantity > product["stock"]:
            raise HTTPException(409, "Requested quantity exceeds available stock")
        if existing:
            db.execute(
                "UPDATE cart_items SET quantity=? WHERE cart_id=? AND product_id=?",
                (new_quantity, cart_id, body.product_id),
            )
        else:
            db.execute(
                "INSERT INTO cart_items(cart_id,product_id,quantity) VALUES (?,?,?)",
                (cart_id, body.product_id, body.quantity),
            )
    return {"message": "Item added to cart", "product_id": body.product_id, "quantity": new_quantity}

@app.patch("/api/cart/items/{product_id}", tags=["Cart"])
def update_cart_item(product_id: int, body: QuantityBody, authorization: Optional[str] = Header(default=None)):
    user = user_from_token(authorization)
    with connect() as db:
        cart_id = cart_for(db, user["id"])
        product = db.execute("SELECT stock FROM products WHERE id=?", (product_id,)).fetchone()
        item = db.execute(
            "SELECT id FROM cart_items WHERE cart_id=? AND product_id=?", (cart_id, product_id)
        ).fetchone()
        if not item or not product:
            raise HTTPException(404, "Cart item not found")
        if body.quantity > product["stock"]:
            raise HTTPException(409, "Requested quantity exceeds available stock")
        db.execute("UPDATE cart_items SET quantity=? WHERE id=?", (body.quantity, item["id"]))
    return {"message": "Cart quantity updated", "quantity": body.quantity}

@app.delete("/api/cart/items/{product_id}", status_code=204, tags=["Cart"])
def remove_cart_item(product_id: int, authorization: Optional[str] = Header(default=None)):
    user = user_from_token(authorization)
    with connect() as db:
        cart_id = cart_for(db, user["id"])
        cur = db.execute(
            "DELETE FROM cart_items WHERE cart_id=? AND product_id=?", (cart_id, product_id)
        )
        if cur.rowcount == 0:
            raise HTTPException(404, "Cart item not found")
    return None

@app.post("/api/checkout", status_code=201, tags=["Checkout"])
def checkout(body: CheckoutBody, authorization: Optional[str] = Header(default=None)):
    user = user_from_token(authorization)
    with connect() as db:
        cart_id = cart_for(db, user["id"])
        items = db.execute(
            """SELECT p.id,p.name,p.price,p.stock,ci.quantity
               FROM cart_items ci JOIN products p ON p.id=ci.product_id
               WHERE ci.cart_id=?""", (cart_id,)
        ).fetchall()
        if not items:
            raise HTTPException(400, "Cart is empty")
        for item in items:
            if item["quantity"] > item["stock"]:
                raise HTTPException(409, f"Insufficient stock for {item['name']}")
        total = round(sum(i["price"] * i["quantity"] for i in items), 2)
        cur = db.execute(
            "INSERT INTO orders(user_id,status,total) VALUES (?,?,?)",
            (user["id"], "confirmed", total),
        )
        order_id = cur.lastrowid
        for item in items:
            db.execute(
                "INSERT INTO order_items(order_id,product_id,product_name,unit_price,quantity) VALUES (?,?,?,?,?)",
                (order_id, item["id"], item["name"], item["price"], item["quantity"]),
            )
            db.execute("UPDATE products SET stock=stock-? WHERE id=?", (item["quantity"], item["id"]))
        payment_status = "paid" if body.payment_method == "demo_card" else "pending"
        db.execute(
            "INSERT INTO payments(order_id,status,amount,payment_method) VALUES (?,?,?,?)",
            (order_id, payment_status, total, body.payment_method),
        )
        db.execute("DELETE FROM cart_items WHERE cart_id=?", (cart_id,))
    return {"order_id": order_id, "status": "confirmed", "total": total, "payment_status": payment_status}

@app.get("/api/orders", tags=["Orders"])
def list_orders(authorization: Optional[str] = Header(default=None)):
    user = user_from_token(authorization)
    with connect() as db:
        rows = db.execute(
            "SELECT id,status,total,created_at FROM orders WHERE user_id=? ORDER BY id DESC",
            (user["id"],),
        ).fetchall()
    return {"items": [dict(r) for r in rows], "count": len(rows)}

@app.get("/api/orders/{order_id}", tags=["Orders"])
def get_order(order_id: int, authorization: Optional[str] = Header(default=None)):
    user = user_from_token(authorization)
    with connect() as db:
        order = db.execute(
            "SELECT id,user_id,status,total,created_at FROM orders WHERE id=?", (order_id,)
        ).fetchone()
        if not order or order["user_id"] != user["id"]:
            raise HTTPException(404, "Order not found")
        items = db.execute(
            "SELECT product_id,product_name,unit_price,quantity FROM order_items WHERE order_id=?",
            (order_id,),
        ).fetchall()
        payment = db.execute(
            "SELECT status,amount,payment_method FROM payments WHERE order_id=?", (order_id,)
        ).fetchone()
    return {"order": dict(order), "items": [dict(r) for r in items], "payment": dict(payment)}

@app.post("/api/admin/products", status_code=201, tags=["Admin"])
def admin_create_product(body: ProductBody, authorization: Optional[str] = Header(default=None)):
    user_from_token(authorization, admin=True)
    with connect() as db:
        cur = db.execute(
            "INSERT INTO products(name,description,category,price,stock) VALUES (?,?,?,?,?)",
            (body.name, body.description, body.category, body.price, body.stock),
        )
        product_id = cur.lastrowid
    return {"id": product_id, **body.model_dump()}

@app.patch("/api/admin/products/{product_id}/stock", tags=["Admin"])
def admin_update_stock(product_id: int, quantity: int = Query(ge=0), authorization: Optional[str] = Header(default=None)):
    user_from_token(authorization, admin=True)
    with connect() as db:
        cur = db.execute("UPDATE products SET stock=? WHERE id=?", (quantity, product_id))
        if cur.rowcount == 0:
            raise HTTPException(404, "Product not found")
    return {"product_id": product_id, "stock": quantity}
