"""Authentication routes (`FR-AUTH-001`, `FR-AUTH-002`, `FR-AUTH-003`)."""

from __future__ import annotations

from datetime import datetime
from typing import Annotated

from fastapi import APIRouter, Depends, Request
from fastapi.responses import JSONResponse
from pydantic import BaseModel, EmailStr, Field

from app.api.dependencies import get_auth_session_service
from app.api.errors import error_response
from app.api.security import client_ip, current_identity
from app.domain.identity import IdentityContext, UserRole
from app.services.auth_session import AuthSessionService, LoginRequest

router = APIRouter(prefix="/auth", tags=["auth"])


class LoginPayload(BaseModel):
    email: EmailStr
    password: str = Field(min_length=1)


class IdentityResponse(BaseModel):
    id: str
    email: str
    display_name: str
    role: UserRole


class SessionResponse(BaseModel):
    token: str
    expires_at: datetime
    user: IdentityResponse


class LogoutResponse(BaseModel):
    ended: bool


def _identity_response(identity: IdentityContext) -> IdentityResponse:
    return IdentityResponse(
        id=identity.user_id,
        email=identity.email,
        display_name=identity.display_name,
        role=identity.role,
    )


@router.post("/login", response_model=SessionResponse)
def login(
    payload: LoginPayload,
    request: Request,
    service: Annotated[AuthSessionService, Depends(get_auth_session_service)],
) -> SessionResponse | JSONResponse:
    outcome = service.authenticate_user(
        LoginRequest(
            email=str(payload.email),
            password=payload.password,
            ip_address=client_ip(request),
        )
    )
    if not outcome.succeeded or outcome.value is None:
        return error_response(outcome)

    session = outcome.value
    return SessionResponse(
        token=session.token.value,
        expires_at=session.token.expires_at,
        user=_identity_response(session.identity),
    )


@router.get("/session", response_model=IdentityResponse)
def read_session(
    identity: Annotated[IdentityContext, Depends(current_identity)],
) -> IdentityResponse:
    return _identity_response(identity)


@router.post("/logout", response_model=LogoutResponse)
def logout(
    request: Request,
    identity: Annotated[IdentityContext, Depends(current_identity)],
    service: Annotated[AuthSessionService, Depends(get_auth_session_service)],
) -> LogoutResponse:
    service.end_session(identity, ip_address=client_ip(request))
    return LogoutResponse(ended=True)
