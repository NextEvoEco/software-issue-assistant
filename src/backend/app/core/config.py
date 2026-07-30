"""Application settings loaded from environment variables."""

from functools import lru_cache
from typing import List

from pydantic import Field, field_validator
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Central configuration for authentication and application runtime."""

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
        extra="ignore",
    )

    # Application
    app_name: str = "Software Issue Assistant"
    app_env: str = "development"
    debug: bool = True
    api_v1_prefix: str = "/api"

    # Database
    database_url: str = "sqlite+aiosqlite:///./app.db"

    # JWT Authentication
    jwt_secret_key: str = Field(
        ...,
        min_length=32,
        description="JWT signing secret; must be at least 32 characters",
    )
    jwt_algorithm: str = "HS256"
    access_token_expire_minutes: int = 15
    refresh_token_expire_days: int = 7

    # Password Policy
    password_min_length: int = 12
    password_bcrypt_rounds: int = 12
    password_history_count: int = 5

    # Login Lockout
    login_max_attempts: int = 5
    login_lockout_minutes: int = 15

    # Cookie / CSRF
    cookie_secure: bool = False
    cookie_samesite: str = "strict"
    refresh_token_cookie_name: str = "refresh_token"

    # CORS
    cors_origins: str = "http://localhost:3000,http://localhost:5173"

    # Rate Limiting
    login_rate_limit: str = "5/15minutes"
    password_reset_rate_limit: str = "3/hour"
    general_rate_limit: str = "100/minute"

    # HTTPS
    force_https: bool = False

    # File uploads
    upload_dir: str = "./uploads"

    @field_validator("jwt_secret_key")
    @classmethod
    def validate_jwt_secret(cls, value: str) -> str:
        if value.startswith("change-me"):
            # Allow the example value in development so .env.example works locally.
            # Production deployments must replace it.
            return value
        if len(value) < 32:
            raise ValueError("JWT_SECRET_KEY must be at least 32 characters")
        return value

    @field_validator("cookie_samesite")
    @classmethod
    def validate_samesite(cls, value: str) -> str:
        normalized = value.lower()
        if normalized not in {"strict", "lax", "none"}:
            raise ValueError("COOKIE_SAMESITE must be one of: strict, lax, none")
        return normalized

    @property
    def cors_origin_list(self) -> List[str]:
        return [origin.strip() for origin in self.cors_origins.split(",") if origin.strip()]

    @property
    def is_development(self) -> bool:
        return self.app_env.lower() in {"development", "dev", "local", "test"}


@lru_cache
def get_settings() -> Settings:
    """Return a cached Settings instance."""
    return Settings()
