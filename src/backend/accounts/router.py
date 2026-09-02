from __future__ import annotations

from fastapi import APIRouter, Header
from pydantic import BaseModel, EmailStr

from accounts.service import AccountAdminService, AccountNotFoundError
from app.core.errors import AppError
from app.core.responses import success_response
from auth.authz import AuthorizationDeniedError, forbidden_details
from auth.authz.router import _session_user
from auth.service import AuthenticationService


class CreateAccountPayload(BaseModel):
    email: EmailStr
    password: str
    role: str


class RolePayload(BaseModel):
    role: str


class StatusPayload(BaseModel):
    status: str


class ResetPasswordPayload(BaseModel):
    new_password: str


def create_account_router(
    auth_service: AuthenticationService,
    account_service: AccountAdminService,
) -> APIRouter:
    router = APIRouter(prefix="/api/admin/accounts", tags=["accounts"])

    @router.get("")
    async def list_accounts(
        query: str | None = None,
        role: str | None = None,
        status: str | None = None,
        authorization: str = Header(default=""),
    ):
        requester = _session_user(auth_service, authorization)
        try:
            view = account_service.list_accounts(requester, query=query, role=role, status=status)
        except AuthorizationDeniedError as exc:
            raise _authorization_app_error(exc) from exc
        return success_response(
            {
                "total": view.total,
                "active": view.active,
                "inactive": view.inactive,
                "locked": view.locked,
                "accounts": [item.__dict__ for item in view.accounts],
            }
        )

    @router.post("")
    async def create_account(payload: CreateAccountPayload, authorization: str = Header(default="")):
        requester = _session_user(auth_service, authorization)
        summary = _guard(
            lambda: account_service.create_account(
                requester,
                email=str(payload.email),
                password=payload.password,
                role=payload.role,
            )
        )
        return success_response({"account": summary.__dict__})

    @router.put("/{user_id}/role")
    async def change_role(user_id: str, payload: RolePayload, authorization: str = Header(default="")):
        requester = _session_user(auth_service, authorization)
        summary = _guard(lambda: account_service.change_role(requester, user_id, payload.role))
        return success_response({"account": summary.__dict__})

    @router.put("/{user_id}/status")
    async def set_status(user_id: str, payload: StatusPayload, authorization: str = Header(default="")):
        requester = _session_user(auth_service, authorization)
        summary = _guard(lambda: account_service.set_status(requester, user_id, payload.status))
        return success_response({"account": summary.__dict__})

    @router.post("/{user_id}/unlock")
    async def unlock(user_id: str, authorization: str = Header(default="")):
        requester = _session_user(auth_service, authorization)
        summary = _guard(lambda: account_service.unlock_account(requester, user_id))
        return success_response({"account": summary.__dict__})

    @router.post("/{user_id}/reset-password")
    async def reset_password(user_id: str, payload: ResetPasswordPayload, authorization: str = Header(default="")):
        requester = _session_user(auth_service, authorization)
        summary = _guard(lambda: account_service.reset_password(requester, user_id, payload.new_password))
        return success_response({"account": summary.__dict__})

    return router


def _guard(action):
    try:
        return action()
    except AuthorizationDeniedError as exc:
        raise _authorization_app_error(exc) from exc
    except AccountNotFoundError as exc:
        raise AppError("validation_failed", str(exc)) from exc
    except ValueError as exc:
        raise AppError("validation_failed", str(exc)) from exc


def _authorization_app_error(exc: AuthorizationDeniedError) -> AppError:
    return AppError(
        "authorization_failed",
        str(exc),
        details=forbidden_details(
            required_role=exc.required_role,
            current_role=exc.current_role,
            return_path="/",
        ),
    )
