# Evidence: Document Processing Pipeline

**ID:** o03-e03-document-processing-pipeline
**Task Ref:** `.devflow/tasks/o03/t03-document-processing-pipeline.md`
**Executed By:** Cursor
**Execution Date:** 2026-07-30
**Status:** completed
**UI Design Refs:** not applicable

---

## 1. Summary

Implemented Upload → Parsing → Indexing → Ready background pipeline with format parsers, deterministic field estimation, in-memory vector indexing, status events, and error rollback without partial segments.

---

## 2. Files Changed

| File                                                      | Change Type | Description                            |
| --------------------------------------------------------- | ----------- | -------------------------------------- |
| `src/backend/app/services/parsers/`                       | created     | TXT/MD/PDF/Office parsers              |
| `src/backend/app/services/field_estimator.py`             | created     | Deterministic document/field inference |
| `src/backend/app/services/vector_indexer.py`              | created     | Indexer abstraction + in-memory impl   |
| `src/backend/app/services/file_status_events.py`          | created     | Status pub/sub for SSE                 |
| `src/backend/app/services/file_processing_pipeline.py`    | created     | Stage orchestration                    |
| `tests/data/sample.txt`, `sample.md`                      | created     | Parser fixtures                        |
| `src/backend/tests/unit/test_file_processing_pipeline.py` | created     | Pipeline tests                         |

---

## 3. Behavior Added

* Registered pipeline handler on app startup
* Parsing extracts text with page/line locators
* Successful runs create segments + vectors and mark file `ready`
* Failures roll back segments/vectors and mark file `error`

---

## 4. Test Results

| Criterion             | Result | Notes                      |
| --------------------- | ------ | -------------------------- |
| Text fixture parse    | PASS   | `sample.txt`               |
| Ready flow            | PASS   | segments + vectors created |
| Error rollback        | PASS   | no partial segments        |
| Parser/pipeline tests | PASS   | 3 tests                    |

---

## 5. Known Limitations

* ChromaDB adapter deferred; in-memory indexer used locally
* Field estimation is deterministic fake, not paid LLM provider

---

## 6. Next Suggested Task

**Next task:** `o03/t04-file-status-sse`
