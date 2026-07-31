"""Local validation script for Issue Trace conversation."""

from __future__ import annotations

import asyncio
import sys

from httpx import ASGITransport, AsyncClient

from app.main import app


async def main() -> int:
    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://test") as client:
        login = await client.post(
            "/api/auth/login",
            json={"email": "admin@example.com", "password": "Admin!Passw0rd"},
        )
        if login.status_code != 200:
            print("login failed", login.status_code, login.text)
            return 1
        headers = {"Authorization": f"Bearer {login.json()['accessToken']}"}
        clarifying = await client.post(
            "/api/chat",
            headers=headers,
            json={"query": "help", "messages": []},
        )
        if clarifying.status_code != 200 or clarifying.json().get("type") != "clarifying":
            print("clarifying failed", clarifying.status_code, clarifying.text)
            return 1
        complete = await client.post(
            "/api/chat",
            headers=headers,
            json={
                "query": "Login fails after upgrade to version 2.1 with HTTP 401",
                "messages": [
                    {
                        "role": "user",
                        "content": "Login fails after upgrade to version 2.1 with HTTP 401",
                    }
                ],
            },
        )
        if complete.status_code != 200:
            print("complete query failed", complete.status_code, complete.text)
            return 1
        body = complete.json()
        if body.get("type") not in {"Software Issue Assistant", "no_results", "clarifying"}:
            print("unexpected response type", body)
            return 1
        if "rating" in body or "assessment" in body:
            print("g05 fields leaked", body.keys())
            return 1
        print("issue trace conversation validation ok", body.get("type"))
        return 0


if __name__ == "__main__":
    raise SystemExit(asyncio.run(main()))
