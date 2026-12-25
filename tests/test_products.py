def test_product_catalog_returns_seed_data(client):
    response = client.get("/api/products")
    assert response.status_code == 200
    assert response.json()["count"] == 5

def test_search_products_by_name(client):
    response = client.get("/api/products", params={"search": "keyboard"})
    assert response.status_code == 200
    assert response.json()["count"] == 1
    assert response.json()["items"][0]["name"] == "Mechanical Keyboard"

def test_filter_products_by_category(client):
    response = client.get("/api/products", params={"category": "Accessories"})
    assert response.status_code == 200
    assert all(p["category"] == "Accessories" for p in response.json()["items"])

def test_filter_by_price_range(client):
    response = client.get("/api/products", params={"min_price": 1000, "max_price": 3000})
    assert response.status_code == 200
    assert all(1000 <= p["price"] <= 3000 for p in response.json()["items"])

def test_sort_products_by_price_ascending(client):
    response = client.get("/api/products", params={"sort": "price_asc"})
    prices = [p["price"] for p in response.json()["items"]]
    assert prices == sorted(prices)

def test_invalid_sort_is_rejected(client):
    assert client.get("/api/products", params={"sort": "random"}).status_code == 400

def test_out_of_stock_product_is_visible(client):
    product = client.get("/api/products/4")
    assert product.status_code == 200
    assert product.json()["stock"] == 0

def test_unknown_product_returns_404(client):
    assert client.get("/api/products/9999").status_code == 404
