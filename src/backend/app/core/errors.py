from typing import Any

from fastapi.responses import JSONResponse

from app.core.responses import error_response


class AppError(Exception):
    def __init__(self, code: str, message: str, details: Any = None) -> None:
        self.code = code
        self.message = message
        self.details = details


def validation_error(message: str, details: Any = None) -> JSONResponse:
    return JSONResponse(
        status_code=422,
        content=error_response("validation_failed", message, details),
    )


def authentication_error(message: str, details: Any = None) -> JSONResponse:
    return JSONResponse(
        status_code=401,
        content=error_response("authentication_failed", message, details),
    )


def authorization_error(message: str, details: Any = None) -> JSONResponse:
    return JSONResponse(
        status_code=403,
        content=error_response("authorization_failed", message, details),
    )


def processing_error(message: str, details: Any = None) -> JSONResponse:
    return JSONResponse(
        status_code=500,
        content=error_response("processing_failed", message, details),
    )


# Feature error codes to HTTP status. Codes not listed fall back to 500 (processing_failed).
ERROR_STATUS_MAP = {
    "authentication_failed": 401,
    "authorization_failed": 403,
    "validation_failed": 422,
    "unsupported_file": 422,
    "no_results": 200,
    "low_confidence": 200,
    "llm_unconfigured_blocked": 409,
    "processing_failed": 500,
}


def app_error_to_response(code: str, message: str, details: Any = None) -> JSONResponse:
    status_code = ERROR_STATUS_MAP.get(code, 500)
    return JSONResponse(status_code=status_code, content=error_response(code, message, details))

