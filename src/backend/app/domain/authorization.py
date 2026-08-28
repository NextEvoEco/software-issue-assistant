"""Authorization rules for the single-role model.

Pure decision logic (`STS-TC-UNIT-002`). The API layer turns a denial into 403; this
module never mentions HTTP. The backend is the only authority — hiding a control in the
UI is not an authorization mechanism (`NFR-SEC-001`, `CAS-CON-003`).
"""

from __future__ import annotations

from dataclasses import dataclass
from enum import StrEnum

from app.domain.identity import IdentityContext, UserRole


class OperationScope(StrEnum):
    """What a protected operation requires of its caller."""

    AUTHENTICATED = "authenticated"
    ADMIN_ONLY = "admin_only"
    SELF_ONLY = "self_only"


class DenialReason(StrEnum):
    NOT_AUTHENTICATED = "not_authenticated"
    ROLE_INSUFFICIENT = "role_insufficient"
    NOT_RESOURCE_OWNER = "not_resource_owner"


@dataclass(frozen=True, slots=True)
class AuthorizationDecision:
    allowed: bool
    scope: OperationScope
    current_role: UserRole | None
    required_role: UserRole | None = None
    reason: DenialReason | None = None

    @classmethod
    def allow(cls, scope: OperationScope, identity: IdentityContext) -> AuthorizationDecision:
        return cls(allowed=True, scope=scope, current_role=identity.role)

    @classmethod
    def deny(
        cls,
        scope: OperationScope,
        reason: DenialReason,
        current_role: UserRole | None,
        required_role: UserRole | None = None,
    ) -> AuthorizationDecision:
        return cls(
            allowed=False,
            scope=scope,
            current_role=current_role,
            required_role=required_role,
            reason=reason,
        )


def authorize(
    scope: OperationScope,
    identity: IdentityContext | None,
    *,
    resource_owner_id: str | None = None,
) -> AuthorizationDecision:
    if identity is None:
        return AuthorizationDecision.deny(
            scope,
            DenialReason.NOT_AUTHENTICATED,
            current_role=None,
            required_role=UserRole.ADMIN if scope is OperationScope.ADMIN_ONLY else None,
        )

    if scope is OperationScope.ADMIN_ONLY and identity.role is not UserRole.ADMIN:
        return AuthorizationDecision.deny(
            scope,
            DenialReason.ROLE_INSUFFICIENT,
            current_role=identity.role,
            required_role=UserRole.ADMIN,
        )

    # An admin has no implicit right to another account's personal settings;
    # FR-SETTINGS-007 scopes those to the owner regardless of role.
    if scope is OperationScope.SELF_ONLY and resource_owner_id != identity.user_id:
        return AuthorizationDecision.deny(
            scope,
            DenialReason.NOT_RESOURCE_OWNER,
            current_role=identity.role,
        )

    return AuthorizationDecision.allow(scope, identity)
