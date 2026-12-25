def test_customer_cannot_create_admin_product(client, customer_headers):
    response = client.post("/api/admin/products", headers=customer_headers, json={
        "name": "New Product", "description": "Test", "category": "Test",
        "price": 100, "stock": 10
    })
    assert response.status_code == 403

def test_admin_can_create_product(client, admin_headers):
    response = client.post("/api/admin/products", headers=admin_headers, json={
        "name": "Desk Lamp", "description": "LED desk lamp", "category": "Home",
        "price": 899, "stock": 10
    })
    assert response.status_code == 201
    assert response.json()["name"] == "Desk Lamp"

def test_admin_can_update_stock(client, admin_headers):
    response = client.patch("/api/admin/products/1/stock",
                            headers=admin_headers, params={"quantity": 40})
    assert response.status_code == 200
    assert response.json()["stock"] == 40

def test_admin_stock_cannot_be_negative(client, admin_headers):
    response = client.patch("/api/admin/products/1/stock",
                            headers=admin_headers, params={"quantity": -1})
    assert response.status_code == 422
