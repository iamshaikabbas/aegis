from fastapi.testclient import TestClient

from apps.api.app.api import app


def test_root_and_health_endpoints():
    with TestClient(app) as client:
        root = client.get("/")
        health = client.get("/health")

        assert root.status_code == 200
        assert root.json()["status"] == "running"
        assert health.status_code == 200
        assert health.json()["status"] == "healthy"


def test_models_endpoint_lists_default_provider():
    with TestClient(app) as client:
        response = client.get("/api/v1/models")

        assert response.status_code == 200
        body = response.json()
        assert body["default"] == "ollama"
        assert "ollama" in body["providers"]
