"""Current-user profile and preference lifecycle (`SDS-CMP-004`, `DC-SETTINGS-001`)."""

from __future__ import annotations

from dataclasses import replace

from app.adapters.contracts import FileStorage
from app.domain.identity import IdentityContext
from app.domain.results import Outcome, OutcomeStatus
from app.domain.settings import (
    MAX_DISPLAY_NAME_LENGTH,
    AppearanceTheme,
    InterfaceLocale,
    PersonalSettings,
    sniff_avatar_type,
    validate_avatar,
)
from app.persistence.preference_repository import SqlitePreferenceRepository
from app.persistence.user_repository import SqliteUserRepository


class PersonalSettingsService:
    def __init__(
        self,
        *,
        users: SqliteUserRepository,
        preferences: SqlitePreferenceRepository,
        files: FileStorage,
    ) -> None:
        self._users = users
        self._preferences = preferences
        self._files = files

    def read(self, actor: IdentityContext, subject_id: str) -> Outcome[PersonalSettings]:
        denied = self._deny_if_foreign(actor, subject_id)
        if denied is not None:
            return denied
        return self._load(subject_id)

    def save(
        self,
        actor: IdentityContext,
        subject_id: str,
        *,
        display_name: str,
        locale: InterfaceLocale,
        theme: AppearanceTheme,
    ) -> Outcome[PersonalSettings]:
        denied = self._deny_if_foreign(actor, subject_id)
        if denied is not None:
            return denied
        trimmed = display_name.strip()
        if not trimmed or len(trimmed) > MAX_DISPLAY_NAME_LENGTH:
            return Outcome.failure(
                OutcomeStatus.VALIDATION_FAILURE,
                "Display name is required and must be 80 characters or fewer.",
                {"field": "display_name"},
            )
        account = self._users.find_by_id(subject_id)
        if account is None:
            return Outcome.failure(OutcomeStatus.NO_RESULTS, "account not found")
        self._users.save_account(replace(account, display_name=trimmed))
        current = self._preferences.get(subject_id)
        self._preferences.save(
            subject_id,
            replace(current, locale=locale, theme=theme),
        )
        return self._load(subject_id)

    def replace_avatar(
        self,
        actor: IdentityContext,
        subject_id: str,
        *,
        content_type: str | None,
        payload: bytes,
    ) -> Outcome[PersonalSettings]:
        denied = self._deny_if_foreign(actor, subject_id)
        if denied is not None:
            return denied
        rejection = validate_avatar(content_type=content_type, payload=payload)
        if rejection is not None:
            return Outcome.failure(
                OutcomeStatus.VALIDATION_FAILURE,
                "This image is not a supported JPEG, PNG, or WebP under 5 MB.",
                {"avatar": rejection.value},
            )
        detected = sniff_avatar_type(payload)
        key = f"avatars/{subject_id}"
        self._files.write(key, payload)
        current = self._preferences.get(subject_id)
        self._preferences.save(
            subject_id,
            replace(
                current,
                avatar_key=key,
                avatar_content_type=detected,
            ),
        )
        return self._load(subject_id)

    def read_avatar(
        self, actor: IdentityContext, subject_id: str
    ) -> Outcome[tuple[bytes, str]]:
        if actor.user_id != subject_id:
            return Outcome.failure(
                OutcomeStatus.AUTHORIZATION_FAILURE,
                "You can only view or change your own settings.",
                {"reason": "ownership_denied"},
            )
        stored = self._preferences.get(subject_id)
        if stored.avatar_key is None or not self._files.exists(stored.avatar_key):
            return Outcome.failure(OutcomeStatus.NO_RESULTS, "no avatar")
        payload = self._files.read(stored.avatar_key)
        return Outcome.success((payload, stored.avatar_content_type or "application/octet-stream"))

    def _load(self, user_id: str) -> Outcome[PersonalSettings]:
        account = self._users.find_by_id(user_id)
        if account is None:
            return Outcome.failure(OutcomeStatus.NO_RESULTS, "account not found")
        stored = self._preferences.get(user_id)
        has_avatar = bool(stored.avatar_key) and self._files.exists(stored.avatar_key or "")
        return Outcome.success(
            PersonalSettings(
                user_id=account.id,
                email=account.email,
                display_name=account.display_name,
                locale=stored.locale,
                theme=stored.theme,
                has_avatar=has_avatar,
                avatar_content_type=stored.avatar_content_type if has_avatar else None,
            )
        )

    def _deny_if_foreign(
        self, actor: IdentityContext, subject_id: str
    ) -> Outcome[PersonalSettings] | None:
        if actor.user_id == subject_id:
            return None
        return Outcome.failure(
            OutcomeStatus.AUTHORIZATION_FAILURE,
            "You can only view or change your own settings.",
            {"reason": "ownership_denied"},
        )
