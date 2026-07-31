"""API v1 router aggregation."""

from fastapi import APIRouter

from app.api.v1.endpoints import admin_users, auth, chat, feedback, files, issues

api_router = APIRouter()
api_router.include_router(auth.router)
api_router.include_router(admin_users.router)
api_router.include_router(files.router)
api_router.include_router(chat.router)
api_router.include_router(feedback.router)
api_router.include_router(issues.router)
