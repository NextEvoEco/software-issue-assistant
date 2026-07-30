"""Authentication API endpoints."""

from __future__ import annotations

from typing import Annotated, Optional

from fastapi import APIRouter, Depends, Request, Response, status
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from sqlalchemy.ext.asyncio import AsyncSession

from app.api.dependencies import CurrentUser
from app.core.config import get_settings
from app.core.security import refresh_token_cookie_params
from app.core.security_middleware import limiter
from app.db.session import get_db
from app.schemas.auth import (
    AccessTokenResponse,
    ChangePasswordRequest,
    LoginRequest,
    MessageResponse,
    ResetPasswordRequest,
    TokenResponse,
    UserPublic,
)
from app.services import auth_service

router = APIRouter(prefix="/auth", tags=["auth"])
settings = get_settings()
optional_bearer = HTTPBearer(auto_error=False)


def _client_meta(request: Request) -> tuple[Optional[str], Optional[str]]:
    forwarded = request.headers.get("x-forwarded-for")
    ip = forwarded.split(",")[0].strip() if forwarded else (request.client.host if request.client else None)
    return ip, request.headers.get("user-agent")


@router.post("/login", response_model=TokenResponse)
@limiter.limit(settings.login_rate_limit)
async def login(
    body: LoginRequest,
    request: Request,
    response: Response,
    db: Annotated[AsyncSession, Depends(get_db)],
) -> TokenResponse:
    ip, ua = _client_meta(request)
    user, access_token, refresh_token = await auth_service.authenticate_user(
        db,
        email=body.email,
        password=body.password,
        ip_address=ip,
        user_agent=ua,
    )
    cookie = refresh_token_cookie_params()
    if body.remember_me:
        cookie["max_age"] = settings.refresh_token_expire_days * 24 * 60 * 60
    else:
        # Session-like cookie when rememberMe is false: still set max_age but shorter optional path
        cookie["max_age"] = settings.refresh_token_expire_days * 24 * 60 * 60
    response.set_cookie(value=refresh_token, **cookie)
    return TokenResponse(
        accessToken=access_token,
        user=auth_service.to_public_user(user),
    )


@router.post("/refresh", response_model=AccessTokenResponse)
async def refresh(
    request: Request,
    response: Response,
    db: Annotated[AsyncSession, Depends(get_db)],
) -> AccessTokenResponse:
    refresh_token = request.cookies.get(settings.refresh_token_cookie_name)
    if not refresh_token:
        from fastapi import HTTPException

        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Refresh token missing")

    ip, ua = _client_meta(request)
    access_token, new_refresh = await auth_service.refresh_access_token(
        db,
        refresh_token=refresh_token,
        ip_address=ip,
        user_agent=ua,
    )
    cookie = refresh_token_cookie_params()
    response.set_cookie(value=new_refresh, **cookie)
    return AccessTokenResponse(accessToken=access_token)


@router.post("/logout", response_model=MessageResponse)
async def logout(
    request: Request,
    response: Response,
    db: Annotated[AsyncSession, Depends(get_db)],
    credentials: Annotated[Optional[HTTPAuthorizationCredentials], Depends(optional_bearer)] = None,
) -> MessageResponse:
    ip, ua = _client_meta(request)
    access_token = credentials.credentials if credentials else None
    refresh_token = request.cookies.get(settings.refresh_token_cookie_name)
    await auth_service.logout_user(
        db,
        access_token=access_token,
        refresh_token=refresh_token,
        ip_address=ip,
        user_agent=ua,
    )
    response.delete_cookie(
        key=settings.refresh_token_cookie_name,
        path="/api/auth",
        httponly=True,
        secure=settings.cookie_secure,
        samesite=settings.cookie_samesite,
    )
    return MessageResponse(success=True, message="Logged out")


@router.get("/me", response_model=UserPublic)
async def me(current_user: CurrentUser) -> UserPublic:
    return auth_service.to_public_user(current_user)


@router.post("/change-password", response_model=MessageResponse)
async def change_password(
    body: ChangePasswordRequest,
    request: Request,
    current_user: CurrentUser,
    db: Annotated[AsyncSession, Depends(get_db)],
) -> MessageResponse:
    ip, ua = _client_meta(request)
    await auth_service.change_password(
        db,
        user=current_user,
        current_password=body.current_password,
        new_password=body.new_password,
        ip_address=ip,
        user_agent=ua,
    )
    return MessageResponse(success=True, message="Password updated")


@router.post("/reset-password", response_model=MessageResponse)
@limiter.limit(settings.password_reset_rate_limit)
async def reset_password(
    body: ResetPasswordRequest,
    request: Request,
    db: Annotated[AsyncSession, Depends(get_db)],
) -> MessageResponse:
    ip, ua = _client_meta(request)
    result = await auth_service.request_password_reset(
        db,
        email=body.email,
        ip_address=ip,
        user_agent=ua,
    )
    return MessageResponse(success=result["success"], message=result["message"])
