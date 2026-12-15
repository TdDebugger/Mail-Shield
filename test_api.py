from fastapi.testclient import TestClient
from api import app

client = TestClient(app)


def test_health():
    res = client.get("/health")
    assert res.status_code == 200
    assert res.json()["status"] == "ok"


def test_phishing_email_flagged():
    res = client.post(
        "/predict",
        json={"text": "URGENT: Your bank account is suspended. Verify at http://bit.ly/3xFake"},
    )
    assert res.status_code == 200
    data = res.json()
    assert data["label"] == "Spam/Phishing"
    assert data["risk_score"] >= 50
    assert len(data["flags"]) >= 1


def test_safe_email_passed():
    res = client.post(
        "/predict",
        json={"text": "Hi team, tomorrow's lecture notes and assignment schedule are attached."},
    )
    assert res.status_code == 200
    data = res.json()
    assert data["label"] == "Safe"
    assert data["risk_score"] < 50
