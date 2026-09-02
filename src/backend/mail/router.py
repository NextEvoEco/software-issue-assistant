from __future__ import annotations

from fastapi import APIRouter, Header
from pydantic import BaseModel, EmailStr

from app.core.errors import AppError
from app.core.responses import success_response
from auth.authz import AuthorizationDeniedError, forbidden_details
from auth.authz.router import _session_user
from auth.service import AuthenticationService
from mail.models import SmtpEncryption, SmtpSettings
from mail.service import MailService


class SmtpSettingsPayload(BaseModel):
    host: str
    port: int
    username: str = ""
    password: str = ""
    encryption: SmtpEncryption
    sender_display_name: str
    sender_email: EmailStr


class SmtpTestPayload(BaseModel):
    recipient: EmailStr


def create_mail_router(auth_service: AuthenticationService, mail_service: MailService) -> APIRouter:
    router = APIRouter(prefix="/api/admin/smtp", tags=["smtp"])

    @router.get("/settings")
    async def get_settings(authorization: str = Header(default="")):
        requester = _session_user(auth_service, authorization)
        try:
            settings = mail_service.get_settings(requester)
        except AuthorizationDeniedError as exc:
            raise _authorization_app_error(exc) from exc
        return success_response({"settings": settings.__dict__ if settings else None})

    @router.put("/settings")
    async def save_settings(payload: SmtpSettingsPayload, authorization: str = Header(default="")):
        requester = _session_user(auth_service, authorization)
        try:
            settings = mail_service.save_settings(
                requester,
                SmtpSettings(
                    host=payload.host,
                    port=payload.port,
                    username=payload.username,
                    password=payload.password,
                    encryption=payload.encryption,
                    sender_display_name=payload.sender_display_name,
                    sender_email=str(payload.sender_email),
                ),
            )
        except AuthorizationDeniedError as exc:
            raise _authorization_app_error(exc) from exc
        except ValueError as exc:
            raise AppError("validation_failed", str(exc)) from exc
        return success_response({"settings": settings.__dict__})

    @router.post("/test")
    async def test_connection(payload: SmtpTestPayload, authorization: str = Header(default="")):
        requester = _session_user(auth_service, authorization)
        try:
            result = mail_service.test_connection(requester, str(payload.recipient))
        except AuthorizationDeniedError as exc:
            raise _authorization_app_error(exc) from exc
        except ValueError as exc:
            raise AppError("validation_failed", str(exc)) from exc
        return success_response(result.__dict__)

    return router


def _authorization_app_error(exc: AuthorizationDeniedError) -> AppError:
    return AppError(
        "authorization_failed",
        str(exc),
        details=forbidden_details(
            required_role=exc.required_role,
            current_role=exc.current_role,
            return_path="/",
        ),
    )
