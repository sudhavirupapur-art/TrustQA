
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_root_endpoint():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json()["status"] == "running"


def test_health_endpoint():
    response = client.get("/api/v1/health")
    assert response.status_code == 200
    assert response.json()["status"] == "healthy"


def test_invalid_project_id():
    response = client.get("/api/v1/projects/999999")
    assert response.status_code == 404


def test_invalid_requirement_priority():
    response = client.post(
        "/api/v1/projects/1/requirements/",
        json={
            "title": "Test requirement",
            "description": "This is a validation test.",
            "priority": "urgent"
        }
    )
    assert response.status_code == 422
