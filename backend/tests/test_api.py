from fastapi.testclient import TestClient

from main import app

client = TestClient(app)

VALID_LOG = {
    "timestamp": "2026-11-27T08:15:32Z",
    "severity": "ERROR",
    "service": "payment-service",
    "message": "timeout after 30s",
    "exception_type": "DatabaseConnectionError",
}


def test_health_returns_ok():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_ingest_accepts_valid_log():
    response = client.post("/api/v1/logs/ingest", json=VALID_LOG)
    assert response.status_code == 202
    assert response.json()["received"]["service"] == "payment-service"


def test_ingest_rejects_invalid_severity():
    bad_log = {**VALID_LOG, "severity": "LOUD"}
    response = client.post("/api/v1/logs/ingest", json=bad_log)
    assert response.status_code == 422


def test_ingest_rejects_empty_service():
    bad_log = {**VALID_LOG, "service": ""}
    response = client.post("/api/v1/logs/ingest", json=bad_log)
    assert response.status_code == 422