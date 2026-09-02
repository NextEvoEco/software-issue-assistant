from fastapi import APIRouter, Request

from app.core.responses import success_response

router = APIRouter(prefix="/api")


@router.get("/health")
async def health(request: Request):
    settings = request.app.state.settings
    return success_response(
        {
            "status": "ok",
            "service": settings.app_name,
            "environment": settings.environment,
        }
    )

