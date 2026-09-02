from __future__ import annotations

from fastapi import APIRouter, Header
from pydantic import BaseModel

from app.core.errors import AppError
from app.core.responses import success_response
from auth.authz import AuthorizationDeniedError, forbidden_details
from auth.authz.router import _session_user
from auth.service import AuthenticationService
from llm.connection import LLMConnectionService
from llm.models import LLMConfiguration, LLMProvider
from llm.service import LLMConfigService


class LLMConfigurationPayload(BaseModel):
    generation_provider: LLMProvider
    generation_model: str
    embedding_provider: LLMProvider
    embedding_model: str
    provider_base_urls: dict[str, str] = {}
    admin_model_entries: dict[str, dict[str, list[str]]] = {}


class AddModelPayload(BaseModel):
    model_id: str


class TestConnectionPayload(BaseModel):
    purpose: str = "generation"


def create_llm_router(
    auth_service: AuthenticationService,
    llm_service: LLMConfigService,
    connection_service: LLMConnectionService | None = None,
) -> APIRouter:
    router = APIRouter(prefix="/api/admin/llm", tags=["llm"])

    @router.get("/configuration")
    async def get_configuration(authorization: str = Header(default="")):
        requester = _session_user(auth_service, authorization)
        try:
            return success_response(llm_service.get_configuration(requester))
        except AuthorizationDeniedError as exc:
            raise _authorization_app_error(exc) from exc

    @router.put("/configuration")
    async def save_configuration(payload: LLMConfigurationPayload, authorization: str = Header(default="")):
        requester = _session_user(auth_service, authorization)
        try:
            return success_response(
                llm_service.save_configuration(
                    requester,
                    LLMConfiguration(
                        generation_provider=payload.generation_provider.value,
                        generation_model=payload.generation_model,
                        embedding_provider=payload.embedding_provider.value,
                        embedding_model=payload.embedding_model,
                        provider_base_urls=payload.provider_base_urls,
                        admin_model_entries=payload.admin_model_entries,
                    ),
                )
            )
        except AuthorizationDeniedError as exc:
            raise _authorization_app_error(exc) from exc
        except ValueError as exc:
            raise AppError("validation_failed", str(exc)) from exc

    @router.get("/models/{provider}/{purpose}")
    async def model_list(provider: str, purpose: str, authorization: str = Header(default="")):
        requester = _session_user(auth_service, authorization)
        try:
            model_list = llm_service.model_list(requester, provider, purpose)
        except AuthorizationDeniedError as exc:
            raise _authorization_app_error(exc) from exc
        except ValueError as exc:
            raise AppError("validation_failed", str(exc)) from exc
        return success_response(model_list.__dict__)

    @router.post("/models/{provider}/{purpose}")
    async def add_model(
        provider: str,
        purpose: str,
        payload: AddModelPayload,
        authorization: str = Header(default=""),
    ):
        requester = _session_user(auth_service, authorization)
        try:
            model_list = llm_service.add_model(requester, provider, purpose, payload.model_id)
        except AuthorizationDeniedError as exc:
            raise _authorization_app_error(exc) from exc
        except ValueError as exc:
            raise AppError("validation_failed", str(exc)) from exc
        return success_response(model_list.__dict__)

    @router.get("/secrets")
    async def secret_states(authorization: str = Header(default="")):
        requester = _session_user(auth_service, authorization)
        try:
            return success_response({"secrets": llm_service.secret_states(requester)})
        except AuthorizationDeniedError as exc:
            raise _authorization_app_error(exc) from exc

    if connection_service is not None:

        @router.post("/test-connection")
        async def test_connection(payload: TestConnectionPayload, authorization: str = Header(default="")):
            requester = _session_user(auth_service, authorization)
            try:
                result = connection_service.test_connection(requester, payload.purpose)
            except AuthorizationDeniedError as exc:
                raise _authorization_app_error(exc) from exc
            except ValueError as exc:
                raise AppError("validation_failed", str(exc)) from exc
            return success_response(result.__dict__)

        @router.get("/runtime-state")
        async def runtime_state(authorization: str = Header(default="")):
            requester = _session_user(auth_service, authorization)
            try:
                return success_response({"states": connection_service.runtime_states(requester)})
            except AuthorizationDeniedError as exc:
                raise _authorization_app_error(exc) from exc

    return router


def create_llm_blocking_router(
    auth_service: AuthenticationService,
    connection_service: LLMConnectionService,
) -> APIRouter:
    """Blocking status is readable by any authenticated user, since upload/search consume it."""
    router = APIRouter(prefix="/api/llm", tags=["llm"])

    @router.get("/blocking-status")
    async def blocking_status(authorization: str = Header(default="")):
        _session_user(auth_service, authorization)
        return success_response(connection_service.blocking_status())

    return router


def _authorization_app_error(exc: AuthorizationDeniedError) -> AppError:
    return AppError(
        "authorization_failed",
        str(exc),
        details=forbidden_details(
            required_role=exc.required_role,
            current_role=exc.current_role,
            return_path="/",
        ),
    )
