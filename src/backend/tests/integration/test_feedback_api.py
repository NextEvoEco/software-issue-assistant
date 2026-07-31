"""Feedback API validation, auth, and idempotency tests."""

from __future__ import annotations

import json
from unittest.mock import patch

import pytest
from httpx import AsyncClient
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.security import hash_password
from app.models import Role, User
from app.repositories.feedback_repository import AnswerRepository, FeedbackRepository


async def _auth_headers(client: AsyncClient) -> dict[str, str]:
    login = await client.post(
        "/api/auth/login",
        json={"email": "admin@example.com", "password": "Admin!Passw0rd"},
    )
    return {"Authorization": f"Bearer {login.json()['accessToken']}"}


async def _create_answer(
    db_session: AsyncSession,
    *,
    owner_id: str,
    response_type: str = "Software Issue Assistant",
) -> str:
    answers = AnswerRepository(db_session)
    record = await answers.create(
        owner_id=owner_id,
        query="Login fails version 2.1 HTTP 401",
        response_json=json.dumps({"type": response_type}),
        response_type=response_type,
    )
    await db_session.commit()
    return record.id


@pytest.mark.asyncio
async def test_submit_feedback_valid(
    client: AsyncClient,
    db_session: AsyncSession,
) -> None:
    headers = await _auth_headers(client)
    admin = (
        await db_session.execute(select(User).where(User.email == "admin@example.com"))
    ).scalar_one()
    answer_id = await _create_answer(db_session, owner_id=admin.id)

    response = await client.post(
        f"/api/answers/{answer_id}/rating",
        headers=headers,
        json={
            "rating": 8,
            "tags": ["incomplete", "missing_evidence"],
            "comment": "Needs clearer solution steps",
            "idempotencyKey": "fb-api-1",
        },
    )
    assert response.status_code == 200
    body = response.json()
    assert body["answerId"] == answer_id
    assert body["rating"] == 8
    assert body["tags"] == ["incomplete", "missing_evidence"]
    assert body["assessmentStatus"] == "pending"
    assert body["assessment"]["status"] == "pending"
    assert body["createdAt"]

    stored = await FeedbackRepository(db_session).get_by_answer(answer_id, admin.id)
    assert stored is not None
    assert stored.rating == 8


@pytest.mark.asyncio
async def test_feedback_validation_and_eligibility(
    client: AsyncClient,
    db_session: AsyncSession,
) -> None:
    headers = await _auth_headers(client)
    admin = (
        await db_session.execute(select(User).where(User.email == "admin@example.com"))
    ).scalar_one()
    answer_id = await _create_answer(db_session, owner_id=admin.id)
    clarifying_id = await _create_answer(
        db_session, owner_id=admin.id, response_type="clarifying"
    )

    missing_rating = await client.post(
        f"/api/answers/{answer_id}/rating",
        headers=headers,
        json={"tags": ["incomplete"]},
    )
    assert missing_rating.status_code == 422

    bad_rating = await client.post(
        f"/api/answers/{answer_id}/rating",
        headers=headers,
        json={"rating": 11, "tags": []},
    )
    assert bad_rating.status_code == 422

    bad_tag = await client.post(
        f"/api/answers/{answer_id}/rating",
        headers=headers,
        json={"rating": 5, "tags": ["not-a-tag"]},
    )
    assert bad_tag.status_code == 422

    long_comment = await client.post(
        f"/api/answers/{answer_id}/rating",
        headers=headers,
        json={"rating": 5, "tags": [], "comment": "x" * 501},
    )
    assert long_comment.status_code == 422

    clarifying = await client.post(
        f"/api/answers/{clarifying_id}/rating",
        headers=headers,
        json={"rating": 5, "tags": []},
    )
    assert clarifying.status_code == 400


@pytest.mark.asyncio
async def test_feedback_owner_isolation_and_idempotency(
    client: AsyncClient,
    db_session: AsyncSession,
) -> None:
    headers = await _auth_headers(client)
    admin = (
        await db_session.execute(select(User).where(User.email == "admin@example.com"))
    ).scalar_one()
    answer_id = await _create_answer(db_session, owner_id=admin.id)

    first = await client.post(
        f"/api/answers/{answer_id}/rating",
        headers=headers,
        json={"rating": 7, "tags": ["unclear"], "idempotencyKey": "dup-1"},
    )
    assert first.status_code == 200
    feedback_id = first.json()["id"]

    retry = await client.post(
        f"/api/answers/{answer_id}/rating",
        headers=headers,
        json={"rating": 2, "tags": ["irrelevant"], "idempotencyKey": "dup-1"},
    )
    assert retry.status_code == 200
    assert retry.json()["id"] == feedback_id
    assert retry.json()["rating"] == 7

    role = (await db_session.execute(select(Role).where(Role.name == "user"))).scalar_one()
    other = User(
        email="other-feedback@example.com",
        display_name="Other",
        password_hash=hash_password("Other!Passw0rd1"),
        is_active=True,
    )
    other.roles.append(role)
    db_session.add(other)
    await db_session.commit()

    other_login = await client.post(
        "/api/auth/login",
        json={"email": "other-feedback@example.com", "password": "Other!Passw0rd1"},
    )
    other_headers = {"Authorization": f"Bearer {other_login.json()['accessToken']}"}
    forbidden = await client.post(
        f"/api/answers/{answer_id}/rating",
        headers=other_headers,
        json={"rating": 4, "tags": []},
    )
    assert forbidden.status_code == 404

    get_ok = await client.get(f"/api/answers/{answer_id}/rating", headers=headers)
    assert get_ok.status_code == 200
    assert get_ok.json()["id"] == feedback_id

    get_other = await client.get(f"/api/answers/{answer_id}/rating", headers=other_headers)
    assert get_other.status_code == 404


@pytest.mark.asyncio
async def test_enqueue_failure_keeps_feedback(
    client: AsyncClient,
    db_session: AsyncSession,
) -> None:
    headers = await _auth_headers(client)
    admin = (
        await db_session.execute(select(User).where(User.email == "admin@example.com"))
    ).scalar_one()
    answer_id = await _create_answer(db_session, owner_id=admin.id)

    with patch(
        "app.services.feedback_service.enqueue_assessment",
        return_value=False,
    ):
        response = await client.post(
            f"/api/answers/{answer_id}/rating",
            headers=headers,
            json={"rating": 6, "tags": ["other"], "comment": "still saved"},
        )
    assert response.status_code == 200
    body = response.json()
    assert body["assessmentStatus"] == "pending"
    assert body["rating"] == 6

    stored = await FeedbackRepository(db_session).get_by_answer(answer_id, admin.id)
    assert stored is not None
    assert stored.comment == "still saved"
