def test_add_product_to_cart(client, customer_headers):
    response = client.post("/api/cart/items", headers=customer_headers,
                           json={"product_id": 1, "quantity": 2})
    assert response.status_code == 201
    assert response.json()["quantity"] == 2

def test_cart_total_is_calculated(client, customer_headers):
    client.post("/api/cart/items", headers=customer_headers,
                json={"product_id": 1, "quantity": 2})
    cart = client.get("/api/cart", headers=customer_headers)
    assert cart.status_code == 200
    assert cart.json()["total"] == 1598.00

def test_cart_rejects_quantity_above_stock(client, customer_headers):
    response = client.post("/api/cart/items", headers=customer_headers,
                           json={"product_id": 1, "quantity": 26})
    assert response.status_code == 409

def test_cart_rejects_out_of_stock_product(client, customer_headers):
    response = client.post("/api/cart/items", headers=customer_headers,
                           json={"product_id": 4, "quantity": 1})
    assert response.status_code == 409

def test_cart_quantity_can_be_updated(client, customer_headers):
    client.post("/api/cart/items", headers=customer_headers,
                json={"product_id": 1, "quantity": 1})
    response = client.patch("/api/cart/items/1", headers=customer_headers,
                            json={"quantity": 3})
    assert response.status_code == 200
    assert response.json()["quantity"] == 3

def test_cart_item_can_be_removed(client, customer_headers):
    client.post("/api/cart/items", headers=customer_headers,
                json={"product_id": 1, "quantity": 1})
    response = client.delete("/api/cart/items/1", headers=customer_headers)
    assert response.status_code == 204
    assert client.get("/api/cart", headers=customer_headers).json()["count"] == 0

def test_checkout_empty_cart_is_rejected(client, customer_headers):
    response = client.post("/api/checkout", headers=customer_headers,
                           json={"address": "12 Example Street, Bhopal", "payment_method": "demo_card"})
    assert response.status_code == 400

def test_checkout_creates_order_and_reduces_stock(client, customer_headers):
    client.post("/api/cart/items", headers=customer_headers,
                json={"product_id": 1, "quantity": 2})
    response = client.post("/api/checkout", headers=customer_headers,
                           json={"address": "12 Example Street, Bhopal", "payment_method": "demo_card"})
    assert response.status_code == 201
    body = response.json()
    assert body["status"] == "confirmed"
    assert body["total"] == 1598.00
    assert body["payment_status"] == "paid"
    product = client.get("/api/products/1").json()
    assert product["stock"] == 23

def test_customer_can_view_own_order(client, customer_headers):
    client.post("/api/cart/items", headers=customer_headers,
                json={"product_id": 1, "quantity": 1})
    checkout = client.post("/api/checkout", headers=customer_headers,
                           json={"address": "12 Example Street, Bhopal", "payment_method": "cash_on_delivery"})
    order_id = checkout.json()["order_id"]
    response = client.get(f"/api/orders/{order_id}", headers=customer_headers)
    assert response.status_code == 200
    assert response.json()["payment"]["status"] == "pending"

def test_customer_cannot_view_nonexistent_order(client, customer_headers):
    assert client.get("/api/orders/9999", headers=customer_headers).status_code == 404
