from fastapi.testclient import TestClient
from main import app

client = TestClient(app)


def test_get_missing_order_returns_404():
    response = client.get("/orders/nonexistent")
    assert response.status_code == 404
    assert response.json() == {"error": "Order not found"}
