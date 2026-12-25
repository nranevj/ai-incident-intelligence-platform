class ApplicationError(Exception):
    """Base exception for application-level errors."""


class LLMError(ApplicationError):
    """Base exception for LLM-related errors."""


class LLMRateLimitError(LLMError):
    """The LLM provider is temporarily rate limiting requests."""


class LLMQuotaExceededError(LLMError):
    """The LLM provider quota has been exhausted."""


class LLMTimeoutError(LLMError):
    """The LLM request exceeded its configured timeout."""


class LLMUnavailableError(LLMError):
    """The LLM provider is temporarily unavailable."""


class LLMConfigurationError(LLMError):
    """The LLM provider configuration or credentials are invalid."""


class LLMInvalidResponseError(LLMError):
    """The LLM returned an unusable response."""


class LLMRefusalError(LLMInvalidResponseError):
    """The LLM refused to process the request."""


class LLMIncompleteResponseError(LLMInvalidResponseError):
    """The LLM did not complete the requested response."""