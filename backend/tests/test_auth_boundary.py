from __future__ import annotations

import pytest
from fastapi.testclient import TestClient

from backend.api.config import settings
from backend.api.main import app


def test_production_extraction_requires_api_key() -> None:
    original_environment = settings.environment
    original_api_key = settings.api_key
    object.__setattr__(settings, "environment", "production")
    object.__setattr__(settings, "api_key", "test-secret")
    try:
        response = TestClient(app).post(
            "/api/v1/extract",
            files={"file": ("sample.txt", b"CHANGE ORDER CO-1\nProject: Test", "text/plain")},
        )
        assert response.status_code == 401
    finally:
        object.__setattr__(settings, "environment", original_environment)
        object.__setattr__(settings, "api_key", original_api_key)


def test_production_settings_reject_short_api_key() -> None:
    original_environment = settings.environment
    original_api_key = settings.api_key
    object.__setattr__(settings, "environment", "production")
    object.__setattr__(settings, "api_key", "short")
    try:
        with pytest.raises(RuntimeError, match="unique value"):
            settings.validate_runtime_security()
    finally:
        object.__setattr__(settings, "environment", original_environment)
        object.__setattr__(settings, "api_key", original_api_key)
