# Evidence: File Domain and Persistence

**ID:** o03-e01-file-domain-and-persistence
**Task Ref:** `.devflow/tasks/o03/t01-file-domain-and-persistence.md`
**Executed By:** Cursor
**Execution Date:** 2026-07-30
**Status:** completed
**UI Design Refs:** not applicable

---

## 1. Summary

Added uploaded file and Software Issue segment ORM models, stage/file type enums, owner-scoped repositories, Alembic migration `002_file_domain_tables`, and persistence/ownership unit tests.

---

## 2. Files Changed

| File                                                     | Change Type | Description                     |
| -------------------------------------------------------- | ----------- | ------------------------------- |
| `src/backend/app/models/file_enums.py`                   | created     | `FileStage`, `FileType` enums   |
| `src/backend/app/models/uploaded_file.py`                | created     | File metadata ORM model         |
| `src/backend/app/models/software_issue_segment.py`       | created     | Segment ORM model               |
| `src/backend/app/repositories/file_repository.py`        | created     | Owner-scoped file queries       |
| `src/backend/app/repositories/segment_repository.py`     | created     | Owner-scoped segment queries    |
| `src/backend/alembic/versions/002_file_domain_tables.py` | created     | File domain migration           |
| `src/backend/tests/unit/test_file_persistence.py`        | created     | Persistence and isolation tests |

---

## 3. Behavior Added

* `upload | parsing | indexing | ready | error` stage enum persisted on files
* Parsed fields stored as JSON text; document type and processing generation supported
* Segments store content, field type, page/line locator, and owner_id
* Repository queries always filter by `owner_id`

---

## 4. Test Results

| Criterion            | Result | Notes                                        |
| -------------------- | ------ | -------------------------------------------- |
| Metadata persistence | PASS   | `pytest tests/unit/test_file_persistence.py` |
| Owner isolation      | PASS   | cross-user get/list returns empty            |
| DB-layer filters     | PASS   | file type + document type filter             |
| Alembic up/down      | PASS   | `002_file_domain_tables`                     |

---

## 5. Known Limitations

* Storage path is internal-only; not exposed via API in this task
* ChromaDB vector linkage deferred to t03

---

## 6. Next Suggested Task

**Next task:** `o03/t02-upload-api-and-validation`
