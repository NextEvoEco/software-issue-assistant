"""STS-TC-UNIT-002 - role authorization decision specification."""

from __future__ import annotations

import pytest

from app.domain.authorization import (
    DenialReason,
    OperationScope,
    authorize,
)
from app.domain.identity import IdentityContext, UserRole

ADMIN = IdentityContext(
    user_id="a1", email="admin@example.com", display_name="A", role=UserRole.ADMIN
)
USER = IdentityContext(user_id="u1", email="user@example.com", display_name="U", role=UserRole.USER)
OTHER_USER = IdentityContext(
    user_id="u2", email="other@example.com", display_name="O", role=UserRole.USER
)


@pytest.mark.parametrize("scope", list(OperationScope))
def test_an_anonymous_caller_is_denied_every_scope(scope: OperationScope) -> None:
    decision = authorize(scope, None, resource_owner_id="u1")

    assert decision.allowed is False
    assert decision.reason is DenialReason.NOT_AUTHENTICATED
    assert decision.current_role is None


@pytest.mark.parametrize("identity", [ADMIN, USER])
def test_any_signed_in_role_may_perform_an_authenticated_operation(
    identity: IdentityContext,
) -> None:
    assert authorize(OperationScope.AUTHENTICATED, identity).allowed is True


def test_an_admin_may_perform_an_admin_only_operation() -> None:
    assert authorize(OperationScope.ADMIN_ONLY, ADMIN).allowed is True


def test_a_user_is_denied_an_admin_only_operation_with_both_roles_reported() -> None:
    decision = authorize(OperationScope.ADMIN_ONLY, USER)

    assert decision.allowed is False
    assert decision.reason is DenialReason.ROLE_INSUFFICIENT
    # docs/design/forbidden.html shows "Required: Admin" next to "Current: User".
    assert decision.required_role is UserRole.ADMIN
    assert decision.current_role is UserRole.USER


def test_an_owner_may_reach_their_own_scoped_resource() -> None:
    assert authorize(OperationScope.SELF_ONLY, USER, resource_owner_id=USER.user_id).allowed


def test_a_different_user_may_not_reach_another_accounts_scoped_resource() -> None:
    decision = authorize(OperationScope.SELF_ONLY, OTHER_USER, resource_owner_id=USER.user_id)

    assert decision.allowed is False
    assert decision.reason is DenialReason.NOT_RESOURCE_OWNER


def test_being_an_admin_does_not_grant_access_to_another_users_personal_settings() -> None:
    decision = authorize(OperationScope.SELF_ONLY, ADMIN, resource_owner_id=USER.user_id)

    assert decision.allowed is False
    assert decision.reason is DenialReason.NOT_RESOURCE_OWNER


def test_a_self_scoped_operation_without_an_owner_is_denied() -> None:
    decision = authorize(OperationScope.SELF_ONLY, USER)

    assert decision.allowed is False
    assert decision.reason is DenialReason.NOT_RESOURCE_OWNER


def test_a_role_is_single_valued() -> None:
    # FR-AUTH-006: an account holds exactly one role. The domain makes the alternative
    # unrepresentable rather than validating against it.
    assert set(UserRole) == {UserRole.ADMIN, UserRole.USER}
    assert isinstance(USER.role, UserRole)
    assert USER.is_admin is False
    assert ADMIN.is_admin is True
