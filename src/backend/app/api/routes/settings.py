"""Current-user personal settings (`FR-SETTINGS-001`–`007`).

Ownership is the session identity. There is no user-id path parameter; a caller
cannot name another account even by crafting a URL (`FR-SETTINGS-007`).
"""

from __future__ import annotations

from typing import Annotated

from fastapi import APIRouter, Depends, UploadFile
from fastapi.responses import JSONResponse, Response
from pydantic import BaseModel, Field

from app.api.dependencies import get_personal_settings_service
from app.api.errors import error_response
from app.api.security import current_identity
from app.domain.identity import IdentityContext
from app.domain.settings import AppearanceTheme, InterfaceLocale, PersonalSettings
from app.services.personal_settings import PersonalSettingsService

router = APIRouter(tags=["settings"])

Identity = Annotated[IdentityContext, Depends(current_identity)]
Settings = Annotated[PersonalSettingsService, Depends(get_personal_settings_service)]


class SettingsBody(BaseModel):
    display_name: str = Field(min_length=1, max_length=80)
    locale: InterfaceLocale
    theme: AppearanceTheme


def _settings_json(settings: PersonalSettings) -> dict[str, object]:
    return {
        "user_id": settings.user_id,
        "email": settings.email,
        "display_name": settings.display_name,
        "locale": settings.locale.value,
        "theme": settings.theme.value,
        "has_avatar": settings.has_avatar,
        "avatar_content_type": settings.avatar_content_type,
    }


@router.get("/settings")
def read_settings(identity: Identity, service: Settings) -> JSONResponse:
    outcome = service.read(identity, identity.user_id)
    if not outcome.succeeded or outcome.value is None:
        return error_response(outcome)
    return JSONResponse(_settings_json(outcome.value))


@router.put("/settings")
def save_settings(body: SettingsBody, identity: Identity, service: Settings) -> JSONResponse:
    outcome = service.save(
        identity,
        identity.user_id,
        display_name=body.display_name,
        locale=body.locale,
        theme=body.theme,
    )
    if not outcome.succeeded or outcome.value is None:
        return error_response(outcome)
    return JSONResponse(_settings_json(outcome.value))


@router.post("/settings/avatar")
async def upload_avatar(
    identity: Identity,
    service: Settings,
    file: UploadFile,
) -> JSONResponse:
    payload = await file.read()
    outcome = service.replace_avatar(
        identity,
        identity.user_id,
        content_type=file.content_type,
        payload=payload,
    )
    if not outcome.succeeded or outcome.value is None:
        return error_response(outcome)
    return JSONResponse(_settings_json(outcome.value))


@router.get("/settings/avatar")
def read_avatar(identity: Identity, service: Settings) -> Response:
    outcome = service.read_avatar(identity, identity.user_id)
    if not outcome.succeeded or outcome.value is None:
        return error_response(outcome)
    payload, content_type = outcome.value
    return Response(content=payload, media_type=content_type)
