"""STS-TC-UNIT-003 — settings preference state, avatar validation, ownership."""

from __future__ import annotations

from app.adapters.file_storage import LocalFileStorageAdapter
from app.api.dependencies import build_preference_repository, build_user_repository
from app.core.config import Settings
from app.domain.identity import IdentityContext, UserAccount
from app.domain.results import OutcomeStatus
from app.domain.settings import (
    MAX_AVATAR_BYTES,
    AppearanceTheme,
    AvatarRejection,
    InterfaceLocale,
    validate_avatar,
)
from app.services.personal_settings import PersonalSettingsService

# 1×1 PNG
MINIMAL_PNG = bytes.fromhex(
    "89504e470d0a1a0a0000000d49484452000000010000000108060000001f15c489"
    "0000000a49444154789c63000100000500010d0a2db40000000049454e44ae426082"
)


def _actor(account: UserAccount) -> IdentityContext:
    return IdentityContext(
        user_id=account.id,
        email=account.email,
        display_name=account.display_name,
        role=account.role,
    )


def _service(settings: Settings) -> PersonalSettingsService:
    return PersonalSettingsService(
        users=build_user_repository(settings),
        preferences=build_preference_repository(settings),
        files=LocalFileStorageAdapter(settings),
    )


def test_validate_avatar_rejects_empty_oversized_and_unsupported() -> None:
    assert validate_avatar(content_type="image/png", payload=b"") is AvatarRejection.EMPTY
    assert (
        validate_avatar(content_type="image/png", payload=b"x" * (MAX_AVATAR_BYTES + 1))
        is AvatarRejection.TOO_LARGE
    )
    assert (
        validate_avatar(content_type="image/png", payload=b"not-an-image")
        is AvatarRejection.UNSUPPORTED_TYPE
    )
    assert validate_avatar(content_type="image/png", payload=MINIMAL_PNG) is None


def test_save_persists_name_locale_and_theme(
    settings: Settings, user_account: UserAccount
) -> None:
    service = _service(settings)
    actor = _actor(user_account)
    outcome = service.save(
        actor,
        user_account.id,
        display_name="  Viewer Lee  ",
        locale=InterfaceLocale.AR,
        theme=AppearanceTheme.DARK,
    )
    assert outcome.succeeded
    assert outcome.value is not None
    assert outcome.value.display_name == "Viewer Lee"
    assert outcome.value.locale is InterfaceLocale.AR
    assert outcome.value.theme is AppearanceTheme.DARK

    reread = service.read(actor, user_account.id)
    assert reread.succeeded
    assert reread.value is not None
    assert reread.value.locale is InterfaceLocale.AR
    assert reread.value.theme is AppearanceTheme.DARK


def test_blank_display_name_is_a_validation_failure(
    settings: Settings, user_account: UserAccount
) -> None:
    outcome = _service(settings).save(
        _actor(user_account),
        user_account.id,
        display_name="   ",
        locale=InterfaceLocale.EN,
        theme=AppearanceTheme.SYSTEM,
    )
    assert outcome.status is OutcomeStatus.VALIDATION_FAILURE


def test_avatar_upload_and_invalid_avatar(
    settings: Settings, user_account: UserAccount
) -> None:
    service = _service(settings)
    actor = _actor(user_account)
    uploaded = service.replace_avatar(
        actor,
        user_account.id,
        content_type="image/png",
        payload=MINIMAL_PNG,
    )
    assert uploaded.succeeded
    assert uploaded.value is not None
    assert uploaded.value.has_avatar is True
    image = service.read_avatar(actor, user_account.id)
    assert image.succeeded
    assert image.value is not None
    assert image.value[0].startswith(b"\x89PNG")

    rejected = service.replace_avatar(
        actor,
        user_account.id,
        content_type="image/png",
        payload=b"GIF89a-not-allowed",
    )
    assert rejected.status is OutcomeStatus.VALIDATION_FAILURE
    assert rejected.details["avatar"] == AvatarRejection.UNSUPPORTED_TYPE.value


def test_ownership_is_denied_for_another_user(
    settings: Settings, admin_account: UserAccount, user_account: UserAccount
) -> None:
    service = _service(settings)
    actor = _actor(user_account)
    read = service.read(actor, admin_account.id)
    assert read.status is OutcomeStatus.AUTHORIZATION_FAILURE
    assert read.details["reason"] == "ownership_denied"
    saved = service.save(
        actor,
        admin_account.id,
        display_name="Hijack",
        locale=InterfaceLocale.EN,
        theme=AppearanceTheme.LIGHT,
    )
    assert saved.status is OutcomeStatus.AUTHORIZATION_FAILURE
    avatar = service.replace_avatar(
        actor,
        admin_account.id,
        content_type="image/png",
        payload=MINIMAL_PNG,
    )
    assert avatar.status is OutcomeStatus.AUTHORIZATION_FAILURE
    remaining = service.read(_actor(admin_account), admin_account.id)
    assert remaining.succeeded
    assert remaining.value is not None
    assert remaining.value.display_name == "Wei Chen"
