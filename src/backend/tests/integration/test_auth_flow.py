"""Integration tests for authentication API flows."""

from __future__ import annotations

import pytest
from httpx import AsyncClient
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.base import utcnow
from app.models.user import User
from datetime import timedelta


@pytest.mark.asyncio
async def test_login_success(client: AsyncClient) -> None:
    response = await client.post(
        "/api/auth/login",
        json={"email": "admin@example.com", "password": "Admin!Passw0rd"},
    )
    assert response.status_code == 200
    body = response.json()
    assert "accessToken" in body
    assert body["user"]["email"] == "admin@example.com"
    assert "refresh_token" in response.cookies


@pytest.mark.asyncio
async def test_login_wrong_password(client: AsyncClient) -> None:
    response = await client.post(
        "/api/auth/login",
        json={"email": "admin@example.com", "password": "Wrong!Passw0rd"},
    )
    assert response.status_code == 401


@pytest.mark.asyncio
async def test_login_nonexistent_user(client: AsyncClient) -> None:
    response = await client.post(
        "/api/auth/login",
        json={"email": "missing@example.com", "password": "Admin!Passw0rd"},
    )
    assert response.status_code == 401


@pytest.mark.asyncio
async def test_login_locked_account(client: AsyncClient, db_session: AsyncSession) -> None:
    user = (
        await db_session.execute(
            __import__("sqlalchemy").select(User).where(User.email == "admin@example.com")
        )
    ).scalar_one()
    user.locked = True
    user.locked_until = utcnow() + timedelta(minutes=15)
    await db_session.commit()

    response = await client.post(
        "/api/auth/login",
        json={"email": "admin@example.com", "password": "Admin!Passw0rd"},
    )
    assert response.status_code == 403
    assert "locked" in response.json()["detail"].lower()


@pytest.mark.asyncio
async def test_refresh_token(client: AsyncClient) -> None:
    login = await client.post(
        "/api/auth/login",
        json={"email": "admin@example.com", "password": "Admin!Passw0rd"},
    )
    refresh = await client.post("/api/auth/refresh", cookies=login.cookies)
    assert refresh.status_code == 200
    assert "accessToken" in refresh.json()


@pytest.mark.asyncio
async def test_logout(client: AsyncClient) -> None:
    login = await client.post(
        "/api/auth/login",
        json={"email": "admin@example.com", "password": "Admin!Passw0rd"},
    )
    token = login.json()["accessToken"]
    logout = await client.post(
        "/api/auth/logout",
        headers={"Authorization": f"Bearer {token}"},
        cookies=login.cookies,
    )
    assert logout.status_code == 200
    me = await client.get("/api/auth/me", headers={"Authorization": f"Bearer {token}"})
    assert me.status_code == 401


@pytest.mark.asyncio
async def test_access_protected_resource(client: AsyncClient) -> None:
    login = await client.post(
        "/api/auth/login",
        json={"email": "admin@example.com", "password": "Admin!Passw0rd"},
    )
    token = login.json()["accessToken"]
    me = await client.get("/api/auth/me", headers={"Authorization": f"Bearer {token}"})
    assert me.status_code == 200
    assert me.json()["roles"] == ["admin"]


@pytest.mark.asyncio
async def test_change_password(client: AsyncClient) -> None:
    login = await client.post(
        "/api/auth/login",
        json={"email": "admin@example.com", "password": "Admin!Passw0rd"},
    )
    token = login.json()["accessToken"]
    changed = await client.post(
        "/api/auth/change-password",
        headers={"Authorization": f"Bearer {token}"},
        json={"currentPassword": "Admin!Passw0rd", "newPassword": "Newer!Passw0rd"},
    )
    assert changed.status_code == 200
    relogin = await client.post(
        "/api/auth/login",
        json={"email": "admin@example.com", "password": "Newer!Passw0rd"},
    )
    assert relogin.status_code == 200


@pytest.mark.asyncio
async def test_reset_password(client: AsyncClient) -> None:
    response = await client.post(
        "/api/auth/reset-password",
        json={"email": "admin@example.com"},
    )
    assert response.status_code == 200
    assert response.json()["success"] is True


@pytest.mark.asyncio
async def test_security_headers_present(client: AsyncClient) -> None:
    response = await client.get("/health")
    assert response.headers.get("x-content-type-options") == "nosniff"
    assert response.headers.get("x-frame-options") == "DENY"
