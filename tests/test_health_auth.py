import pytest

def test_health_endpoint(client):
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}

def test_customer_can_login(client):
    response = client.post("/api/auth/login", json={
        "email": "customer@shopsphere.example.com", "password": "DemoPass123!"
    })
    assert response.status_code == 200
    assert response.json()["token_type"] == "bearer"

def test_invalid_password_is_rejected(client):
    response = client.post("/api/auth/login", json={
        "email": "customer@shopsphere.example.com", "password": "wrong-password"
    })
    assert response.status_code == 401

def test_register_new_customer(client):
    response = client.post("/api/auth/register", json={
        "name": "New Customer", "email": "new@example.com", "password": "StrongPass123"
    })
    assert response.status_code == 201
    assert response.json()["email"] == "new@example.com"

def test_duplicate_registration_returns_conflict(client):
    payload = {"name": "Customer", "email": "customer@shopsphere.example.com", "password": "StrongPass123"}
    response = client.post("/api/auth/register", json=payload)
    assert response.status_code == 409

@pytest.mark.parametrize("payload", [
    {"name": "", "email": "a@example.com", "password": "StrongPass123"},
    {"name": "Valid Name", "email": "not-an-email", "password": "StrongPass123"},
    {"name": "Valid Name", "email": "a@example.com", "password": "short"},
])
def test_registration_validation(client, payload):
    assert client.post("/api/auth/register", json=payload).status_code == 422

def test_cart_requires_authentication(client):
    assert client.get("/api/cart").status_code == 401
