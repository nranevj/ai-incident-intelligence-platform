import asyncio

from fastapi import Request

from app.api.exception_handlers import llm_exception_handler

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


async def main():

    request = Request(
        {
            "type": "http",
            "method": "POST",
            "path": "/api/v1/incidents/analyze",
            "headers": []
        }
    )

    exceptions = [
        LLMTimeoutError("Simulated timeout"),
        LLMRateLimitError("Simulated rate limit"),
        LLMQuotaExceededError("Simulated quota exhaustion"),
        LLMUnavailableError("Simulated connection failure"),
        LLMConfigurationError("Simulated configuration error"),
        LLMInvalidResponseError("Simulated invalid response"),
        LLMRefusalError("Simulated refusal"),
        LLMIncompleteResponseError("Simulated incomplete response"),
        LLMError("Simulated generic error")
    ]

    for exc in exceptions:

        response = await llm_exception_handler(
            request,
            exc
        )

        print("Exception:", type(exc).__name__)
        print("HTTP status:", response.status_code)
        print("Response:", response.body.decode("utf-8"))
        print("-" * 60)


if __name__ == "__main__":
    asyncio.run(main())