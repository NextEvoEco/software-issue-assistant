"""FastAPI application entrypoint."""

from __future__ import annotations

from contextlib import asynccontextmanager

from fastapi import FastAPI
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.api.v1.router import api_router
from app.services.assessment_worker import run_assessment_job
from app.services.file_processing_pipeline import process_uploaded_file
from app.services.file_job_service import register_process_handler
from app.services.assessment_job_service import register_assessment_handler
from app.core.config import get_settings
from app.core.security import hash_password
from app.core.security_middleware import configure_security
from app.db.session import AsyncSessionLocal, engine
from app.models import Base, Role, User


settings = get_settings()


async def _seed_defaults(session: AsyncSession) -> None:
    for name, description in (
        ("admin", "Administrator"),
        ("user", "Standard user"),
        ("viewer", "Read-only viewer"),
    ):
        existing = await session.execute(select(Role).where(Role.name == name))
        if existing.scalar_one_or_none() is None:
            session.add(Role(name=name, description=description))
    await session.flush()

    result = await session.execute(select(User).where(User.email == "admin@example.com"))
    if result.scalar_one_or_none() is None:
        admin_role = (
            await session.execute(select(Role).where(Role.name == "admin"))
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


@asynccontextmanager
async def lifespan(_: FastAPI):
    register_process_handler(process_uploaded_file)
    register_assessment_handler(run_assessment_job)
    # Prefer Alembic migrations; fall back to metadata create for empty local DBs.
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    async with AsyncSessionLocal() as session:
        await _seed_defaults(session)
    yield
    await engine.dispose()


app = FastAPI(
    title=settings.app_name,
    debug=settings.debug,
    lifespan=lifespan,
)

configure_security(app, settings)
app.include_router(api_router, prefix=settings.api_v1_prefix)


@app.get("/health")
async def health() -> dict[str, str]:
    return {"status": "ok"}
