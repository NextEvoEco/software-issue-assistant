"""Structured issue preview/create API tests."""

from __future__ import annotations

import json

import pytest
from httpx import AsyncClient
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.security import hash_password
from app.models import ConversationAnswer, Role, User
from app.repositories.feedback_repository import AnswerRepository
from app.schemas.conversation import DIAGNOSIS_FIELDS, PROBLEM_FIELDS, RESOLUTION_FIELDS, SECTION_ORDER
from app.services.issue_service import TRACE_FIELD_KEYS


async def _auth_headers(client: AsyncClient) -> dict[str, str]:
    login = await client.post(
        "/api/auth/login",
        json={"email": "admin@example.com", "password": "Admin!Passw0rd"},
    )
    return {"Authorization": f"Bearer {login.json()['accessToken']}"}


def _field(key: str, value: str | None = None) -> dict:
    if not value:
        return {"key": key, "empty": True, "entries": []}
    return {
        "key": key,
        "empty": False,
        "entries": [
            {
                "value": value,
                "sourceFileName": "auth.txt",
                "citation": {
                    "segmentId": "seg-1",
                    "fileId": "file-1",
                    "fileName": "auth.txt",
                    "fieldType": key,
                    "excerpt": value[:40],
                    "locator": {},
                    "confidence": 0.9,
                    "similarity": 0.8,
                },
                "confidence": 0.9,
                "similarity": 0.8,
            }
        ],
    }


def _answer_payload() -> dict:
    section_fields = {
        "RESOLUTION": [_field(k) for k in RESOLUTION_FIELDS],
        "DETERMINATION · Problem": [
            _field("problem_description", "Login fails after upgrade"),
            *[_field(k) for k in PROBLEM_FIELDS if k != "problem_description"],
        ],
        "DETERMINATION · Diagnosis": [_field(k) for k in DIAGNOSIS_FIELDS],
    }
    return {
        "type": "Software Issue Assistant",
        "lowConfidence": False,
        "title": "Software Issue Assistant",
        "summary": {"headline": "Login fails after upgrade"},
        "sources": [{"fileId": "file-1", "fileName": "auth.txt"}],
        "tree": [{"id": section_id, "fields": section_fields[section_id]} for section_id in SECTION_ORDER],
        "overallConfidence": 0.8,
    }


async def _create_answer(db_session: AsyncSession, owner_id: str, payload: dict | None = None) -> str:
    answers = AnswerRepository(db_session)
    body = payload or _answer_payload()
    record = await answers.create(
        owner_id=owner_id,
        query="Login fails after upgrade to version 2.1 with HTTP 401",
        response_json=json.dumps(body),
        response_type="Software Issue Assistant",
    )
    await db_session.commit()
    return record.id


@pytest.mark.asyncio
async def test_issue_preview_contains_trace_fields(
    client: AsyncClient,
    db_session: AsyncSession,
) -> None:
    headers = await _auth_headers(client)
    admin = (
        await db_session.execute(select(User).where(User.email == "admin@example.com"))
    ).scalar_one()
    answer_id = await _create_answer(db_session, admin.id)

    response = await client.get(f"/api/answers/{answer_id}/issue-preview", headers=headers)
    assert response.status_code == 200
    body = response.json()
    assert body["answerId"] == answer_id
    assert set(body["fields"].keys()) == set(TRACE_FIELD_KEYS)
    assert len(TRACE_FIELD_KEYS) == 13
    assert body["fields"]["problem_description"] == "Login fails after upgrade"
    assert body["evidence"]
    assert body["source"]["fileName"] == "auth.txt"
    assert body["query"]


@pytest.mark.asyncio
async def test_issue_create_idempotent_and_rejects_invalid(
    client: AsyncClient,
    db_session: AsyncSession,
) -> None:
    headers = await _auth_headers(client)
    admin = (
        await db_session.execute(select(User).where(User.email == "admin@example.com"))
    ).scalar_one()
    answer_id = await _create_answer(db_session, admin.id)

    payload = {
        "title": "Login regression",
        "type": "bug",
        "severity": "high",
        "status": "open",
        "fields": {"problem_description": "edited problem", "solution": "clear cache"},
        "idempotencyKey": "issue-1",
    }
    first = await client.post(f"/api/answers/{answer_id}/issues", headers=headers, json=payload)
    assert first.status_code == 200
    body = first.json()
    assert body["id"].startswith("ISS-")
    assert body["fields"]["problem_description"] == "edited problem"
    assert body["evidence"][0]["fileId"] == "file-1"

    second = await client.post(f"/api/answers/{answer_id}/issues", headers=headers, json=payload)
    assert second.status_code == 200
    assert second.json()["id"] == body["id"]

    bad_type = await client.post(
        f"/api/answers/{answer_id}/issues",
        headers=headers,
        json={**payload, "type": "epic", "idempotencyKey": "issue-2"},
    )
    assert bad_type.status_code == 422

    clarifying = await _create_answer(
        db_session,
        admin.id,
        {"type": "clarifying", "questions": ["what?"]},
    )
    record = await db_session.get(ConversationAnswer, clarifying)
    assert record is not None
    record.response_type = "clarifying"
    await db_session.commit()
    rejected = await client.post(
        f"/api/answers/{clarifying}/issues",
        headers=headers,
        json={**payload, "idempotencyKey": "issue-3"},
    )
    assert rejected.status_code == 400


@pytest.mark.asyncio
async def test_issue_owner_isolation(
    client: AsyncClient,
    db_session: AsyncSession,
) -> None:
    headers = await _auth_headers(client)
    admin = (
        await db_session.execute(select(User).where(User.email == "admin@example.com"))
    ).scalar_one()
    answer_id = await _create_answer(db_session, admin.id)

    role = (await db_session.execute(select(Role).where(Role.name == "user"))).scalar_one()
    other = User(
        email="issue-other@example.com",
        display_name="Other",
        password_hash=hash_password("Other!Passw0rd1"),
        is_active=True,
    )
    other.roles.append(role)
    db_session.add(other)
    await db_session.commit()
    other_login = await client.post(
        "/api/auth/login",
        json={"email": "issue-other@example.com", "password": "Other!Passw0rd1"},
    )
    other_headers = {"Authorization": f"Bearer {other_login.json()['accessToken']}"}

    preview = await client.get(f"/api/answers/{answer_id}/issue-preview", headers=other_headers)
    assert preview.status_code == 404
    create = await client.post(
        f"/api/answers/{answer_id}/issues",
        headers=other_headers,
        json={
            "title": "Nope",
            "type": "bug",
            "severity": "low",
            "fields": {},
        },
    )
    assert create.status_code == 404
