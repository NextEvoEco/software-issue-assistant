"""End-to-end knowledge feedback integration: feedback → assessment → issue."""

from __future__ import annotations

import json
from pathlib import Path

import pytest
from httpx import AsyncClient
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker

from app.core.security import hash_password
from app.models import FileStage, FileType, Role, User
from app.repositories import FileRepository, SegmentRepository
from app.services.assessment_worker import AssessmentWorker
from app.services.vector_indexer import InMemoryVectorIndexer, VectorRecord, set_vector_indexer

FIXTURE_DIR = Path(__file__).resolve().parents[1] / "data"
FIXTURE_DIR.mkdir(parents=True, exist_ok=True)


async def _login(client: AsyncClient, email: str = "admin@example.com", password: str = "Admin!Passw0rd") -> dict[str, str]:
    response = await client.post("/api/auth/login", json={"email": email, "password": password})
    return {"Authorization": f"Bearer {response.json()['accessToken']}"}


async def _seed_ready_evidence(db_session: AsyncSession, owner_id: str) -> None:
    files = FileRepository(db_session)
    segments = SegmentRepository(db_session)
    record = await files.create(
        owner_id=owner_id,
        name="feedback-fixture.txt",
        mime="text/plain",
        size=220,
        file_type=FileType.TXT,
        storage_path="/tmp/feedback-fixture.txt",
    )
    await files.update_stage(record.id, owner_id, stage=FileStage.READY)
    segment = await segments.create(
        file_id=record.id,
        owner_id=owner_id,
        content="Login fails after upgrade to version 2.1 with HTTP 401. Solution: clear browser cache.",
        field_type="solution",
        page=1,
        line=2,
    )
    await db_session.commit()

    indexer = InMemoryVectorIndexer()
    await indexer.index_segments(
        [
            VectorRecord(
                segment_id=segment.id,
                file_id=record.id,
                owner_id=owner_id,
                content=segment.content,
                field_type="solution",
                processing_generation=1,
            ),
            VectorRecord(
                segment_id=f"{segment.id}-problem",
                file_id=record.id,
                owner_id=owner_id,
                content="Login fails after upgrade to version 2.1 with HTTP 401",
                field_type="problem_description",
                processing_generation=1,
            ),
        ]
    )
    set_vector_indexer(indexer)


@pytest.mark.asyncio
async def test_feedback_assessment_issue_e2e_and_no_learning(
    client: AsyncClient,
    db_session: AsyncSession,
) -> None:
    headers = await _login(client)
    admin = (
        await db_session.execute(select(User).where(User.email == "admin@example.com"))
    ).scalar_one()
    await _seed_ready_evidence(db_session, admin.id)

    chat_payload = {
        "query": "Login fails after upgrade to version 2.1 with HTTP 401",
        "messages": [
            {
                "role": "user",
                "content": "Login fails after upgrade to version 2.1 with HTTP 401",
            }
        ],
    }
    before = await client.post("/api/chat", headers=headers, json=chat_payload)
    assert before.status_code == 200
    answer = before.json()
    assert answer["type"] == "Software Issue Assistant"
    assert answer["answerId"]
    answer_id = answer["answerId"]
    before_snapshot = json.dumps(answer["tree"], sort_keys=True)

    feedback = await client.post(
        f"/api/answers/{answer_id}/rating",
        headers=headers,
        json={
            "rating": 7,
            "tags": ["incomplete", "missing_evidence"],
            "comment": "Need clearer verification steps",
            "idempotencyKey": "e2e-fb-1",
        },
    )
    assert feedback.status_code == 200
    body = feedback.json()
    assert body["assessmentStatus"] == "pending"
    feedback_id = body["id"]

    dup = await client.post(
        f"/api/answers/{answer_id}/rating",
        headers=headers,
        json={
            "rating": 2,
            "tags": ["irrelevant"],
            "idempotencyKey": "e2e-fb-1",
        },
    )
    assert dup.status_code == 200
    assert dup.json()["id"] == feedback_id
    assert dup.json()["rating"] == 7

    factory = async_sessionmaker(bind=db_session.bind, expire_on_commit=False)
    worker = AssessmentWorker(session_factory=factory)
    await worker.run(feedback_id, admin.id)

    assessed = await client.get(f"/api/answers/{answer_id}/assessment", headers=headers)
    assert assessed.status_code == 200
    assert assessed.json()["assessmentStatus"] == "success"
    assert assessed.json()["assessment"]["overall"] is not None

    preview = await client.get(f"/api/answers/{answer_id}/issue-preview", headers=headers)
    assert preview.status_code == 200
    assert len(preview.json()["fields"]) == 13
    assert preview.json()["evidence"]

    issue = await client.post(
        f"/api/answers/{answer_id}/issues",
        headers=headers,
        json={
            "title": "Login fails after upgrade",
            "type": "bug",
            "severity": "high",
            "status": "open",
            "fields": preview.json()["fields"],
            "idempotencyKey": "e2e-issue-1",
        },
    )
    assert issue.status_code == 200
    issue_id = issue.json()["id"]
    assert issue_id.startswith("ISS-")
    assert issue.json()["evidence"]

    issue_dup = await client.post(
        f"/api/answers/{answer_id}/issues",
        headers=headers,
        json={
            "title": "Login fails after upgrade",
            "type": "bug",
            "severity": "high",
            "fields": preview.json()["fields"],
            "idempotencyKey": "e2e-issue-1",
        },
    )
    assert issue_dup.json()["id"] == issue_id

    after = await client.post("/api/chat", headers=headers, json=chat_payload)
    assert after.status_code == 200
    assert after.json()["type"] == "Software Issue Assistant"
    assert json.dumps(after.json()["tree"], sort_keys=True) == before_snapshot

    fixture_path = FIXTURE_DIR / "knowledge_feedback_e2e_snapshot.json"
    fixture_path.write_text(
        json.dumps(
            {
                "answerId": answer_id,
                "feedbackId": feedback_id,
                "issueId": issue_id,
                "assessmentOverall": assessed.json()["assessment"]["overall"],
            },
            indent=2,
        ),
        encoding="utf-8",
    )

    clarifying = await client.post(
        "/api/chat",
        headers=headers,
        json={"query": "help", "messages": []},
    )
    assert clarifying.json()["type"] == "clarifying"
    assert "answerId" not in clarifying.json() or clarifying.json().get("answerId") is None


@pytest.mark.asyncio
async def test_feedback_owner_isolation_and_assessment_failure(
    client: AsyncClient,
    db_session: AsyncSession,
) -> None:
    headers = await _login(client)
    admin = (
        await db_session.execute(select(User).where(User.email == "admin@example.com"))
    ).scalar_one()
    await _seed_ready_evidence(db_session, admin.id)

    answer = await client.post(
        "/api/chat",
        headers=headers,
        json={
            "query": "Login fails after upgrade to version 2.1 with HTTP 401",
            "messages": [
                {
                    "role": "user",
                    "content": "Login fails after upgrade to version 2.1 with HTTP 401",
                }
            ],
        },
    )
    answer_id = answer.json()["answerId"]
    feedback = await client.post(
        f"/api/answers/{answer_id}/rating",
        headers=headers,
        json={"rating": 6, "tags": ["other"], "comment": "keep"},
    )
    feedback_id = feedback.json()["id"]

    factory = async_sessionmaker(bind=db_session.bind, expire_on_commit=False)
    fail_worker = AssessmentWorker(session_factory=factory, force_fail=True)
    await fail_worker.run(feedback_id, admin.id)
    failed = await client.get(f"/api/answers/{answer_id}/rating", headers=headers)
    assert failed.json()["assessmentStatus"] == "failure"
    assert failed.json()["rating"] == 6
    assert failed.json()["comment"] == "keep"

    role = (await db_session.execute(select(Role).where(Role.name == "user"))).scalar_one()
    other = User(
        email="fb-e2e-other@example.com",
        display_name="Other",
        password_hash=hash_password("Other!Passw0rd1"),
        is_active=True,
    )
    other.roles.append(role)
    db_session.add(other)
    await db_session.commit()
    other_headers = await _login(client, "fb-e2e-other@example.com", "Other!Passw0rd1")
    assert (
        await client.get(f"/api/answers/{answer_id}/rating", headers=other_headers)
    ).status_code == 404
    assert (
        await client.get(f"/api/answers/{answer_id}/issue-preview", headers=other_headers)
    ).status_code == 404
