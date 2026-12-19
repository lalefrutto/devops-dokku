from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_health():
    r = client.get("/health")
    assert r.status_code == 200
    assert r.json() == {"status": "ok"}


def test_info():
    r = client.get("/api/info")
    assert r.status_code == 200
    assert r.json()["app"] == "devops-dokku"


def test_index():
    r = client.get("/")
    assert r.status_code == 200
    assert "Hello from Dokku" in r.text
