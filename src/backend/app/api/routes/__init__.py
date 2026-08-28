"""Route groups."""

from app.api.routes.admin import router as admin_router
from app.api.routes.auth import router as auth_router
from app.api.routes.foundation import router as foundation_router
from app.api.routes.settings import router as settings_router

__all__ = ["admin_router", "auth_router", "foundation_router", "settings_router"]
