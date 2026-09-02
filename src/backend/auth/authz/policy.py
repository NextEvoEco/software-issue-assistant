from __future__ import annotations

from auth.models import AuthenticatedUser


ALLOWED_ROLES = {"admin", "user"}


class AuthorizationDeniedError(PermissionError):
    def __init__(
        self,
        message: str = "Permission denied.",
        *,
        required_role: str | None = None,
        current_role: str | None = None,
        owner_user_id: str | None = None,
    ) -> None:
        super().__init__(message)
        self.required_role = required_role
        self.current_role = current_role
        self.owner_user_id = owner_user_id


def require_role(user: AuthenticatedUser, required_role: str) -> None:
    if required_role not in ALLOWED_ROLES:
        raise ValueError(f"Unsupported role: {required_role}")
    if user.role not in ALLOWED_ROLES:
        raise AuthorizationDeniedError(
            "User role is not recognized.",
            required_role=required_role,
            current_role=user.role,
        )
    if user.role != required_role:
        raise AuthorizationDeniedError(
            "Permission denied for this role.",
            required_role=required_role,
            current_role=user.role,
        )


def assert_current_user(user: AuthenticatedUser, owner_user_id: str) -> None:
    if user.user_id != owner_user_id:
        raise AuthorizationDeniedError(
            "Users can only access their own personal data.",
            current_role=user.role,
            owner_user_id=owner_user_id,
        )


def forbidden_details(
    *,
    required_role: str | None,
    current_role: str | None,
    return_path: str = "/",
    contact_admin: str = "admin@example.com",
) -> dict[str, str | None]:
    return {
        "required_role": required_role,
        "current_role": current_role,
        "return_path": return_path,
        "contact_admin": contact_admin,
    }
