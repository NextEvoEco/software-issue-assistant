"""Shared error envelope.

``CAS-INT-001`` requires the API to distinguish success, validation failure,
authentication failure, authorization failure, processing failure, no results, low
confidence, mail failure, and AI unavailable. The mapping from the domain
:class:`~app.domain.results.OutcomeStatus` to HTTP lives here so that no service or
domain module has to know about status codes.
"""

from __future__ import annotations

from fastapi import Request, status
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from pydantic import BaseModel, Field
from starlette.exceptions import HTTPException

from app.domain.results import Outcome, OutcomeStatus

UNPROCESSABLE = status.HTTP_422_UNPROCESSABLE_CONTENT

STATUS_CODES: dict[OutcomeStatus, int] = {
    OutcomeStatus.SUCCESS: status.HTTP_200_OK,
    OutcomeStatus.VALIDATION_FAILURE: UNPROCESSABLE,
    OutcomeStatus.AUTHENTICATION_FAILURE: status.HTTP_401_UNAUTHORIZED,
    OutcomeStatus.AUTHORIZATION_FAILURE: status.HTTP_403_FORBIDDEN,
    OutcomeStatus.PROCESSING_FAILURE: status.HTTP_500_INTERNAL_SERVER_ERROR,
    OutcomeStatus.NO_RESULTS: status.HTTP_200_OK,
    OutcomeStatus.LOW_CONFIDENCE: status.HTTP_200_OK,
    OutcomeStatus.MAIL_FAILURE: status.HTTP_502_BAD_GATEWAY,
    OutcomeStatus.AI_UNAVAILABLE: status.HTTP_503_SERVICE_UNAVAILABLE,
}


class ErrorEnvelope(BaseModel):
    """Every non-success response body has this shape."""

    status: OutcomeStatus
    message: str
    details: dict[str, str] = Field(default_factory=dict)


class OutcomeError(Exception):
    """Lets a dependency abort a request with a domain outcome.

    FastAPI dependencies cannot return a response, so authentication and authorization
    failures raise this and the handler below renders the same envelope a route would.
    """

    def __init__(self, outcome: Outcome[object]) -> None:
        super().__init__(outcome.message or outcome.status.value)
        self.outcome = outcome


async def outcome_error_handler(_: Request, exc: OutcomeError) -> JSONResponse:
    return error_response(exc.outcome)


def error_response[T](outcome: Outcome[T]) -> JSONResponse:
    envelope = ErrorEnvelope(
        status=outcome.status,
        message=outcome.message or outcome.status.value,
        details=outcome.details,
    )
    return JSONResponse(
        status_code=STATUS_CODES[outcome.status],
        content=envelope.model_dump(mode="json"),
    )


async def http_exception_handler(_: Request, exc: HTTPException) -> JSONResponse:
    outcome_status = _status_for_http_code(exc.status_code)
    envelope = ErrorEnvelope(status=outcome_status, message=str(exc.detail))
    return JSONResponse(status_code=exc.status_code, content=envelope.model_dump(mode="json"))


async def validation_exception_handler(_: Request, exc: RequestValidationError) -> JSONResponse:
    details = {
        ".".join(str(part) for part in error.get("loc", ())): str(error.get("msg", ""))
        for error in exc.errors()
    }
    envelope = ErrorEnvelope(
        status=OutcomeStatus.VALIDATION_FAILURE,
        message="request validation failed",
        details=details,
    )
    return JSONResponse(status_code=UNPROCESSABLE, content=envelope.model_dump(mode="json"))


def _status_for_http_code(code: int) -> OutcomeStatus:
    if code == status.HTTP_401_UNAUTHORIZED:
        return OutcomeStatus.AUTHENTICATION_FAILURE
    if code == status.HTTP_403_FORBIDDEN:
        return OutcomeStatus.AUTHORIZATION_FAILURE
    if code == UNPROCESSABLE:
        return OutcomeStatus.VALIDATION_FAILURE
    return OutcomeStatus.PROCESSING_FAILURE
