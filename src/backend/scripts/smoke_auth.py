import asyncio
from httpx import ASGITransport, AsyncClient

from app.db.session import AsyncSessionLocal, engine
from app.main import _seed_defaults, app
from app.models import Base


async def main() -> None:
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    async with AsyncSessionLocal() as session:
        await _seed_defaults(session)

    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://test") as client:
        r = await client.get("/health")
        print("health", r.status_code, r.json())
        r = await client.post(
            "/api/auth/login",
            json={"email": "admin@example.com", "password": "Admin!Passw0rd"},
        )
        print("login", r.status_code, r.text[:500])
        if r.status_code != 200:
            return
        token = r.json()["accessToken"]
        cookies = r.cookies
        r = await client.get("/api/auth/me", headers={"Authorization": f"Bearer {token}"})
        print("me", r.status_code, r.json())
        r = await client.post("/api/auth/refresh", cookies=cookies)
        print("refresh", r.status_code, r.text[:300])
        r = await client.post(
            "/api/auth/logout",
            headers={"Authorization": f"Bearer {token}"},
            cookies=cookies,
        )
        print("logout", r.status_code, r.json())


if __name__ == "__main__":
    asyncio.run(main())
