from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"

def test_chat_returns_companion_reply():
    response = client.post("/v1/chat", json={
        "user_id": "local-test",
        "message": "Hey",
        "companion_name": "Ari"
    })
    assert response.status_code == 200
    assert response.json()["companion_name"] == "Ari"
    assert "starter mode" in response.json()["message"]

def test_phone_action_is_proposed_not_executed():
    response = client.post("/v1/chat", json={
        "user_id": "local-test",
        "message": "Open WhatsApp"
    })
    body = response.json()
    assert body["action_proposal"]["requires_confirmation"] is True
