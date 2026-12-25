from fastapi import Request, status
from fastapi.responses import JSONResponse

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

from app.schemas.error import ErrorDetail, ErrorResponse


LLM_ERROR_MAPPING: dict[
    type[LLMError],
    tuple[int, str, str]
] = {
    LLMTimeoutError: (
        status.HTTP_504_GATEWAY_TIMEOUT,
        "LLM_TIMEOUT",
        "The LLM request timed out."
    ),
    LLMRateLimitError: (
        status.HTTP_503_SERVICE_UNAVAILABLE,
        "LLM_RATE_LIMIT",
        "The LLM provider is temporarily rate limited."
    ),
    LLMQuotaExceededError: (
        status.HTTP_503_SERVICE_UNAVAILABLE,
        "LLM_QUOTA_EXCEEDED",
        "The LLM service quota has been exhausted."
    ),
    LLMUnavailableError: (
        status.HTTP_503_SERVICE_UNAVAILABLE,
        "LLM_UNAVAILABLE",
        "The LLM service is currently unavailable."
    ),
    LLMConfigurationError: (
        status.HTTP_500_INTERNAL_SERVER_ERROR,
        "LLM_CONFIGURATION_ERROR",
        "The LLM service is incorrectly configured."
    ),
    LLMRefusalError: (
        status.HTTP_502_BAD_GATEWAY,
        "LLM_REFUSAL",
        "The LLM could not process the request."
    ),
    LLMIncompleteResponseError: (
        status.HTTP_502_BAD_GATEWAY,
        "LLM_INCOMPLETE_RESPONSE",
        "The LLM returned an incomplete response."
    ),
    LLMInvalidResponseError: (
        status.HTTP_502_BAD_GATEWAY,
        "LLM_INVALID_RESPONSE",
        "The LLM returned an unusable response."
    )
}


async def llm_exception_handler(
    request: Request,
    exc: LLMError
) -> JSONResponse:

    status_code, error_code, message = (
        LLM_ERROR_MAPPING.get(
            type(exc),
            (
                status.HTTP_500_INTERNAL_SERVER_ERROR,
                "LLM_ERROR",
                "An unexpected LLM error occurred."
            )
        )
    )

    error_response = ErrorResponse(
        error=ErrorDetail(
            code=error_code,
            message=message
        )
    )

    return JSONResponse(
        status_code=status_code,
        content=error_response.model_dump(mode="json")
    )