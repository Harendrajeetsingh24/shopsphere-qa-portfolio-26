import os
import tempfile
import pytest
from fastapi.testclient import TestClient

@pytest.fixture()
def client(tmp_path, monkeypatch):
    # Each test receives an isolated SQLite database.
    db_file = tmp_path / "test_shopsphere.db"
    monkeypatch.setenv("SHOPSPHERE_DB", str(db_file))
    from app import database
    database.DB_PATH = str(db_file)
    database.init_db()
    from app.main import app
    with TestClient(app) as test_client:
        yield test_client

@pytest.fixture()
def customer_token(client):
    response = client.post("/api/auth/login", json={
        "email": "customer@shopsphere.example.com", "password": "DemoPass123!"
    })
    assert response.status_code == 200
    return response.json()["access_token"]

@pytest.fixture()
def admin_token(client):
    response = client.post("/api/auth/login", json={
        "email": "admin@shopsphere.example.com", "password": "AdminPass123!"
    })
    assert response.status_code == 200
    return response.json()["access_token"]

@pytest.fixture()
def customer_headers(customer_token):
    return {"Authorization": f"Bearer {customer_token}"}

@pytest.fixture()
def admin_headers(admin_token):
    return {"Authorization": f"Bearer {admin_token}"}
