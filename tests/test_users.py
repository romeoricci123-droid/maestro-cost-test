from fastapi.testclient import TestClient
from main import app

client = TestClient(app)


def test_get_missing_user_returns_404():
    response = client.get("/users/nonexistent")
    assert response.status_code == 404
    assert response.json() == {"error": "User not found"}
