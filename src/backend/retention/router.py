from __future__ import annotations

from fastapi import APIRouter, Header

from app.core.errors import AppError
from app.core.responses import success_response
from auth.authz import AuthorizationDeniedError, forbidden_details, require_role
from auth.authz.router import _session_user
from auth.service import AuthenticationService
from retention.service import RetentionService


def create_retention_router(auth_service: AuthenticationService, retention_service: RetentionService) -> APIRouter:
    router = APIRouter(prefix="/api/admin/retention", tags=["retention"])

    @router.get("/eligibility")
    async def eligibility(authorization: str = Header(default="")):
        requester = _session_user(auth_service, authorization)
        _require_admin(requester)
        return success_response(retention_service.eligibility())

    @router.post("/purge")
    async def purge(authorization: str = Header(default="")):
        requester = _session_user(auth_service, authorization)
        _require_admin(requester)
        summary = retention_service.purge()
        return success_response(summary.__dict__)

    return router


def _require_admin(requester) -> None:
    try:
        require_role(requester, "admin")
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
