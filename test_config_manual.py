from app.core.config import get_settings

settings = get_settings()

print("Application:", settings.app_name)
print("Environment:", settings.app_env)
print("Model:", settings.openai_model)
print("Timeout:", settings.llm_timeout_seconds)
print("Retries:", settings.llm_max_retries)
print("API key:", settings.openai_api_key)

print("Cached instance:",
      get_settings() is get_settings())