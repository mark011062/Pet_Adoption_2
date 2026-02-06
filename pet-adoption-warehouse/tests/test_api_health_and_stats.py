# tests/test_api_health_and_stats.py
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_health_endpoint():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_stats_endpoint_structure():
    response = client.get("/stats/")
    assert response.status_code == 200
    data = response.json()
    assert "row_counts" in data
    assert "data_quality" in data
    assert "animals" in data["row_counts"]
    assert "shelters" in data["row_counts"]
