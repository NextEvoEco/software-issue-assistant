from typing import Any


def success_response(data: Any = None) -> dict[str, Any]:
    return {"ok": True, "error": None, "data": data}


def error_response(code: str, message: str, details: Any = None) -> dict[str, Any]:
    return {
        "ok": False,
        "error": {"code": code, "message": message, "details": details},
        "data": None,
    }

