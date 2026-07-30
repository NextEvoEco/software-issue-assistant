"""Persistence and owner isolation tests for file domain."""

from __future__ import annotations

import pytest
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.security import hash_password
from app.models import FileStage, FileType, Role, User
from app.repositories import FileListFilters, FileRepository, SegmentRepository


@pytest.mark.asyncio
async def test_file_metadata_and_segments_persist(db_session: AsyncSession) -> None:
    user_role = (
        await db_session.execute(
            __import__("sqlalchemy").select(Role).where(Role.name == "user")
        )
    ).scalar_one()
    owner = User(
        email="owner@example.com",
        display_name="Owner",
        password_hash=hash_password("Owner!Passw0rd1"),
        is_active=True,
    )
    owner.roles.append(user_role)
    db_session.add(owner)
    await db_session.flush()

    files = FileRepository(db_session)
    segments = SegmentRepository(db_session)

    record = await files.create(
        owner_id=owner.id,
        name="issue.pdf",
        mime="application/pdf",
        size=1024,
        file_type=FileType.PDF,
        storage_path="/tmp/issue.pdf",
    )
    await files.update_stage(
        record.id,
        owner.id,
        stage=FileStage.READY,
        document_type="ticket",
        parsed_fields=["problem_description", "solution"],
    )
    await segments.create(
        file_id=record.id,
        owner_id=owner.id,
        content="Login fails after upgrade",
        field_type="problem_description",
        page=1,
        line=3,
    )
    await db_session.commit()

    loaded = await files.get_by_id(record.id, owner.id)
    assert loaded is not None
    assert loaded.document_type == "ticket"
    assert loaded.stage_enum() == FileStage.READY
    assert files.parsed_fields_list(loaded) == ["problem_description", "solution"]

    segment_rows = await segments.list_by_file_id(record.id, owner.id)
    assert len(segment_rows) == 1
    assert segment_rows[0].field_type == "problem_description"
    assert segment_rows[0].page == 1
    assert segment_rows[0].line == 3


@pytest.mark.asyncio
async def test_owner_isolation_for_files_and_segments(db_session: AsyncSession) -> None:
    user_role = (
        await db_session.execute(
            __import__("sqlalchemy").select(Role).where(Role.name == "user")
        )
    ).scalar_one()

    owner_a = User(
        email="alice@example.com",
        display_name="Alice",
        password_hash=hash_password("Alice!Passw0rd1"),
        is_active=True,
    )
    owner_b = User(
        email="bob@example.com",
        display_name="Bob",
        password_hash=hash_password("Bob!Passw0rd12"),
        is_active=True,
    )
    owner_a.roles.append(user_role)
    owner_b.roles.append(user_role)
    db_session.add_all([owner_a, owner_b])
    await db_session.flush()

    files = FileRepository(db_session)
    segments = SegmentRepository(db_session)

    alice_file = await files.create(
        owner_id=owner_a.id,
        name="alice.txt",
        mime="text/plain",
        size=10,
        file_type=FileType.TXT,
        storage_path="/tmp/alice.txt",
    )
    await segments.create(
        file_id=alice_file.id,
        owner_id=owner_a.id,
        content="Alice excerpt",
        field_type="problem_description",
        line=1,
    )
    await db_session.commit()

    assert await files.get_by_id(alice_file.id, owner_b.id) is None
    assert await segments.list_by_file_id(alice_file.id, owner_b.id) == []

    rows, total = await files.list_files(owner_b.id, filters=FileListFilters(search="alice"))
    assert rows == []
    assert total == 0


@pytest.mark.asyncio
async def test_file_list_filters_apply_at_database_layer(db_session: AsyncSession) -> None:
    user_role = (
        await db_session.execute(
            __import__("sqlalchemy").select(Role).where(Role.name == "user")
        )
    ).scalar_one()
    owner = User(
        email="filter@example.com",
        display_name="Filter User",
        password_hash=hash_password("Filter!Passw0rd"),
        is_active=True,
    )
    owner.roles.append(user_role)
    db_session.add(owner)
    await db_session.flush()

    files = FileRepository(db_session)
    pdf = await files.create(
        owner_id=owner.id,
        name="report.pdf",
        mime="application/pdf",
        size=100,
        file_type=FileType.PDF,
        storage_path="/tmp/report.pdf",
    )
    await files.update_stage(pdf.id, owner.id, stage=FileStage.READY, document_type="report")
    await files.create(
        owner_id=owner.id,
        name="notes.md",
        mime="text/markdown",
        size=50,
        file_type=FileType.MD,
        storage_path="/tmp/notes.md",
    )
    await db_session.commit()

    rows, total = await files.list_files(
        owner.id,
        filters=FileListFilters(file_type=FileType.PDF, document_type="report"),
    )
    assert total == 1
    assert rows[0].id == pdf.id
