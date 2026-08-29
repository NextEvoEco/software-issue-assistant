"""Route groups."""

from app.api.routes.admin import router as admin_router
from app.api.routes.auth import router as auth_router
from app.api.routes.feedback import router as feedback_router
from app.api.routes.files import router as files_router
from app.api.routes.foundation import router as foundation_router
from app.api.routes.search import router as search_router
from app.api.routes.settings import router as settings_router

__all__ = [
    "admin_router",
    "auth_router",
    "feedback_router",
    "files_router",
    "foundation_router",
    "search_router",
    "settings_router",
]
