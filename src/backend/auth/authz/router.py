from __future__ import annotations

from fastapi import APIRouter, Header

from app.core.errors import AppError
from app.core.responses import success_response
from auth.authz import AuthorizationDeniedError, assert_current_user, forbidden_details, require_role
from auth.router import _extract_bearer_token
from auth.service import AuthenticationService, InvalidCredentialsError


def create_authorization_router(auth_service: AuthenticationService) -> APIRouter:
    router = APIRouter(prefix="/api/authz", tags=["authorization"])

    @router.get("/admin-check")
    async def admin_check(authorization: str = Header(default="")):
        user = _session_user(auth_service, authorization)
        try:
            require_role(user, "admin")
        except AuthorizationDeniedError as exc:
            raise AppError(
                "authorization_failed",
                str(exc),
                details=forbidden_details(
                    required_role=exc.required_role,
                    current_role=exc.current_role,
                    return_path="/",
                ),
            ) from exc
        return success_response({"authorized": True, "required_role": "admin"})

    @router.get("/users/{owner_user_id}/ownership-check")
    async def ownership_check(owner_user_id: str, authorization: str = Header(default="")):
        user = _session_user(auth_service, authorization)
        try:
            assert_current_user(user, owner_user_id)
        except AuthorizationDeniedError as exc:
            raise AppError(
                "authorization_failed",
                str(exc),
                details=forbidden_details(
                    required_role=None,
                    current_role=exc.current_role,
                    return_path="/",
                )
                | {"owner_user_id": exc.owner_user_id},
            ) from exc
        return success_response({"authorized": True, "owner_user_id": owner_user_id})

    return router


def _session_user(auth_service: AuthenticationService, authorization: str):
    token = _extract_bearer_token(authorization)
    try:
        return auth_service.validate_session(token)
    except (InvalidCredentialsError, ValueError) as exc:
        raise AppError("authentication_failed", "Invalid or expired session.") from exc
