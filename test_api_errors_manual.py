from types import SimpleNamespace
from unittest.mock import AsyncMock

from fastapi.testclient import TestClient

from app.main import app

from app.api.dependencies import (
    get_incident_analysis_service
)

from app.core.exceptions import (
    LLMError,
    LLMTimeoutError,
    LLMRateLimitError,
    LLMQuotaExceededError,
    LLMUnavailableError,
    LLMConfigurationError,
    LLMInvalidResponseError,
    LLMRefusalError,
    LLMIncompleteResponseError
)


scenarios = [
    (LLMTimeoutError, 504, "LLM_TIMEOUT"),
    (LLMRateLimitError, 503, "LLM_RATE_LIMIT"),
    (LLMQuotaExceededError, 503, "LLM_QUOTA_EXCEEDED"),
    (LLMUnavailableError, 503, "LLM_UNAVAILABLE"),
    (LLMConfigurationError, 500, "LLM_CONFIGURATION_ERROR"),
    (LLMInvalidResponseError, 502, "LLM_INVALID_RESPONSE"),
    (LLMRefusalError, 502, "LLM_REFUSAL"),
    (
        LLMIncompleteResponseError,
        502,
        "LLM_INCOMPLETE_RESPONSE"
    ),
    (LLMError, 500, "LLM_ERROR")
]


def main():

    logs = "ERROR: Synchronization failed."

    original_overrides = app.dependency_overrides.copy()

    try:

        with TestClient(app) as client:

            for exception_class, expected_status, expected_code in scenarios:

                mock_service = SimpleNamespace(
                    analyze=AsyncMock(
                        side_effect=exception_class(
                            "Simulated internal error"
                        )
                    )
                )

                app.dependency_overrides[
                    get_incident_analysis_service
                ] = lambda: mock_service

                response = client.post(
                    "/api/v1/incidents/analyze",
                    json={"logs": logs}
                )

                print("Exception:", exception_class.__name__)
                print("HTTP status:", response.status_code)
                print("Response:", response.json())

                assert response.status_code == expected_status

                assert (
                    response.json()["error"]["code"]
                    == expected_code
                )

                assert (
                    "Simulated internal error"
                    not in response.text
                )

                mock_service.analyze.assert_awaited_once_with(
                    logs
                )

                print("Result: PASSED")
                print("-" * 60)

    finally:

        app.dependency_overrides.clear()

        app.dependency_overrides.update(
            original_overrides
        )

    print("All API error scenarios passed.")


if __name__ == "__main__":
    main()