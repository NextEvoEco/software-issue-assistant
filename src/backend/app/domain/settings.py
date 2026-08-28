"""Personal settings records and avatar validation (`FR-SETTINGS-001`–`007`)."""

from __future__ import annotations

from dataclasses import dataclass
from enum import StrEnum


class InterfaceLocale(StrEnum):
    EN = "en"
    ZH_TW = "zh-TW"
    ZH_CN = "zh-CN"
    JA = "ja"
    KO = "ko"
    FR = "fr"
    ES = "es"
    RU = "ru"
    AR = "ar"


class AppearanceTheme(StrEnum):
    LIGHT = "light"
    DARK = "dark"
    SYSTEM = "system"


class AvatarRejection(StrEnum):
    EMPTY = "empty"
    TOO_LARGE = "too_large"
    UNSUPPORTED_TYPE = "unsupported_type"


MAX_AVATAR_BYTES = 5 * 1024 * 1024
MAX_DISPLAY_NAME_LENGTH = 80
ALLOWED_AVATAR_TYPES = frozenset({"image/jpeg", "image/png", "image/webp"})

_JPEG_MAGIC = b"\xff\xd8"
_PNG_MAGIC = b"\x89PNG\r\n\x1a\n"
_WEBP_RIFF = b"RIFF"
_WEBP_TAG = b"WEBP"


@dataclass(frozen=True, slots=True)
class PersonalSettings:
    user_id: str
    email: str
    display_name: str
    locale: InterfaceLocale
    theme: AppearanceTheme
    has_avatar: bool
    avatar_content_type: str | None = None


@dataclass(frozen=True, slots=True)
class StoredPreferences:
    locale: InterfaceLocale = InterfaceLocale.EN
    theme: AppearanceTheme = AppearanceTheme.SYSTEM
    avatar_key: str | None = None
    avatar_content_type: str | None = None


def normalize_avatar_type(content_type: str | None) -> str | None:
    if content_type is None:
        return None
    lowered = content_type.split(";")[0].strip().lower()
    if lowered == "image/jpg":
        return "image/jpeg"
    return lowered or None


def sniff_avatar_type(payload: bytes) -> str | None:
    if payload.startswith(_JPEG_MAGIC):
        return "image/jpeg"
    if payload.startswith(_PNG_MAGIC):
        return "image/png"
    if payload.startswith(_WEBP_RIFF) and _WEBP_TAG in payload[8:16]:
        return "image/webp"
    return None


def validate_avatar(*, content_type: str | None, payload: bytes) -> AvatarRejection | None:
    if not payload:
        return AvatarRejection.EMPTY
    if len(payload) > MAX_AVATAR_BYTES:
        return AvatarRejection.TOO_LARGE
    sniffed = sniff_avatar_type(payload)
    declared = normalize_avatar_type(content_type)
    if sniffed is None or sniffed not in ALLOWED_AVATAR_TYPES:
        return AvatarRejection.UNSUPPORTED_TYPE
    if declared is not None and declared != sniffed:
        return AvatarRejection.UNSUPPORTED_TYPE
    return None
