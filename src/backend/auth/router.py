from __future__ import annotations

from typing import Protocol

from fastapi import APIRouter, Header, Request
from fastapi.responses import JSONResponse
from pydantic import BaseModel, EmailStr

from app.core.errors import AppError
from app.core.responses import success_response
from auth.service import (
    AccountLockedError,
    AuthenticationService,
    InactiveAccountError,
    InvalidCredentialsError,
)


class LoginRequest(BaseModel):
    email: EmailStr
    password: str


class AuditRecorder(Protocol):
    def record_event(
        self,
        *,
        operation: str,
        result: str,
        ip_address: str,
        user_id: str | None = None,
        user_email: str | None = None,
    ):
        pass


def create_auth_router(
    auth_service: AuthenticationService,
    audit_recorder: AuditRecorder | None = None,
) -> APIRouter:
    router = APIRouter(prefix="/api/auth", tags=["auth"])

    @router.post("/login")
    async def login(payload: LoginRequest, request: Request):
        ip_address = request.client.host if request.client else "unknown"
        try:
            user, token = auth_service.authenticate(payload.email, payload.password)
        except AccountLockedError as exc:
            _record_login_event(audit_recorder, payload.email, "locked", ip_address)
            return JSONResponse(
                status_code=423,
                content=success_response({"state": "locked", "locked": exc.payload}),
            )
        except InactiveAccountError as exc:
            _record_login_event(audit_recorder, payload.email, "inactive", ip_address)
            raise AppError("authentication_failed", str(exc)) from exc
        except InvalidCredentialsError as exc:
            _record_login_event(audit_recorder, payload.email, "failure", ip_address)
            raise AppError("authentication_failed", str(exc)) from exc

        _record_login_event(
            audit_recorder,
            user.email,
            "success",
            ip_address,
            user_id=user.user_id,
        )
        return success_response(
            {
                "token": token,
                "token_type": "bearer",
                "user": {
                    "id": user.user_id,
                    "email": user.email,
                    "role": user.role,
                    "status": user.status.value,
                },
            }
        )

    @router.get("/session")
    async def session(authorization: str = Header(default="")):
        token = _extract_bearer_token(authorization)
        try:
            user = auth_service.validate_session(token)
        except (InvalidCredentialsError, ValueError) as exc:
            raise AppError("authentication_failed", "Invalid or expired session.") from exc

        return success_response(
            {
                "user": {
                    "id": user.user_id,
                    "email": user.email,
                    "role": user.role,
                    "status": user.status.value,
                }
            }
        )

    @router.post("/logout")
    async def logout():
        return success_response({"state": "logged_out"})

    return router


def _extract_bearer_token(authorization: str) -> str:
    scheme, _, token = authorization.partition(" ")
    if scheme.lower() != "bearer" or not token:
        raise AppError("authentication_failed", "Missing bearer token.")
    return token


def _record_login_event(
    audit_recorder: AuditRecorder | None,
    user_email: str,
    result: str,
    ip_address: str,
    *,
    user_id: str | None = None,
) -> None:
    if audit_recorder is None:
        return
    audit_recorder.record_event(
        operation="login",
        result=result,
        ip_address=ip_address,
        user_id=user_id,
        user_email=user_email,
    )
