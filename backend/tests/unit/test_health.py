from fastapi.testclient import TestClient


def test_liveness(app):
    with TestClient(app) as client:
        response = client.get("/health/live")

    assert response.status_code == 200
    assert response.json()["status"] == "alive"


def test_status_endpoint(app):
    with TestClient(app) as client:
        response = client.get("/api/v1/status")

    assert response.status_code == 200
    assert response.json()["name"] == "Enterprise AI Assistant"
    assert response.json()["version"] == "0.1.0"
