# tests/test_core.py
"""
Unit and endpoint tests for core configuration, security, exceptions, and API status.
"""
from fastapi.testclient import TestClient
from app.core.config import settings
from app.core.exceptions import (
    CareFlowException,
    ResourceNotFoundError,
    ValidationFailedError,
    BusinessRuleViolationError,
)
from app.core.security import get_password_hash, verify_password, create_access_token


def test_settings_defaults():
    """Verify core settings defaults load cleanly."""
    assert settings.PROJECT_NAME == "CareFlow Healthcare System"
    assert settings.API_V1_STR == "/api/v1"


def test_password_hash_and_verify():
    """Verify bcrypt hashing and password verification round-trip."""
    hashed = get_password_hash("CareFlowSecure!23")
    assert hashed != "CareFlowSecure!23"
    assert verify_password("CareFlowSecure!23", hashed) is True
    assert verify_password("wrong-password", hashed) is False


def test_create_access_token():
    """Verify JWT access token generation returns a non-empty string."""
    token = create_access_token(subject="user-42")
    assert isinstance(token, str)
    assert len(token) > 20


def test_custom_exceptions_status_codes():
    """Verify custom CareFlow exception classes carry expected HTTP status codes."""
    assert CareFlowException("bad request").status_code == 400
    assert ResourceNotFoundError("Patient", "1").status_code == 404
    assert ValidationFailedError("invalid").status_code == 422
    assert BusinessRuleViolationError("conflict").status_code == 409


def test_api_status_endpoint(client: TestClient):
    """Verify /api/status returns healthy operational metadata."""
    response = client.get("/api/status")
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "Running"
    assert data["health"] == "Healthy"
    assert data["active_modules_count"] == 23
