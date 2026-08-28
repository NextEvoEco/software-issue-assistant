"""Foundation scaffold route.

The single endpoint T01 exposes. It is not a product feature: it exists to prove the
API -> service -> domain -> persistence/adapter path compiles and executes end to end
(task acceptance criterion 2, ``STS-TC-INT-008``).
"""

from __future__ import annotations

from typing import Annotated

from fastapi import APIRouter, Depends
from fastapi.responses import JSONResponse
from pydantic import BaseModel

from app.api.dependencies import get_foundation_health_service
from app.api.errors import error_response
from app.domain.health import HealthState
from app.services.foundation_health import FoundationHealthService

router = APIRouter(tags=["foundation"])


class ComponentHealthResponse(BaseModel):
    name: str
    state: HealthState
    detail: str | None = None


class FoundationHealthResponse(BaseModel):
    application: str
    version: str
    ready: bool
    components: list[ComponentHealthResponse]


@router.get("/health", response_model=FoundationHealthResponse)
def read_health(
    service: Annotated[FoundationHealthService, Depends(get_foundation_health_service)],
) -> FoundationHealthResponse | JSONResponse:
    outcome = service.inspect()
    if not outcome.succeeded or outcome.value is None:
        return error_response(outcome)

    health = outcome.value
    return FoundationHealthResponse(
        application=health.application,
        version=health.version,
        ready=health.ready,
        components=[
            ComponentHealthResponse(name=item.name, state=item.state, detail=item.detail)
            for item in health.components
        ],
    )
