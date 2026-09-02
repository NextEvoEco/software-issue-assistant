from functools import lru_cache

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8", extra="ignore")

    app_name: str = "Software Issue Assistant"
    environment: str = "local"
    jwt_secret: str = Field(min_length=32)
    jwt_expiration_minutes: int = 60
    database_path: str = "software_issue_assistant.db"
    debug_error_routes: bool = False


@lru_cache
def get_settings() -> Settings:
    return Settings()
