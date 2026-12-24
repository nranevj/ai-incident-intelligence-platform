from app.core.exceptions import (
    ApplicationError,
    LLMError,
    LLMTimeoutError
)


error = LLMTimeoutError("LLM request timed out.")

print("Exception type:", type(error).__name__)
print("Exception message:", str(error))

print("Is LLMError:", isinstance(error, LLMError))
print("Is ApplicationError:", isinstance(error, ApplicationError))
print("Is Exception:", isinstance(error, Exception))


try:
    raise LLMTimeoutError("Simulated timeout.")

except LLMError as exc:
    print("Caught LLM exception:", exc)