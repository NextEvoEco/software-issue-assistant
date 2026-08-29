"""API route grouping.

Feature routers (auth, settings, files, search, feedback, admin) are added here by
T02-T07. The ``/api`` prefix is applied once, at application assembly.
"""

from __future__ import annotations

from fastapi import APIRouter

from app.api.routes.admin import router as admin_router
from app.api.routes.auth import router as auth_router
from app.api.routes.feedback import router as feedback_router
from app.api.routes.files import router as files_router
from app.api.routes.foundation import router as foundation_router
from app.api.routes.search import router as search_router
from app.api.routes.settings import router as settings_router

api_router = APIRouter()
api_router.include_router(foundation_router)
api_router.include_router(auth_router)
api_router.include_router(admin_router)
api_router.include_router(settings_router)
api_router.include_router(files_router)
api_router.include_router(search_router)
api_router.include_router(feedback_router)
