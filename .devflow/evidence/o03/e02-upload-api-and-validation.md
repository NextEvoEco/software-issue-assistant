# Evidence: Upload API and Validation

**ID:** o03-e02-upload-api-and-validation
**Task Ref:** `.devflow/tasks/o03/t02-upload-api-and-validation.md`
**Executed By:** Cursor
**Execution Date:** 2026-07-30
**Status:** completed
**UI Design Refs:** not applicable

---

## 1. Summary

Implemented `POST /api/files` multipart upload with content-based validation, owner-scoped metadata persistence, local file storage, and one-time background job enqueue per uploaded file.

---

## 2. Files Changed

| File                                                    | Change Type | Description                             |
| ------------------------------------------------------- | ----------- | --------------------------------------- |
| `src/backend/app/services/file_validation.py`           | created     | Size/format/batch validation from bytes |
| `src/backend/app/services/file_storage.py`              | created     | Async local file persistence            |
| `src/backend/app/services/file_upload_service.py`       | created     | Upload orchestration                    |
| `src/backend/app/services/file_job_service.py`          | created     | Idempotent processing enqueue           |
| `src/backend/app/api/v1/endpoints/files.py`             | created     | Upload route                            |
| `src/backend/app/schemas/files.py`                      | created     | Upload response schema                  |
| `src/backend/tests/unit/test_file_validation.py`        | created     | Validation unit tests                   |
| `src/backend/tests/integration/test_file_upload_api.py` | created     | Upload API integration tests            |

---

## 3. Behavior Added

* Authenticated multipart upload for up to 5 files, 20 MB each
* Content sniffing for PDF, Office Open XML, TXT, and MD (does not trust client MIME)
* Rejects entire batch on any validation failure with per-file messages
* Persists metadata and stores bytes under `UPLOAD_DIR/{owner_id}/`
* Enqueues one background job per accepted file

---

## 4. Test Results

| Criterion           | Result | Notes                 |
| ------------------- | ------ | --------------------- |
| Single/multi upload | PASS   | integration tests     |
| Auth required       | PASS   | 401 without token     |
| Unsupported format  | PASS   | 400 with detail       |
| Content validation  | PASS   | fake PDF rejected     |
| Job enqueue once    | PASS   | idempotent queue test |

---

## 5. Known Limitations

* Background processor is a stub until O03/t03
* Office formats validated via ZIP structure only

---

## 6. Next Suggested Task

**Next task:** `o03/t03-document-processing-pipeline`
