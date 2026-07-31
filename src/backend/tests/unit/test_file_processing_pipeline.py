"""Pipeline and parser tests."""

from __future__ import annotations

import io
import zipfile
from pathlib import Path

import pytest
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker, create_async_engine

from app.core.security import hash_password
from app.models import Base, FileStage, FileType, Role, SoftwareIssueSegment, UploadedFile, User
from app.repositories import FileRepository
from app.services.file_processing_pipeline import FileProcessingPipeline
from app.services.file_status_events import reset_status_events_for_tests
from app.services.parsers import parse_file
from app.services.parsers.pdf_parser import parse_pdf
from app.services.vector_indexer import InMemoryVectorIndexer, set_vector_indexer

DATA_DIR = Path(__file__).resolve().parents[4] / "tests" / "data"


@pytest.fixture(autouse=True)
def _reset_events() -> None:
    reset_status_events_for_tests()


def _docx_bytes(text: str = "Bug report with solution fix") -> bytes:
    document_xml = (
        '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
        '<w:document xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main">'
        f"<w:body><w:p><w:r><w:t>{text}</w:t></w:r></w:p></w:body></w:document>"
    )
    buffer = io.BytesIO()
    with zipfile.ZipFile(buffer, "w") as archive:
        archive.writestr("word/document.xml", document_xml)
    return buffer.getvalue()


def _minimal_pdf_bytes() -> bytes:
    return (
        b"%PDF-1.4\n"
        b"1 0 obj<<>>endobj\n"
        b"2 0 obj<</Length 44>>stream\n"
        b"BT /F1 12 Tf 100 700 Td (Parser PDF text) Tj ET\n"
        b"endstream endobj\n"
        b"3 0 obj<</Type/Page/Parent 2 0 R/Contents 2 0 R>>endobj\n"
        b"xref\n0 4\n0000000000 65535 f \n"
        b"trailer<</Root 1 0 R>>\nstartxref\n0\n%%EOF"
    )


@pytest.mark.asyncio
async def test_text_parser_reads_fixture() -> None:
    result = parse_file(str(DATA_DIR / "sample.txt"), FileType.TXT)
    assert any("login fails" in excerpt.content.lower() for excerpt in result.excerpts)


@pytest.mark.asyncio
async def test_pipeline_processes_text_file_to_ready() -> None:
    engine = create_async_engine("sqlite+aiosqlite:///:memory:", future=True)
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

    session_factory = async_sessionmaker(bind=engine, expire_on_commit=False)
    async with session_factory() as session:
        session.add_all(
            [
                Role(name="admin", description="Administrator"),
                Role(name="user", description="Standard user"),
                Role(name="viewer", description="Read-only viewer"),
            ]
        )
        await session.flush()
        user_role = (await session.execute(select(Role).where(Role.name == "user"))).scalar_one()
        owner = User(
            email="pipeline@example.com",
            display_name="Pipeline",
            password_hash=hash_password("Pipeline!Passw0"),
            is_active=True,
        )
        owner.roles.append(user_role)
        session.add(owner)
        await session.flush()

        files = FileRepository(session)
        fixture_path = DATA_DIR / "sample.txt"
        record = await files.create(
            owner_id=owner.id,
            name="sample.txt",
            mime="text/plain",
            size=fixture_path.stat().st_size,
            file_type=FileType.TXT,
            storage_path=str(fixture_path),
        )
        await session.commit()
        file_id = record.id
        owner_id = owner.id

    indexer = InMemoryVectorIndexer()
    set_vector_indexer(indexer)
    pipeline = FileProcessingPipeline(session_factory=session_factory)
    await pipeline.process(file_id, owner_id)

    async with session_factory() as session:
        loaded = (await session.execute(select(UploadedFile).where(UploadedFile.id == file_id))).scalar_one()
        assert loaded.stage == FileStage.READY.value
        assert loaded.document_type is not None
        segments = (await session.execute(select(SoftwareIssueSegment))).scalars().all()
        assert len(segments) >= 1
    assert indexer.count_for_file(file_id) >= 1


@pytest.mark.asyncio
async def test_pipeline_marks_error_without_partial_segments() -> None:
    engine = create_async_engine("sqlite+aiosqlite:///:memory:", future=True)
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    session_factory = async_sessionmaker(bind=engine, expire_on_commit=False)

    async with session_factory() as session:
        session.add_all(
            [
                Role(name="admin", description="Administrator"),
                Role(name="user", description="Standard user"),
                Role(name="viewer", description="Read-only viewer"),
            ]
        )
        await session.flush()
        user_role = (await session.execute(select(Role).where(Role.name == "user"))).scalar_one()
        owner = User(
            email="error@example.com",
            display_name="Error",
            password_hash=hash_password("Error!Passw0rd1"),
            is_active=True,
        )
        owner.roles.append(user_role)
        session.add(owner)
        await session.flush()
        files = FileRepository(session)
        record = await files.create(
            owner_id=owner.id,
            name="broken.pdf",
            mime="application/pdf",
            size=10,
            file_type=FileType.PDF,
            storage_path=str(DATA_DIR / "missing.pdf"),
        )
        await session.commit()
        file_id = record.id
        owner_id = owner.id

    set_vector_indexer(InMemoryVectorIndexer())
    pipeline = FileProcessingPipeline(session_factory=session_factory)
    await pipeline.process(file_id, owner_id)

    async with session_factory() as session:
        loaded = (await session.execute(select(UploadedFile).where(UploadedFile.id == file_id))).scalar_one()
        assert loaded.stage == FileStage.ERROR.value
        segments = (await session.execute(select(SoftwareIssueSegment))).scalars().all()
        assert segments == []
