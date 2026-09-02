from __future__ import annotations

from dataclasses import dataclass


SUPPORTED_LOCALES = {
    "en-US",
    "zh-TW",
    "zh-CN",
    "ja-JP",
    "ko-KR",
    "fr-FR",
    "es-ES",
    "ru",
    "ar",
}
SUPPORTED_THEMES = {"light", "dark", "system"}
SUPPORTED_AVATAR_MEDIA_TYPES = {"image/png", "image/jpeg", "image/webp"}
MAX_AVATAR_BYTES = 5 * 1024 * 1024


@dataclass(frozen=True)
class AvatarMetadata:
    file_name: str
    media_type: str
    size_bytes: int


@dataclass(frozen=True)
class PersonalSettings:
    user_id: str
    email: str
    display_name: str
    locale: str
    theme: str
    avatar: AvatarMetadata | None = None
