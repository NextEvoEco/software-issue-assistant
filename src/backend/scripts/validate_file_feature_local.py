"""Local validation script for file upload feature."""

from __future__ import annotations

import asyncio
import sys
from pathlib import Path

from httpx import ASGITransport, AsyncClient

from app.main import app

DATA = Path(__file__).resolve().parents[3] / "tests" / "data" / "sample.txt"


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
        upload = await client.post(
            "/api/files",
            headers=headers,
            files={"files": ("sample.txt", DATA.read_bytes(), "text/plain")},
        )
        if upload.status_code != 201:
            print("upload failed", upload.status_code, upload.text)
            return 1
        file_id = upload.json()["uploads"][0]["id"]
        listed = await client.get("/api/files", headers=headers)
        if listed.status_code != 200:
            print("list failed", listed.status_code, listed.text)
            return 1
        print("file feature validation ok", file_id)
        return 0


if __name__ == "__main__":
    raise SystemExit(asyncio.run(main()))
