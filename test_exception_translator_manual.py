import httpx

from openai import (
    APITimeoutError,
    APIConnectionError,
    RateLimitError
)

from app.llm.exception_translator import translate_openai_exception


request = httpx.Request(
    "POST",
    "https://api.openai.com/v1/responses"
)

response = httpx.Response(
    status_code=429,
    request=request
)

exceptions = [
    APITimeoutError(request=request),

    APIConnectionError(request=request),

    RateLimitError(
        message="Rate limit exceeded",
        response=response,
        body={"code": "rate_limit_exceeded"}
    ),

    RateLimitError(
        message="Insufficient quota",
        response=response,
        body={"code": "insufficient_quota"}
    )
]


for exc in exceptions:

    translated = translate_openai_exception(exc)

    print(
        f"{type(exc).__name__} "
        f"-> {type(translated).__name__}"
    )