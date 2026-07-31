"""Authenticated conversation endpoint with SSE streaming."""

from __future__ import annotations

import asyncio
from typing import Annotated

from fastapi import APIRouter, Depends, Request
from fastapi.responses import JSONResponse, StreamingResponse
from sqlalchemy.ext.asyncio import AsyncSession

from app.api.dependencies import CurrentUser
from app.db.session import get_db
from app.schemas.conversation import ConversationRequest, assert_no_g05_fields
from app.services.conversation_service import ConversationService

router = APIRouter(prefix="/chat", tags=["chat"])


@router.post("")
async def chat(
    body: ConversationRequest,
    current_user: CurrentUser,
    db: Annotated[AsyncSession, Depends(get_db)],
    request: Request,
    stream: bool = False,
):
    service = ConversationService(db)
    if not stream:
        result = await service.respond(owner_id=current_user.id, request=body)
        payload = result.model_dump(mode="json")
        assert_no_g05_fields(payload)
        return JSONResponse(payload)

    cancel_event = asyncio.Event()

    async def event_generator():
        try:
            async for chunk in service.stream(
                owner_id=current_user.id,
                request=body,
                cancel_event=cancel_event,
            ):
                if await request.is_disconnected():
                    cancel_event.set()
                    break
                yield chunk
        finally:
            cancel_event.set()

    return StreamingResponse(
        event_generator(),
        media_type="text/event-stream",
        headers={
            "Cache-Control": "no-cache",
            "Connection": "keep-alive",
            "X-Accel-Buffering": "no",
        },
    )
