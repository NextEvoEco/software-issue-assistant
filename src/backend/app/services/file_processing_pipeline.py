"""Upload → Parsing → Indexing → Ready processing pipeline."""

from __future__ import annotations

from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker

from app.db.session import AsyncSessionLocal
from app.models.file_enums import FileStage
from app.repositories import FileRepository, SegmentRepository
from app.services.field_estimator import estimate_fields
from app.services.file_status_events import FileStatusEvent, publish_status
from app.services.parsers import parse_file
from app.services.vector_indexer import VectorRecord, get_vector_indexer


class FileProcessingPipeline:
    def __init__(self, session_factory: async_sessionmaker[AsyncSession] | None = None) -> None:
        self._session_factory = session_factory or AsyncSessionLocal

    async def process(self, file_id: str, owner_id: str) -> None:
        async with self._session_factory() as session:
            files = FileRepository(session)
            segments = SegmentRepository(session)
            record = await files.get_by_id(file_id, owner_id)
            if record is None:
                return

            generation = record.processing_generation
            progress = record.upload_progress
            indexer = get_vector_indexer()

            try:
                await self._publish(record.id, owner_id, FileStage.PARSING, record.upload_progress)
                parsed = parse_file(record.storage_path, record.file_type_enum())
                estimation = estimate_fields(parsed.excerpts)

                await self._publish(record.id, owner_id, FileStage.INDEXING, 100)
                await segments.delete_for_file_generation(record.id, owner_id, generation)
                await indexer.delete_for_file_generation(record.id, owner_id, generation)

                vector_records: list[VectorRecord] = []
                for segment_data in estimation.segments:
                    segment = await segments.create(
                        file_id=record.id,
                        owner_id=owner_id,
                        content=segment_data.content,
                        field_type=segment_data.field_type,
                        page=segment_data.page,
                        line=segment_data.line,
                        processing_generation=generation,
                    )
                    vector_records.append(
                        VectorRecord(
                            segment_id=segment.id,
                            file_id=record.id,
                            owner_id=owner_id,
                            content=segment.content,
                            field_type=segment.field_type,
                            processing_generation=generation,
                        )
                    )

                await indexer.index_segments(vector_records)
                await files.update_stage(
                    record.id,
                    owner_id,
                    stage=FileStage.READY,
                    document_type=estimation.document_type,
                    parsed_fields=estimation.parsed_fields,
                    upload_progress=100,
                )
                await session.commit()
                await self._publish(
                    record.id,
                    owner_id,
                    FileStage.READY,
                    100,
                    parsed_fields=estimation.parsed_fields,
                )
            except Exception:  # noqa: BLE001 - pipeline must capture and persist errors
                await session.rollback()
                async with self._session_factory() as error_session:
                    error_files = FileRepository(error_session)
                    error_segments = SegmentRepository(error_session)
                    await error_segments.delete_for_file_generation(file_id, owner_id, generation)
                    await indexer.delete_for_file_generation(file_id, owner_id, generation)
                    await error_files.update_stage(
                        file_id,
                        owner_id,
                        stage=FileStage.ERROR,
                        error_message="Document processing failed",
                        upload_progress=progress,
                    )
                    await error_session.commit()
                await self._publish(
                    file_id,
                    owner_id,
                    FileStage.ERROR,
                    progress,
                    error="Document processing failed",
                )

    async def _publish(
        self,
        file_id: str,
        owner_id: str,
        stage: FileStage,
        progress: int,
        *,
        parsed_fields: list[str] | None = None,
        error: str | None = None,
    ) -> None:
        await publish_status(
            FileStatusEvent(
                file_id=file_id,
                owner_id=owner_id,
                stage=stage,
                progress=progress,
                parsed_fields=parsed_fields or [],
                error=error,
            )
        )


_pipeline = FileProcessingPipeline()


def get_processing_pipeline() -> FileProcessingPipeline:
    return _pipeline


async def process_uploaded_file(file_id: str, owner_id: str) -> None:
    await _pipeline.process(file_id, owner_id)
