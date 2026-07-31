"""Additional auth service and admin endpoint tests."""

from __future__ import annotations

from datetime import timedelta

import pytest
from httpx import AsyncClient
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.security import create_access_token, hash_password
from app.models.base import utcnow
from app.models.user import Role, User
from app.services.audit_service import list_events
from app.services.token_service import is_token_revoked, revoke_token


@pytest.mark.asyncio
async def test_failed_logins_lock_account(client: AsyncClient, db_session: AsyncSession) -> None:
    from app.core.rate_limit import rate_limiter

    for _ in range(5):
        rate_limiter._hits.clear()
        response = await client.post(
            "/api/auth/login",
            json={"email": "admin@example.com", "password": "Wrong!Passw0rd"},
        )
        assert response.status_code in {401, 403}

    rate_limiter._hits.clear()
    locked = await client.post(
        "/api/auth/login",
        json={"email": "admin@example.com", "password": "Admin!Passw0rd"},
    )
    assert locked.status_code == 403


@pytest.mark.asyncio
async def test_admin_manual_unlock(client: AsyncClient, db_session: AsyncSession) -> None:
    login = await client.post(
        "/api/auth/login",
        json={"email": "admin@example.com", "password": "Admin!Passw0rd"},
    )
    token = login.json()["accessToken"]
    user = (await db_session.execute(select(User).where(User.email == "admin@example.com"))).scalar_one()

    # create secondary user to lock/unlock
    role = (await db_session.execute(select(Role).where(Role.name == "user"))).scalar_one()
    target = User(
        email="member@example.com",
        display_name="Member",
        password_hash=hash_password("Member!Passw0rd"),
    )
    target.roles.append(role)
    db_session.add(target)
    await db_session.commit()
    await db_session.refresh(target)

    lock = await client.patch(
        f"/api/admin/users/{target.id}/lock",
        headers={"Authorization": f"Bearer {token}"},
        json={"locked": True},
    )
    assert lock.status_code == 200
    assert lock.json()["locked"] is True

    unlock = await client.patch(
        f"/api/admin/users/{target.id}/lock",
        headers={"Authorization": f"Bearer {token}"},
        json={"locked": False},
    )
    assert unlock.status_code == 200
    assert unlock.json()["locked"] is False


@pytest.mark.asyncio
async def test_me_rejects_invalid_token(client: AsyncClient) -> None:
    response = await client.get(
        "/api/auth/me",
        headers={"Authorization": "Bearer not-a-token"},
    )
    assert response.status_code == 401


@pytest.mark.asyncio
async def test_me_rejects_expired_token(client: AsyncClient) -> None:
    token = create_access_token(
        {"user_id": "x", "email": "a@b.c", "roles": []},
        expires_delta=timedelta(seconds=-1),
    )
    response = await client.get(
        "/api/auth/me",
        headers={"Authorization": f"Bearer {token}"},
    )
    assert response.status_code == 401


@pytest.mark.asyncio
async def test_token_revoke_helper(db_session: AsyncSession) -> None:
    await revoke_token(
        db_session,
        jti="jti-1",
        token_type="access",
        expires_at=utcnow() + timedelta(minutes=5),
        user_id="u1",
    )
    await db_session.commit()
    assert await is_token_revoked(db_session, "jti-1") is True
    assert await is_token_revoked(db_session, "missing") is False


@pytest.mark.asyncio
async def test_list_audit_events_after_login(client: AsyncClient, db_session: AsyncSession) -> None:
    await client.post(
        "/api/auth/login",
        json={"email": "admin@example.com", "password": "Admin!Passw0rd"},
    )
    events = await list_events(db_session, action="login_success", limit=10)
    assert len(events) >= 1


@pytest.mark.asyncio
async def test_change_password_rejects_weak(client: AsyncClient) -> None:
    login = await client.post(
        "/api/auth/login",
        json={"email": "admin@example.com", "password": "Admin!Passw0rd"},
    )
    token = login.json()["accessToken"]
    response = await client.post(
        "/api/auth/change-password",
        headers={"Authorization": f"Bearer {token}"},
        json={"currentPassword": "Admin!Passw0rd", "newPassword": "short"},
    )
    assert response.status_code == 422


@pytest.mark.asyncio
async def test_refresh_without_cookie(client: AsyncClient) -> None:
    response = await client.post("/api/auth/refresh")
    assert response.status_code == 401


@pytest.mark.asyncio
async def test_require_admin_for_lock_endpoint(client: AsyncClient, db_session: AsyncSession) -> None:
    role = (await db_session.execute(select(Role).where(Role.name == "user"))).scalar_one()
    user = User(
        email="plain@example.com",
        display_name="Plain",
        password_hash=hash_password("Plain!Passw0rd1"),
    )
    user.roles.append(role)
    db_session.add(user)
    await db_session.commit()

    login = await client.post(
        "/api/auth/login",
        json={"email": "plain@example.com", "password": "Plain!Passw0rd1"},
    )
    token = login.json()["accessToken"]
    response = await client.patch(
        f"/api/admin/users/{user.id}/lock",
        headers={"Authorization": f"Bearer {token}"},
        json={"locked": True},
    )
    assert response.status_code == 403


@pytest.mark.asyncio
async def test_login_inactive_user(client: AsyncClient, db_session: AsyncSession) -> None:
    user = (await db_session.execute(select(User).where(User.email == "admin@example.com"))).scalar_one()
    user.is_active = False
    await db_session.commit()
    response = await client.post(
        "/api/auth/login",
        json={"email": "admin@example.com", "password": "Admin!Passw0rd"},
    )
    assert response.status_code == 403


@pytest.mark.asyncio
async def test_auto_unlock_after_lock_expiry(client: AsyncClient, db_session: AsyncSession) -> None:
    user = (await db_session.execute(select(User).where(User.email == "admin@example.com"))).scalar_one()
    user.locked = True
    user.locked_until = utcnow() - timedelta(minutes=1)
    user.failed_login_attempts = 5
    await db_session.commit()

    response = await client.post(
        "/api/auth/login",
        json={"email": "admin@example.com", "password": "Admin!Passw0rd"},
    )
    assert response.status_code == 200
