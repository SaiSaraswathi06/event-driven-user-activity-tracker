from fastapi.testclient import TestClient
from producer.app import app

client = TestClient(app)

def test_create_event():
    response = client.post(
        "/events",
        json={
            "user_id": "1",
            "event_type": "login",
            "timestamp": "2025-01-01T10:00:00",
            "metadata": {"device": "mobile"}
        }
    )
    assert response.status_code == 200
