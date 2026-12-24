from openai import (
    APIError,
    APIConnectionError,
    APITimeoutError,
    RateLimitError,
    AuthenticationError,
    PermissionDeniedError,
    NotFoundError,
    BadRequestError,
    InternalServerError
)

from app.core.exceptions import (
    LLMError,
    LLMTimeoutError,
    LLMRateLimitError,
    LLMQuotaExceededError,
    LLMUnavailableError,
    LLMConfigurationError
)


def translate_openai_exception(
    exc: APIError
) -> LLMError:

    if isinstance(exc, APITimeoutError):
        return LLMTimeoutError(
            "The LLM request timed out."
        )

    if isinstance(exc, APIConnectionError):
        return LLMUnavailableError(
            "Unable to connect to the LLM provider."
        )

    if isinstance(exc, RateLimitError):

        if exc.code == "insufficient_quota":
            return LLMQuotaExceededError(
                "The LLM provider quota has been exhausted."
            )

        return LLMRateLimitError(
            "The LLM provider rate limit was exceeded."
        )

    if isinstance(
        exc,
        (
            AuthenticationError,
            PermissionDeniedError,
            NotFoundError,
            BadRequestError
        )
    ):
        return LLMConfigurationError(
            "The LLM provider configuration or request is invalid."
        )

    if isinstance(exc, InternalServerError):
        return LLMUnavailableError(
            "The LLM provider is temporarily unavailable."
        )

    return LLMError(
        "An unexpected LLM provider error occurred."
    )