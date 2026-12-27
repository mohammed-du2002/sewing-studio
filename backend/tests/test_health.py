"""Smoke tests for the SS-000 API baseline."""

from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_health_ok() -> None:
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_openapi_documents_health() -> None:
    response = client.get("/openapi.json")

    assert response.status_code == 200
    paths = response.json()["paths"]
    assert "/health" in paths
    assert "get" in paths["/health"]


def test_product_routes_are_not_implemented() -> None:
    response = client.get("/api/v1/measurement-profiles")

    assert response.status_code == 404
