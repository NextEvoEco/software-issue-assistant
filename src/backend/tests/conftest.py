"""Shared pytest fixtures for backend tests."""

from __future__ import annotations

import asyncio
from collections.abc import AsyncGenerator, Generator

import pytest
import pytest_asyncio
from httpx import ASGITransport, AsyncClient
from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker, create_async_engine

from app.core.rate_limit import rate_limiter
from app.core.security import hash_password
from app.db.session import get_db
from app.main import app
from app.models import Base, Role, User


@pytest.fixture(autouse=True)
def _reset_rate_limiter() -> None:
    rate_limiter._hits.clear()


@pytest.fixture(scope="session")
def event_loop() -> Generator[asyncio.AbstractEventLoop, None, None]:
    loop = asyncio.new_event_loop()
    yield loop
    loop.close()


@pytest_asyncio.fixture
async def db_session() -> AsyncGenerator[AsyncSession, None]:
    engine = create_async_engine("sqlite+aiosqlite:///:memory:", future=True)
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

    Session = async_sessionmaker(bind=engine, class_=AsyncSession, expire_on_commit=False)

    async with Session() as session:
        for name in ("admin", "user", "viewer"):
            session.add(Role(name=name, description=name))
        await session.flush()
        admin_role = (
            await session.execute(
                __import__("sqlalchemy").select(Role).where(Role.name == "admin")
            )
        ).scalar_one()
        admin = User(
            email="admin@example.com",
            display_name="Admin",
            password_hash=hash_password("Admin!Passw0rd"),
            is_active=True,
        )
        admin.roles.append(admin_role)
        session.add(admin)
        await session.commit()

        async def _override() -> AsyncGenerator[AsyncSession, None]:
            yield session

        app.dependency_overrides[get_db] = _override
        yield session
        app.dependency_overrides.clear()

    await engine.dispose()


@pytest_asyncio.fixture
async def client(db_session: AsyncSession) -> AsyncGenerator[AsyncClient, None]:
    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://test") as ac:
        yield ac
