"""
core/config.py — App-wide settings.

Think of this like a single place for constants and environment variables.
Other files import `settings` instead of reading os.getenv everywhere.
"""

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_title: str = "PlannitKenya Backend"
    api_version: str = "v1"
    database_url: str = "sqlite:///./plannit.db"

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )


settings = Settings()
