import pytest
from app import app


@pytest.fixture
def client():
    app.config["TESTING"] = True
    with app.test_client() as client:
        yield client


def test_home_page(client):
    r = client.get("/")
    assert r.status_code == 200


def test_search_returns_results(client):
    r = client.get("/search?q=nutella")
    assert r.status_code == 200


def test_search_empty_redirects(client):
    r = client.get("/search?q=")
    assert r.status_code in (200, 302)


def test_product_json_valid_barcode(client):
    r = client.get("/product_json/3017620422003")
    assert r.status_code == 200
    data = r.get_json()
    assert data["name"] is not None


def test_product_json_invalid_barcode(client):
    r = client.get("/product_json/0000000000000")
    assert r.status_code == 404


def test_history_page(client):
    r = client.get("/history")
    assert r.status_code == 200


def test_map_page(client):
    r = client.get("/map")
    assert r.status_code == 200


def test_compare_needs_two_products(client):
    r = client.get("/compare?codes=")
    assert r.status_code == 200
    assert b"least 2" in r.data
