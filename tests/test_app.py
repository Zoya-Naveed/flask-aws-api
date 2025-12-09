import json
import pytest
from app import app

@pytest.fixture
def client():
    app.config["TESTING"] = True
    with app.test_client() as c:
        yield c

def test_health(client):
    r = client.get("/health")
    assert r.status_code == 200
    assert r.get_json() == {"status": "ok"}

def test_list_items(client):
    r = client.get("/items")
    assert r.status_code == 200
    items = r.get_json()
    assert isinstance(items, list)
    assert all("id" in i for i in items)

def test_create_and_get_item(client):
    payload = {"name": "Gamma", "value": 300}
    r = client.post("/items", json=payload)
    assert r.status_code == 201
    created = r.get_json()
    assert created["name"] == "Gamma"
    assert "id" in created

    get_r = client.get(f"/items/{created['id']}")
    assert get_r.status_code == 200
    assert get_r.get_json()["name"] == "Gamma"

def test_create_bad_payload(client):
    r = client.post("/items", json={"name": "NoValue"})
    assert r.status_code == 400
