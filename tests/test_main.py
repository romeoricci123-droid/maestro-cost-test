from fastapi.testclient import TestClient
from main import app

client = TestClient(app)


def test_create_user_valid():
    response = client.post("/users", json={"id": "u1", "name": "Alice", "email": "alice@example.com", "age": 30})
    assert response.status_code == 200
    assert response.json() == {"status": "created", "id": "u1"}


def test_create_order_valid():
    response = client.post("/orders", json={"order_id": "o1", "user_id": "u1", "amount": 99.99, "items": ["book", "pen"]})
    assert response.status_code == 200
    assert response.json() == {"status": "created", "id": "o1"}


def test_create_user_missing_field():
    response = client.post("/users", json={"id": "u2", "name": "Bob", "email": "bob@example.com"})
    assert response.status_code == 422
    assert "detail" in response.json()


def test_create_user_wrong_type():
    response = client.post("/users", json={"id": "u3", "name": "Carol", "email": "carol@example.com", "age": "not-an-int"})
    assert response.status_code == 422
    assert "detail" in response.json()


def test_create_order_missing_field():
    response = client.post("/orders", json={"order_id": "o2", "user_id": "u1", "amount": 10.0})
    assert response.status_code == 422
    assert "detail" in response.json()


def test_create_order_wrong_type():
    response = client.post("/orders", json={"order_id": "o3", "user_id": "u1", "amount": "not-a-number", "items": ["x"]})
    assert response.status_code == 422
    assert "detail" in response.json()
