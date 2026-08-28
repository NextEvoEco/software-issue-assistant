"""Configuration boundary.

Every secret and infrastructure location is read here and nowhere else, so that no
feature module ever holds a hardcoded credential (``docs/specs/cas.md`` ``CAS-MOD-004``,
``CAS-INT-002``, ``CAS-INT-003``).
"""

from __future__ import annotations

from functools import lru_cache
from pathlib import Path

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict

_DEFAULT_DATA_DIR = Path("var")


class Settings(BaseSettings):
    """Runtime configuration for the self-hosted, local-first deployment."""

    model_config = SettingsConfigDict(
        env_prefix="SIA_",
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )

    app_name: str = "Software Issue Assistant"
    data_dir: Path = _DEFAULT_DATA_DIR

    sqlite_filename: str = "software-issue-assistant.sqlite3"
    file_storage_dirname: str = "files"
    vector_store_dirname: str = "chroma"

    # Sessions are JWTs, so this secret is the only thing standing between a forged
    # token and an admin session. A deployment must override it.
    session_secret: str = Field(default="change-me-in-production", repr=False)
    session_ttl_minutes: int = 480

    # Failed-login protection (FR-AUTH-011). The design reference in
    # docs/design/account_locked.html shows 5 attempts and a 15-minute lock.
    max_failed_login_attempts: int = 5
    account_lock_minutes: int = 15

    openai_api_key: str | None = Field(default=None, repr=False)
    openai_base_url: str | None = None

    smtp_host: str | None = None
    smtp_port: int = 587
    smtp_username: str | None = None
    smtp_password: str | None = Field(default=None, repr=False)
    smtp_use_tls: bool = True

    @property
    def sqlite_path(self) -> Path:
        return self.data_dir / self.sqlite_filename

    @property
    def file_storage_path(self) -> Path:
        return self.data_dir / self.file_storage_dirname

    @property
    def vector_store_path(self) -> Path:
        return self.data_dir / self.vector_store_dirname

    @property
    def openai_configured(self) -> bool:
        return bool(self.openai_api_key)

    @property
    def smtp_configured(self) -> bool:
        return bool(self.smtp_host)


@lru_cache(maxsize=1)
def get_settings() -> Settings:
    return Settings()
