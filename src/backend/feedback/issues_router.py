from __future__ import annotations

from fastapi import APIRouter, Header
from pydantic import BaseModel

from app.core.errors import AppError
from app.core.responses import success_response
from auth.authz.router import _session_user
from auth.service import AuthenticationService
from feedback.issues import IssueNotFoundError, NewIssueService


class NewIssuePayload(BaseModel):
    source_query: str
    related_answer: str
    evidence_refs: list[str] = []
    fields: dict[str, str] = {}


def create_issues_router(auth_service: AuthenticationService, issue_service: NewIssueService) -> APIRouter:
    router = APIRouter(prefix="/api/issues", tags=["issues"])

    @router.post("")
    async def create(payload: NewIssuePayload, authorization: str = Header(default="")):
        requester = _session_user(auth_service, authorization)
        try:
            record = issue_service.create(
                requester,
                source_query=payload.source_query,
                related_answer=payload.related_answer,
                evidence_refs=payload.evidence_refs,
                fields=payload.fields,
            )
        except ValueError as exc:
            raise AppError("validation_failed", str(exc)) from exc
        return success_response({"issue_id": record["issue_id"], "issue": record})

    @router.get("")
    async def list_issues(
        creator: str | None = None,
        status: str | None = None,
        field: str | None = None,
        query: str | None = None,
        authorization: str = Header(default=""),
    ):
        requester = _session_user(auth_service, authorization)
        return success_response(
            issue_service.list_issues(requester, creator=creator, status=status, field=field, query=query)
        )

    @router.get("/{issue_id}")
    async def detail(issue_id: str, authorization: str = Header(default="")):
        requester = _session_user(auth_service, authorization)
        try:
            return success_response(issue_service.detail(requester, issue_id))
        except IssueNotFoundError as exc:
            raise AppError("validation_failed", str(exc)) from exc

    @router.post("/{issue_id}/enrich")
    async def enrich(issue_id: str, authorization: str = Header(default="")):
        requester = _session_user(auth_service, authorization)
        try:
            return success_response(issue_service.enrich(requester, issue_id))
        except IssueNotFoundError as exc:
            raise AppError("validation_failed", str(exc)) from exc

    return router
