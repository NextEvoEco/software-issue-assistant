---
meta:
  type: evidence
  id: "o00-t12-file-upload-queue"
  title: "File upload & queue"
  track: "requirement"
  status: "completed"
  author: human user
  generate: AI Model
  owner_role: "quality-engineer"
  executed_by: "Claude Code"
  execution_date: "2026-09-02"
  execution_time: "2026-09-02 15:30-15:55 +08:00"
  created: "2026-09-02"
  updated: "2026-09-02"
refs:
  goal: "docs/formulation/goals/g00-product-goals-roadmap.md"
  objective: "docs/formulation/objectives/o00-software-issue-assistant-product-baseline.md"
  requirements_baseline: "srs"
  task: "docs/workflow/tasks/o00/t12-file-upload-queue.md"
  execution_boundary: "docs/workflow/boundaries/o00-t12-file-upload-queue.md"
  specifications:
    - "docs/specs/srs.md"
    - "docs/specs/sds.md"
    - "docs/specs/cas.md"
    - "docs/specs/cis.md"
    - "docs/specs/css.md"
    - "docs/specs/sts.md"
  primary: "docs/workflow/tasks/o00/plan.md"
  related:
    - "docs/design/file_upload.html"
relations:
  supersedes: []
  superseded_by: null
---

# Evidence: File upload & queue

---

## 1. Summary

Implemented and verified the `t12` upload-intake boundary (stage `S07`). The backend registers
uploads with a required document type (8 types), validates format (Markdown/TXT/PDF/DOCX) and the
20 MB size limit, manages a queue with lifecycle stages and cancellation, and blocks uploads as a
whole when the centralized LLM determination (`t10`) reports no valid configuration. A frontend
upload screen provides a drag/drop-or-choose area, document-type selection, an upload queue with
stage/progress and cancel, and clear validation/blocked messages, aligned to
`docs/design/file_upload.html`. Parsing/indexing itself is `t13`.

---

## 2. Files Changed

| File | Change Type | Description |
| ---- | ----------- | ----------- |
| `src/backend/files/__init__.py` | created | Files module export. |
| `src/backend/files/models.py` | created | DocumentType (8), UploadStage, supported formats, 20 MB limit, QueueItem. |
| `src/backend/files/service.py` | created | Register/validate/queue/cancel; honors `t10` blocking. |
| `src/backend/files/router.py` | created | `/api/files/upload`, `/queue`, `/queue/{id}/cancel`. |
| `src/backend/app/core/errors.py` | modified | Added `ERROR_STATUS_MAP` + `app_error_to_response` (unsupported_file→422, llm_unconfigured_blocked→409). |
| `src/backend/app/main.py` | modified | Wired FileUploadService + router; use status-mapped error handler. |
| `src/backend/pyproject.toml` | modified | Added `files*` to package discovery. |
| `src/backend/tests/test_file_upload.py` | created | Upload/queue/cancel, unsupported/oversize, blocked tests. |
| `src/frontend/src/features/files/upload/FileUploadScreen.tsx` | created | Upload + queue screen. |
| `src/frontend/src/features/files/upload/__tests__/upload.test.tsx` | created | Upload/cancel, validation, blocked tests. |
| `src/frontend/src/app/AppShell.tsx` | modified | Mounted the file upload screen on the Files route. |

---

## 3. Behavior Added

* `POST /api/files/upload` validates document type + format + size, checks blocking, and returns a
  queue item at stage `uploading`.
* `GET /api/files/queue` lists queue items; `POST /api/files/queue/{id}/cancel` cancels an
  in-progress item (`uploading`/`parsing`/`indexing`).
* Unsupported extensions and files over 20 MB are rejected with clear messages (`422`,
  `unsupported_file`).
* With no valid LLM configuration, upload is refused before entering the pipeline (`409`,
  `llm_unconfigured_blocked`) with reasons and an admin-contact path.

---

## 4. Test Results

### Acceptance Criteria Verification

| Criterion | Result | Notes |
| --------- | ------ | ----- |
| Users upload single/multiple files and pick a document type; screen matches `file_upload.html`. | PASS | Backend multi-upload + type; frontend upload screen with document-type select. |
| Queue shows stage and progress; in-progress items can cancel. | PASS | Queue lists stage/progress; cancel flips in-progress → cancelled. |
| Markdown/TXT/PDF/DOCX ≤ 20 MB accepted; oversize/unsupported rejected with clear messages. | PASS | `test_unsupported_format_and_oversize_are_rejected`; frontend validation messages. |
| When no valid LLM config, upload is blocked with reason before entering the pipeline. | PASS | `test_upload_is_blocked_without_valid_llm_configuration` (409). |

### Test Output

```text
cd src/backend && pytest tests/test_file_upload.py
3 passed

cd src/backend && pytest
46 passed

cd src/frontend && npm test -- --run features/files/upload
3 passed

cd src/frontend && npm run build
built
```

### UI Design Verification

| Design Reference | State / Check | Result | Notes |
| ---------------- | ------------- | ------ | ----- |
| `docs/design/file_upload.html` | Drop/choose area + document type | PASS | Dropzone with file name/size/type controls. |
| `docs/design/file_upload.html` | Upload queue with stages + cancel | PASS | Queue table shows stage/progress and cancel for in-progress; Ready shows n/15 fields. |

---

## 5. Known Limitations

* Actual parsing/indexing and RAG field extraction are `t13`; this task registers uploads and
  manages queue state only. Stages beyond `uploading` are advanced by `t13`.
* The blocking check consumes `t10`'s shared determination; the runtime provider probe is faked in
  tests.

---

## 6. Next Suggested Task

**Next task:** `t13` (upload processing & indexing pipeline), which advances queue items through
parsing/indexing/ready and computes RAG field coverage.
