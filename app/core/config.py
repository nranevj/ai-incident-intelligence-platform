from functools import lru_cache
from typing import Literal

from pydantic import Field, SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):

    app_name: str = "AI Incident Intelligence Platform"

    app_env: Literal[
        "development",
        "testing",
        "production"
    ] = "development"

    openai_api_key: SecretStr

    openai_model: str = Field(min_length=1)

    llm_timeout_seconds: float = Field(
        default=30,
        gt=0
    )

    llm_max_retries: int = Field(
        default=2,
        ge=0,
        le=5
    )

    log_level: Literal[
        "DEBUG",
        "INFO",
        "WARNING",
        "ERROR",
        "CRITICAL"
    ] = "INFO"

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
        extra="ignore"
    )


@lru_cache
def get_settings() -> Settings:
    return Settings()