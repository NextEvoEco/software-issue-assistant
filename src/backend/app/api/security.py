"""Authentication and authorization dependencies.

Every protected route declares its requirement here. This is the enforcement point
`NFR-SEC-001` and `CAS-CON-003` describe: hiding a control in the SPA is a convenience,
never a security boundary.
"""

from __future__ import annotations

from typing import Annotated, cast

from fastapi import Depends, Request

from app.api.dependencies import get_auth_session_service
from app.api.errors import OutcomeError
from app.domain.authorization import (
    AuthorizationDecision,
    OperationScope,
    authorize,
)
from app.domain.identity import AuthFailure, IdentityContext
from app.domain.results import Outcome, OutcomeStatus
from app.services.auth_session import AuthSessionService

BEARER_PREFIX = "bearer "


def bearer_token(request: Request) -> str | None:
    header = request.headers.get("Authorization")
    if not header or not header.lower().startswith(BEARER_PREFIX):
        return None
    return header[len(BEARER_PREFIX) :].strip() or None


def client_ip(request: Request) -> str | None:
    return request.client.host if request.client else None


def optional_identity(
    request: Request,
    service: Annotated[AuthSessionService, Depends(get_auth_session_service)],
) -> IdentityContext | None:
    token = bearer_token(request)
    if token is None:
        return None
    outcome = service.resolve_session(token)
    if not outcome.succeeded:
        # A present-but-unusable token is an explicit failure, not anonymity: the SPA
        # has to be told to return to the login flow rather than silently degrade.
        raise OutcomeError(cast(Outcome[object], outcome))
    return outcome.value


def current_identity(
    identity: Annotated[IdentityContext | None, Depends(optional_identity)],
) -> IdentityContext:
    _enforce(authorize(OperationScope.AUTHENTICATED, identity))
    assert identity is not None
    return identity


def require_admin(
    identity: Annotated[IdentityContext | None, Depends(optional_identity)],
) -> IdentityContext:
    _enforce(authorize(OperationScope.ADMIN_ONLY, identity))
    assert identity is not None
    return identity


def _enforce(decision: AuthorizationDecision) -> None:
    if decision.allowed:
        return

    if decision.reason is not None and decision.reason.value == "not_authenticated":
        raise OutcomeError(
            Outcome.failure(
                OutcomeStatus.AUTHENTICATION_FAILURE,
                AuthFailure.SESSION_INVALID.value,
                {"reason": "not_authenticated"},
            )
        )

    # docs/design/forbidden.html renders required role, current role, a return action,
    # and a contact-administrator action, so the envelope has to carry both roles.
    details = {"reason": decision.reason.value if decision.reason else "forbidden"}
    if decision.required_role is not None:
        details["required_role"] = decision.required_role.value
    if decision.current_role is not None:
        details["current_role"] = decision.current_role.value

    raise OutcomeError(Outcome.failure(OutcomeStatus.AUTHORIZATION_FAILURE, "forbidden", details))
