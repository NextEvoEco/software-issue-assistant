from __future__ import annotations

from app.persistence import SQLiteRepository
from auth.authz import assert_current_user
from auth.models import AuthenticatedUser
from settings.models import (
    MAX_AVATAR_BYTES,
    SUPPORTED_AVATAR_MEDIA_TYPES,
    SUPPORTED_LOCALES,
    SUPPORTED_THEMES,
    AvatarMetadata,
    PersonalSettings,
)


SETTINGS_COLLECTION = "personal_settings"


class PersonalSettingsValidationError(ValueError):
    pass


class PersonalSettingsService:
    def __init__(self, repository: SQLiteRepository) -> None:
        self.repository = repository

    def get_settings(self, requester: AuthenticatedUser, owner_user_id: str) -> PersonalSettings:
        assert_current_user(requester, owner_user_id)
        record = self.repository.get(SETTINGS_COLLECTION, owner_user_id)
        if record is None:
            return PersonalSettings(
                user_id=requester.user_id,
                email=requester.email,
                display_name=requester.email.split("@")[0],
                locale="en-US",
                theme="light",
            )
        return _decode_settings(record.payload)

    def update_settings(
        self,
        requester: AuthenticatedUser,
        owner_user_id: str,
        *,
        display_name: str,
        locale: str,
        theme: str,
        avatar: AvatarMetadata | None,
    ) -> PersonalSettings:
        assert_current_user(requester, owner_user_id)
        normalized_display_name = display_name.strip()
        if not normalized_display_name:
            raise PersonalSettingsValidationError("Display name is required.")
        if locale not in SUPPORTED_LOCALES:
            raise PersonalSettingsValidationError("Unsupported language.")
        if theme not in SUPPORTED_THEMES:
            raise PersonalSettingsValidationError("Unsupported theme.")
        if avatar is not None:
            validate_avatar(avatar)

        settings = PersonalSettings(
            user_id=requester.user_id,
            email=requester.email,
            display_name=normalized_display_name,
            locale=locale,
            theme=theme,
            avatar=avatar,
        )
        self.repository.upsert(SETTINGS_COLLECTION, owner_user_id, _encode_settings(settings))
        return settings


def validate_avatar(avatar: AvatarMetadata) -> None:
    if avatar.media_type not in SUPPORTED_AVATAR_MEDIA_TYPES:
        raise PersonalSettingsValidationError("Unsupported avatar format.")
    if avatar.size_bytes > MAX_AVATAR_BYTES:
        raise PersonalSettingsValidationError("Avatar file is too large.")
    if avatar.size_bytes <= 0:
        raise PersonalSettingsValidationError("Avatar file is empty.")


def _encode_settings(settings: PersonalSettings) -> dict:
    return {
        "user_id": settings.user_id,
        "email": settings.email,
        "display_name": settings.display_name,
        "locale": settings.locale,
        "theme": settings.theme,
        "avatar": settings.avatar.__dict__ if settings.avatar else None,
    }


def _decode_settings(payload: dict) -> PersonalSettings:
    avatar = payload.get("avatar")
    return PersonalSettings(
        user_id=payload["user_id"],
        email=payload["email"],
        display_name=payload["display_name"],
        locale=payload["locale"],
        theme=payload["theme"],
        avatar=AvatarMetadata(**avatar) if avatar else None,
    )
