from __future__ import annotations

from fastapi import APIRouter, Header
from pydantic import BaseModel, Field

from app.core.errors import AppError
from app.core.responses import success_response
from auth.authz import AuthorizationDeniedError, forbidden_details
from auth.router import _extract_bearer_token
from auth.service import AuthenticationService, InvalidCredentialsError
from settings.models import AvatarMetadata
from settings.service import PersonalSettingsService, PersonalSettingsValidationError


class AvatarPayload(BaseModel):
    file_name: str
    media_type: str
    size_bytes: int


class PersonalSettingsPayload(BaseModel):
    display_name: str = Field(min_length=1)
    locale: str
    theme: str
    avatar: AvatarPayload | None = None


def create_personal_settings_router(
    auth_service: AuthenticationService,
    settings_service: PersonalSettingsService,
) -> APIRouter:
    router = APIRouter(prefix="/api/settings", tags=["settings"])

    @router.get("/me")
    async def get_me(authorization: str = Header(default="")):
        requester = _session_user(auth_service, authorization)
        settings = settings_service.get_settings(requester, requester.user_id)
        return success_response(_encode_response(settings))

    @router.put("/me")
    async def update_me(payload: PersonalSettingsPayload, authorization: str = Header(default="")):
        requester = _session_user(auth_service, authorization)
        try:
            settings = settings_service.update_settings(
                requester,
                requester.user_id,
                display_name=payload.display_name,
                locale=payload.locale,
                theme=payload.theme,
                avatar=AvatarMetadata(**payload.avatar.model_dump()) if payload.avatar else None,
            )
        except PersonalSettingsValidationError as exc:
            raise AppError("validation_failed", str(exc)) from exc
        return success_response(_encode_response(settings))

    @router.get("/users/{owner_user_id}", include_in_schema=False)
    async def get_user_settings(owner_user_id: str, authorization: str = Header(default="")):
        requester = _session_user(auth_service, authorization)
        try:
            settings = settings_service.get_settings(requester, owner_user_id)
        except AuthorizationDeniedError as exc:
            raise AppError(
                "authorization_failed",
                str(exc),
                details=forbidden_details(
                    required_role=None,
                    current_role=exc.current_role,
                    return_path="/settings",
                )
                | {"owner_user_id": exc.owner_user_id},
            ) from exc
        return success_response(_encode_response(settings))

    return router


def _session_user(auth_service: AuthenticationService, authorization: str):
    token = _extract_bearer_token(authorization)
    try:
        return auth_service.validate_session(token)
    except (InvalidCredentialsError, ValueError) as exc:
        raise AppError("authentication_failed", "Invalid or expired session.") from exc


def _encode_response(settings) -> dict:
    return {
        "user_id": settings.user_id,
        "email": settings.email,
        "display_name": settings.display_name,
        "locale": settings.locale,
        "theme": settings.theme,
        "avatar": settings.avatar.__dict__ if settings.avatar else None,
    }
