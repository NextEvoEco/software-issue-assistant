"""Local end-to-end validation for O01 auth stack."""

from __future__ import annotations

import asyncio
import statistics
import time
from http.cookies import SimpleCookie

from httpx import ASGITransport, AsyncClient

from app.db.session import AsyncSessionLocal, engine
from app.main import _seed_defaults, app
from app.models import Base


async def prepare_db() -> None:
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.drop_all)
        await conn.run_sync(Base.metadata.create_all)
    async with AsyncSessionLocal() as session:
        await _seed_defaults(session)


async def main() -> None:
    await prepare_db()
    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://test") as client:
        print("== health ==")
        health = await client.get("/health")
        assert health.status_code == 200, health.text
        print(health.json())

        print("== openapi auth paths ==")
        openapi = (await client.get("/openapi.json")).json()
        auth_paths = sorted(p for p in openapi["paths"] if p.startswith("/api/auth"))
        print(auth_paths)
        assert "/api/auth/login" in auth_paths
        assert "/api/auth/me" in auth_paths

        print("== login success ==")
        t0 = time.perf_counter()
        login = await client.post(
            "/api/auth/login",
            json={"email": "admin@example.com", "password": "Admin!Passw0rd"},
        )
        login_ms = (time.perf_counter() - t0) * 1000
        assert login.status_code == 200, login.text
        print(f"login_ms={login_ms:.1f}")
        assert login_ms < 500
        token = login.json()["accessToken"]
        set_cookie = login.headers.get("set-cookie", "")
        assert "HttpOnly" in set_cookie or "httponly" in set_cookie.lower()
        assert "refresh_token" in set_cookie

        print("== me ==")
        me = await client.get("/api/auth/me", headers={"Authorization": f"Bearer {token}"})
        assert me.status_code == 200, me.text
        print(me.json())

        print("== refresh ==")
        refresh = await client.post("/api/auth/refresh", cookies=login.cookies)
        assert refresh.status_code == 200, refresh.text
        token = refresh.json()["accessToken"]

        print("== wrong password ==")
        bad = await client.post(
            "/api/auth/login",
            json={"email": "admin@example.com", "password": "Bad!Password1"},
        )
        assert bad.status_code == 401

        print("== logout ==")
        logout = await client.post(
            "/api/auth/logout",
            headers={"Authorization": f"Bearer {token}"},
            cookies=login.cookies,
        )
        assert logout.status_code == 200, logout.text
        me_after = await client.get("/api/auth/me", headers={"Authorization": f"Bearer {token}"})
        assert me_after.status_code == 401

        print("== security headers ==")
        headers = (await client.get("/health")).headers
        assert headers.get("x-content-type-options") == "nosniff"
        assert headers.get("x-frame-options") == "DENY"

        print("== concurrent logins ==")
        # re-login for concurrency sample
        await client.post(
            "/api/auth/login",
            json={"email": "admin@example.com", "password": "Admin!Passw0rd"},
        )

        async def one_login(i: int) -> float:
            # Use unique emails that don't exist to avoid lockout; measure endpoint latency.
            start = time.perf_counter()
            await client.post(
                "/api/auth/login",
                json={"email": f"missing{i}@example.com", "password": "Admin!Passw0rd"},
            )
            return (time.perf_counter() - start) * 1000

        samples = await asyncio.gather(*[one_login(i) for i in range(20)])
        total = sum(samples)
        print(f"20 parallel failed-login calls total_ms={total:.1f} median_ms={statistics.median(samples):.1f}")
        assert total < 5000

        print("VALIDATION_OK")


if __name__ == "__main__":
    asyncio.run(main())
