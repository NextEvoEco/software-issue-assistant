from __future__ import annotations

from fastapi import APIRouter, Header

from app.core.errors import AppError
from app.core.responses import success_response
from audit.service import AuditService
from auth.authz import AuthorizationDeniedError, forbidden_details
from auth.router import _extract_bearer_token
from auth.service import AuthenticationService, InvalidCredentialsError


def create_audit_router(auth_service: AuthenticationService, audit_service: AuditService) -> APIRouter:
    router = APIRouter(prefix="/api/audit", tags=["audit"])

    @router.get("/events")
    async def list_events(authorization: str = Header(default="")):
        requester = _session_user(auth_service, authorization)
        try:
            events = audit_service.list_events(requester)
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
        return success_response({"events": [event.__dict__ for event in events]})

    return router


def _session_user(auth_service: AuthenticationService, authorization: str):
    token = _extract_bearer_token(authorization)
    try:
        return auth_service.validate_session(token)
    except (InvalidCredentialsError, ValueError) as exc:
        raise AppError("authentication_failed", "Invalid or expired session.") from exc
