"""Admin-only account, audit, and SMTP routes (`FR-AUTH-006`–`010`)."""

from __future__ import annotations

from datetime import UTC, datetime, timedelta
from typing import Annotated, Literal

from fastapi import APIRouter, Depends, Query
from fastapi.responses import JSONResponse
from pydantic import BaseModel, EmailStr, Field

from app.api.dependencies import (
    get_account_admin_service,
    get_audit_log_service,
    get_smtp_settings_service,
)
from app.api.errors import error_response
from app.api.security import client_ip, require_admin
from app.domain.audit import AuditEvent, AuditEventType, AuditResult
from app.domain.identity import AccountStatus, IdentityContext, UserAccount, UserRole
from app.domain.mail import SmtpEncryption, SmtpSettings
from app.domain.results import Outcome
from app.persistence.audit_repository import AuditQuery
from app.services.account_admin import AccountAdminService, AccountChange
from app.services.audit_log import AuditLogService
from app.services.smtp_settings import SmtpSettingsService

router = APIRouter(prefix="/admin", tags=["admin"])

AdminIdentity = Annotated[IdentityContext, Depends(require_admin)]
Accounts = Annotated[AccountAdminService, Depends(get_account_admin_service)]
Audits = Annotated[AuditLogService, Depends(get_audit_log_service)]
Smtp = Annotated[SmtpSettingsService, Depends(get_smtp_settings_service)]
ClientIp = Annotated[str | None, Depends(client_ip)]

RangeName = Literal["7d", "30d", "90d"]
TIME_RANGE_QUERY = Query(default="90d", alias="range")


class CreateAccountBody(BaseModel):
    email: EmailStr
    password: str = Field(min_length=1)
    role: UserRole
    display_name: str | None = None


class RoleBody(BaseModel):
    role: UserRole


class StatusBody(BaseModel):
    status: AccountStatus


class PasswordBody(BaseModel):
    password: str = Field(min_length=1)


class SmtpBody(BaseModel):
    host: str
    port: int
    username: str = ""
    password: str | None = None
    encryption: SmtpEncryption = SmtpEncryption.STARTTLS
    display_name: str = ""
    sender_email: str = ""


class SmtpTestBody(BaseModel):
    recipient: str | None = None


def _account_json(account: UserAccount) -> dict[str, object]:
    return {
        "id": account.id,
        "email": account.email,
        "display_name": account.display_name,
        "role": account.role.value,
        "status": account.status.value,
        "last_login_at": account.last_login_at.isoformat() if account.last_login_at else None,
        "failed_login_attempts": account.failed_login_attempts,
        "locked_at": account.locked_at.isoformat() if account.locked_at else None,
        "lock_expires_at": account.lock_expires_at.isoformat() if account.lock_expires_at else None,
    }


def _change_json(change: AccountChange) -> dict[str, object]:
    payload = _account_json(change.account)
    payload["mail_delivered"] = change.mail_delivered
    if change.mail_error:
        payload["mail_error"] = change.mail_error
    return payload


def _smtp_json(settings: SmtpSettings) -> dict[str, object]:
    return {
        "host": settings.host,
        "port": settings.port,
        "username": settings.username,
        "encryption": settings.encryption.value,
        "display_name": settings.display_name,
        "sender_email": settings.sender_email,
        "password_configured": settings.password_configured,
        "last_tested_at": settings.last_tested_at.isoformat() if settings.last_tested_at else None,
    }


def _event_json(event: AuditEvent) -> dict[str, object]:
    return {
        "id": event.id,
        "occurred_at": event.occurred_at.isoformat(),
        "event_type": event.event_type.value,
        "result": event.result.value,
        "actor_email": event.actor_email,
        "ip_address": event.ip_address,
        "detail": event.detail,
    }


def _since(range_name: RangeName) -> datetime:
    days = {"7d": 7, "30d": 30, "90d": 90}[range_name]
    return datetime.now(tz=UTC) - timedelta(days=days)


@router.get("/accounts")
def list_accounts(
    _admin: AdminIdentity,
    service: Accounts,
    email: str | None = None,
    role: UserRole | None = None,
    status: AccountStatus | None = None,
) -> dict[str, object]:
    listing = service.list_accounts(email=email, role=role, status=status)
    return {
        "accounts": [_account_json(account) for account in listing.accounts],
        "counts": {
            "total": listing.counts.total,
            "active": listing.counts.active,
            "inactive": listing.counts.inactive,
            "admin": listing.counts.admin,
        },
    }


@router.post("/accounts")
def create_account(
    body: CreateAccountBody,
    admin: AdminIdentity,
    service: Accounts,
    ip_address: ClientIp,
) -> JSONResponse:
    outcome = service.create_account(
        actor=admin,
        email=body.email,
        password=body.password,
        role=body.role,
        display_name=body.display_name,
        ip_address=ip_address,
    )
    return _change_response(outcome)


@router.patch("/accounts/{account_id}/role")
def change_role(
    account_id: str,
    body: RoleBody,
    admin: AdminIdentity,
    service: Accounts,
    ip_address: ClientIp,
) -> JSONResponse:
    return _change_response(
        service.change_role(
            actor=admin, account_id=account_id, role=body.role, ip_address=ip_address
        )
    )


@router.patch("/accounts/{account_id}/status")
def change_status(
    account_id: str,
    body: StatusBody,
    admin: AdminIdentity,
    service: Accounts,
    ip_address: ClientIp,
) -> JSONResponse:
    return _change_response(
        service.set_status(
            actor=admin, account_id=account_id, status=body.status, ip_address=ip_address
        )
    )


@router.post("/accounts/{account_id}/unlock")
def unlock_account(
    account_id: str,
    admin: AdminIdentity,
    service: Accounts,
    ip_address: ClientIp,
) -> JSONResponse:
    return _change_response(
        service.unlock(actor=admin, account_id=account_id, ip_address=ip_address)
    )


@router.post("/accounts/{account_id}/password-reset")
def reset_password(
    account_id: str,
    body: PasswordBody,
    admin: AdminIdentity,
    service: Accounts,
    ip_address: ClientIp,
) -> JSONResponse:
    return _change_response(
        service.reset_password(
            actor=admin, account_id=account_id, password=body.password, ip_address=ip_address
        )
    )


@router.get("/audit")
def list_audit(
    _admin: AdminIdentity,
    service: Audits,
    time_range: RangeName = TIME_RANGE_QUERY,
    event_type: AuditEventType | None = None,
    actor_email: str | None = None,
    result: AuditResult | None = None,
) -> dict[str, object]:
    events, summary = service.listing(
        AuditQuery(
            since=_since(time_range),
            event_type=event_type,
            actor_email=actor_email,
            result=result,
        )
    )
    return {
        "events": [_event_json(event) for event in events],
        "summary": {
            "total": summary.total,
            "successful": summary.successful,
            "failed": summary.failed,
            "users": summary.unique_actors,
        },
    }


@router.get("/smtp")
def read_smtp(_admin: AdminIdentity, service: Smtp) -> dict[str, object]:
    settings = service.read()
    if settings is None:
        return {
            "host": "",
            "port": 587,
            "username": "",
            "encryption": SmtpEncryption.STARTTLS.value,
            "display_name": "",
            "sender_email": "",
            "password_configured": False,
            "last_tested_at": None,
        }
    return _smtp_json(settings)


@router.put("/smtp")
def save_smtp(
    body: SmtpBody,
    admin: AdminIdentity,
    service: Smtp,
    ip_address: ClientIp,
) -> JSONResponse:
    outcome = service.save(
        actor=admin,
        host=body.host,
        port=body.port,
        username=body.username,
        password=body.password,
        encryption=body.encryption,
        display_name=body.display_name,
        sender_email=body.sender_email,
        ip_address=ip_address,
    )
    if not outcome.succeeded or outcome.value is None:
        return error_response(outcome)
    return JSONResponse(_smtp_json(outcome.value))


@router.post("/smtp/test")
def test_smtp(
    body: SmtpTestBody,
    admin: AdminIdentity,
    service: Smtp,
    ip_address: ClientIp,
) -> JSONResponse:
    outcome = service.test(actor=admin, recipient=body.recipient, ip_address=ip_address)
    if not outcome.succeeded or outcome.value is None:
        return error_response(outcome)
    return JSONResponse(_smtp_json(outcome.value))


def _change_response(outcome: Outcome[AccountChange]) -> JSONResponse:
    if not outcome.succeeded or outcome.value is None:
        return error_response(outcome)
    return JSONResponse(_change_json(outcome.value))
