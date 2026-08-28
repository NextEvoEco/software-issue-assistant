"""FastAPI application entry point.

Run locally with::

    uvicorn app.main:app --app-dir src/backend --reload
"""

from __future__ import annotations

from fastapi import FastAPI
from fastapi.exceptions import RequestValidationError
from starlette.exceptions import HTTPException

from app import __version__
from app.api.errors import (
    OutcomeError,
    http_exception_handler,
    outcome_error_handler,
    validation_exception_handler,
)
from app.api.router import api_router
from app.core.config import Settings, get_settings
from app.persistence.schema import ensure_schema
from app.persistence.sqlite import SqliteConnectionProvider

API_PREFIX = "/api"


def create_app(settings: Settings | None = None) -> FastAPI:
    resolved = settings or get_settings()
    application = FastAPI(title=resolved.app_name, version=__version__)

    # Self-hosted operators upgrade by restarting, so the schema is reconciled at boot
    # rather than through a separate migration command.
    with SqliteConnectionProvider(resolved).session() as connection:
        ensure_schema(connection)

    application.include_router(api_router, prefix=API_PREFIX)
    # Registered on the Starlette exception so unmatched routes and framework-raised
    # errors use the same envelope as handler-raised ones.
    application.add_exception_handler(HTTPException, http_exception_handler)  # type: ignore[arg-type]
    application.add_exception_handler(RequestValidationError, validation_exception_handler)  # type: ignore[arg-type]
    application.add_exception_handler(OutcomeError, outcome_error_handler)  # type: ignore[arg-type]
    return application


app = create_app()
