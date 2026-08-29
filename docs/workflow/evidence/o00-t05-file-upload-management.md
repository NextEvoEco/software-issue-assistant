---
meta:
  type: evidence
  id: 'o00-t05-file-upload-management'
  title: 'File Upload, Problem Trace Extraction, and File Management'
  track: 'requirement'
  status: 'completed'
  author: human user
  generate: AI Model
  owner_role: 'quality-engineer'
  executed_by: 'Cursor (Grok 4.6)'
  execution_date: '2026-08-29'
  execution_time: '07:46-08:00 (UTC+8), approx. 14m'
  created: '2026-08-29'
  updated: '2026-08-29'
refs:
  goal: 'docs/formulation/goals/g00-product-goals-roadmap.md'
  objective: 'docs/formulation/objectives/o00-software-issue-assistant-product-baseline.md'
  requirements_baseline: 'srs'
  task: 'docs/workflow/tasks/o00/t05-file-upload-management.md'
  execution_boundary: 'docs/workflow/boundaries/o00-t05-file-upload-management.md'
  specifications:
    - 'docs/specs/srs.md'
    - 'docs/specs/sds.md'
    - 'docs/specs/sts.md'
    - 'docs/specs/cas.md'
    - 'docs/specs/cis.md'
    - 'docs/specs/css.md'
  primary: 'docs/workflow/tasks/o00/t05-file-upload-management.md'
  related:
    - 'docs/workflow/tasks/o00/plan.md'
    - 'docs/design/file_upload.html'
    - 'docs/design/file_list.html'
    - 'docs/workflow/evidence/o00-t04-personal-settings.md'
relations:
  supersedes: []
  superseded_by: null
---

# Evidence: File Upload, Problem Trace Extraction, and File Management

---

## 1. Summary

T05 added the file lifecycle: picker or drag/drop upload with a required document type, a
synchronous Upload → Parsing → Indexing → Ready pipeline, heuristic Problem Trace extraction
into 15 fields / three categories, local file bytes plus SQLite metadata and chunks, and a
Chroma `evidence_chunks` collection using explicit hash embeddings (no default embedding-model
download). The file list supports search/filter and a right-side detail panel; soft delete
needs confirmation, stays recoverable for 30 days, and purges content plus index after 90 days.
Verification is 165 passing backend tests (18 skipped by design), 57 passing frontend tests, and
9 passing Playwright specs covering `STS-TC-E2E-004`, with ruff, mypy `strict`, ESLint,
TypeScript `strict`, Prettier, and a production Vite build all clean.

---

## 2. Files Changed

### Backend

| File                                                 | Change Type | Description                                                                 |
| ---------------------------------------------------- | ----------- | --------------------------------------------------------------------------- |
| `src/backend/app/domain/files.py`                    | created     | Document types, lifecycle, 15-field coverage, 20 MB validation.             |
| `src/backend/app/domain/extraction.py`               | created     | Heading/label heuristic extractor with source-file + location refs.         |
| `src/backend/app/adapters/document_parser.py`        | created     | Markdown/TXT decode; PDF `Tj` text; DOCX zip+XML.                           |
| `src/backend/app/adapters/contracts.py`              | modified    | `VectorIndex.upsert_chunks` / `delete_by_file`.                             |
| `src/backend/app/adapters/vector_index.py`           | modified    | Hash embeddings; `evidence_chunks` collection.                              |
| `src/backend/app/persistence/schema.py`              | modified    | `uploaded_files` and `evidence_chunks`.                                     |
| `src/backend/app/persistence/file_repository.py`     | created     | File metadata, coverage filters, chunk replace.                             |
| `src/backend/app/services/file_lifecycle.py`         | created     | Intake, list, cancel, soft delete, recover, purge.                          |
| `src/backend/app/api/routes/files.py`                | created     | `/api/files` multipart upload, list, detail, cancel, delete, recover.       |
| `src/backend/app/api/router.py`                      | modified    | Mounted files router.                                                       |
| `src/backend/app/api/dependencies.py`                | modified    | Composition root for file lifecycle.                                        |
| `src/backend/app/domain/audit.py`                    | modified    | `FILE_DELETED`, `FILE_RECOVERED`, `FILE_PURGED`.                            |
| `src/backend/tests/e2e_seed.py`                      | modified    | Clears `uploaded_files` and `evidence_chunks` between Playwright runs.      |

### Frontend

| File                                                      | Change Type | Description                                              |
| --------------------------------------------------------- | ----------- | -------------------------------------------------------- |
| `src/frontend/features/files/FileUploadPage.tsx`          | created     | Queue, types, stepper, coverage toggle per design.       |
| `src/frontend/features/files/FileListPage.tsx`            | created     | Filters, table, drawer, delete confirmation.             |
| `src/frontend/features/files/filesApi.ts`                 | created     | Typed files client.                                      |
| `src/frontend/app/routes.tsx`                             | modified    | `/upload` and `/files`.                                  |
| `src/frontend/app/layouts/navigationDestinations.ts`      | modified    | Files and Upload rail entries.                           |
| `src/frontend/app/styles/global.css`                      | modified    | Upload queue, list table, drawer.                        |
| `src/frontend/shared/ui/components.css`                   | modified    | Dialog `z-index` above the file drawer.                  |
| `src/frontend/e2e/files.spec.ts`                          | created     | `STS-TC-E2E-004`.                                        |

### Tests

| File                                                      | Change Type | Description                                              |
| --------------------------------------------------------- | ----------- | -------------------------------------------------------- |
| `src/backend/tests/test_file_lifecycle.py`                | created     | `STS-TC-UNIT-004`.                                       |
| `src/backend/tests/test_file_intake.py`                   | created     | `STS-TC-INT-003` and file half of `STS-TC-INT-006`.      |
| `src/frontend/features/files/FileUploadPage.test.tsx`     | created     | Type required, ready coverage, hide/show fields.         |
| `src/frontend/features/files/FileListPage.test.tsx`       | created     | Detail panel and delete confirmation.                    |

---

## 3. Behavior Added

* Authenticated users upload `.md` / `.txt` / `.pdf` / `.docx` files up to 20 MB after choosing a
  document type (Ticket, Log, Wiki, Meeting Notes, Bug Report, Changelog, Issue, Other).
* The upload queue shows name, size, progress, Upload/Parsing/Indexing/Ready stages, cancel while
  in flight, and Ready items with `N / 15 fields parsed` plus hide/show field chips.
* Ready files persist bytes on local storage, metadata and fragments in SQLite, and vector refs in
  Chroma; each chunk keeps `source_file` and `location`.
* Oversized, unsupported, empty, and image-only/scanned PDFs are rejected with a stated message.
* The file list searches/filters by status, field-coverage count, and document type; selecting a
  row opens a right-side detail panel (not a separate page).
* Delete requires confirmation; the file is recoverable for 30 days and content plus index are
  purged after 90 days. Delete/recover/purge are audited.

---

## 4. Test Results

### Acceptance Criteria Verification

| Criterion                                                                                         | Result | Notes                                                                 |
| ------------------------------------------------------------------------------------------------- | ------ | --------------------------------------------------------------------- |
| Picker or drag/drop; required document type; matches `file_upload.html`                           | PASS   | Drop zone, type radios, Vitest + Playwright.                          |
| Queue shows name, size, progress, stage, errors; cancel in flight; Ready remove + field toggle    | PASS   | Queue UI; Cancel / Remove / Hide fields; `N / 15 fields parsed`.      |
| Visible Upload → Parsing → Indexing → Ready; 15 fields, three categories, green/grey coverage     | PASS   | Stepper on Ready; coverage chips covered/missing.                     |
| Bytes in local storage; metadata in SQLite; fragments keep source-file refs                       | PASS   | `test_file_intake.py` storage + chunk `source_file`.                  |
| Markdown/TXT/PDF/DOCX ≤ 20 MB accepted; oversized/unsupported/scanned PDF rejected clearly        | PASS   | Domain validation + image-only PDF + DOCX adapter test.               |
| List search/filter by status, coverage, type; right-side detail panel per `file_list.html`        | PASS   | Filters + drawer; Playwright opens details.                           |
| Delete confirmation; 30-day recover; 90-day purge of content and index                            | PASS   | Dialog + recover/purge integration + audit events.                    |

### STS Coverage

| Trace ID          | Implementing file                                                         | Result |
| ----------------- | ------------------------------------------------------------------------- | ------ |
| `STS-TC-UNIT-004` | `test_file_lifecycle.py`                                                  | PASS   |
| `STS-TC-INT-003`  | `test_file_intake.py` (`test_intake_reaches_ready_...`)                   | PASS   |
| `STS-TC-INT-006`  | `test_file_intake.py` (`test_deleted_file_is_recoverable_then_purged_...`) file half; T03 owns audit 90-day prune | PASS |
| `STS-TC-E2E-004`  | `src/frontend/e2e/files.spec.ts`                                          | PASS   |

### Test Output

```
$ .venv/Scripts/python -m pytest
165 passed, 18 skipped in 18.24s

$ .venv/Scripts/python -m ruff check src/backend
All checks passed!
$ .venv/Scripts/python -m mypy
Success: no issues found in 51 source files

$ npm test
 Test Files  15 passed (15)
      Tests  57 passed (57)

$ npx playwright test
  9 passed (18.4s)

$ npm run lint && npm run typecheck && npm run format:check && npm run build
(no errors; Vite production build succeeded)
```

### UI Design Verification

| Design Reference                 | State / Check                                                                                          | Result | Evidence / Notes                                      |
| -------------------------------- | ------------------------------------------------------------------------------------------------------ | ------ | ----------------------------------------------------- |
| `docs/design/file_upload.html`   | Drop zone, document-type radios, queue stepper, `N / 15 fields parsed`, three-category chips           | PASS   | `FileUploadPage.test.tsx` + Playwright                |
| `docs/design/file_list.html`     | Search/status/fields/type filters, row opens drawer, coverage, delete control                          | PASS   | `FileListPage.test.tsx` + Playwright                  |
| `docs/design/file_list.html`     | Delete confirmation dialog above the drawer                                                            | PASS   | Dialog `z-index: 40`; Playwright click succeeded      |

Intentional deviation: document-type radios sit immediately below the drop zone rather than
inside it, so type controls are not nested buttons inside the drop-zone control.

---

## 5. Known Limitations

* **Pipeline is synchronous in one request.** The queue shows Upload as active during the fetch,
  then jumps to Ready with all four stages complete. Cancel during the first request aborts the
  client fetch; a server-side cancel applies if a file id already exists.
* **Extraction is heuristic (headings / `field_id:` labels), not an OpenAI call.** Tests and E2E
  do not require a configured AI provider. T06 may replace or wrap this at the composition root.
* **PDF text uses simple `Tj` extraction.** Image-only/scanned PDFs with no text operators are
  rejected; complex encodings may under-extract.
* **Admin list sees every file; non-admin list is owner-scoped.** Get/delete of another user's
  file is denied for non-admins.
* **Chroma emits a deprecation warning** that `HashEmbeddingFunction` has no `is_legacy` attribute.
  Hash embeddings are still used; no default ONNX model is downloaded.

---

## 6. Next Suggested Task

**Next task:** `T06 problem-trace-search-answer` — Problem Trace search, clarification, and
structured answers (`docs/workflow/tasks/o00/t06-problem-trace-search-answer.md`).

**Context:** Consume T05 chunks and the `evidence_chunks` collection. Keep hash embeddings (or
an explicit embedding function) so tests never download Chroma's default model. Do not invent
search UI patterns that already exist in `docs/design/issue_trace_chat.html`. Keep using
`.venv\Scripts\python.exe`.
