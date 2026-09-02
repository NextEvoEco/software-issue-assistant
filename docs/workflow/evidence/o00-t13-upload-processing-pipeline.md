---
meta:
  type: evidence
  id: "o00-t13-upload-processing-pipeline"
  title: "Upload processing & indexing pipeline"
  track: "requirement"
  status: "completed"
  author: human user
  generate: AI Model
  owner_role: "quality-engineer"
  executed_by: "Claude Code"
  execution_date: "2026-09-02"
  execution_time: "2026-09-02 16:00-16:20 +08:00"
  created: "2026-09-02"
  updated: "2026-09-02"
refs:
  goal: "docs/formulation/goals/g00-product-goals-roadmap.md"
  objective: "docs/formulation/objectives/o00-software-issue-assistant-product-baseline.md"
  requirements_baseline: "srs"
  task: "docs/workflow/tasks/o00/t13-upload-processing-pipeline.md"
  execution_boundary: "docs/workflow/boundaries/o00-t13-upload-processing-pipeline.md"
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
    - "docs/design/file_list.html"
relations:
  supersedes: []
  superseded_by: null
---

# Evidence: Upload processing & indexing pipeline

---

## 1. Summary

Implemented and verified the `t13` processing/indexing boundary (stage `S08`). A queue item is
advanced through Parsing → Indexing → Ready; document content is decomposed into evidence chunks
mapped to the 15 Problem Trace RAG fields; chunks are indexed into the vector store with stable
source references (`source_file_id`, `chunk_id`, `field_name`); and RAG field coverage is computed
by the three fixed categories. Unsupported or image-only content (no extractable text) yields an
explicit error state with no fabricated coverage. Processing honors the centralized LLM blocking
(`t10`). The upload screen now exposes a covered/missing RAG field breakdown for Ready files.

---

## 2. Files Changed

| File | Change Type | Description |
| ---- | ----------- | ----------- |
| `src/backend/files/pipeline.py` | created | RAG categories/fields, heuristic extractor, hashing embedder, ProcessingService. |
| `src/backend/files/router.py` | modified | Added `/api/files/{id}/process` and `/api/files/{id}/coverage`. |
| `src/backend/files/__init__.py` | modified | Exported ProcessingService. |
| `src/backend/app/main.py` | modified | Wired ProcessingService (with vector store) into the files router. |
| `src/backend/tests/test_processing_pipeline.py` | created | Ready+coverage, coverage endpoint, unsupported, blocked tests. |
| `src/frontend/src/features/files/upload/FileUploadScreen.tsx` | modified | Show-fields toggle + 15-field 3-category covered/missing panel. |
| `src/frontend/src/features/files/upload/__tests__/coverage.test.tsx` | created | Coverage-display test (3 categories, 15 fields, text status). |

---

## 3. Behavior Added

* `POST /api/files/{id}/process` advances the queue item Parsing → Indexing → Ready, extracts RAG
  fields from labeled content, indexes each covered field as a fragment + vector document, and
  returns coverage `{total: 15, covered, categories}`.
* Evidence chunks keep stable `chunk_id` (`{item_id}:{field}`) and source references for traceability.
* `GET /api/files/{id}/coverage` reports covered/missing per field within the three categories.
* Empty / unsupported (image-only) content sets the item to `error` and returns `422`
  `unsupported_file` with no fabricated coverage.
* Processing is refused (`409` `llm_unconfigured_blocked`) when no valid LLM configuration.

---

## 4. Test Results

### Acceptance Criteria Verification

| Criterion | Result | Notes |
| --------- | ------ | ----- |
| Each file transitions through Upload/Parsing/Indexing/Ready with visible progress. | PASS | `test_processing_reaches_ready_with_field_coverage` (stage=ready, progress=100). |
| Documents decompose into evidence chunks mapped to 1+ of the 15 fields; refs stable. | PASS | Fragments + vector docs keyed by stable `{item_id}:{field}` chunk ids. |
| Ready files show RAG coverage by the three categories with covered/missing semantics. | PASS | Coverage endpoint + frontend panel; `test_coverage_endpoint_reports_covered_and_missing_fields`. |
| Unsupported/image-only content yields an explicit unsupported state, no fabricated coverage. | PASS | `test_unsupported_or_empty_content_is_marked_error` (stage=error, 422). |

### Test Output

```text
cd src/backend && pytest tests/test_processing_pipeline.py
4 passed

cd src/backend && pytest
50 passed

cd src/frontend && npm test -- --run features/files/upload
5 passed

cd src/frontend && npm run build
built
```

### UI Design Verification

| Design Reference | State / Check | Result | Notes |
| ---------------- | ------------- | ------ | ----- |
| `docs/design/file_upload.html` | Ready shows n/15 parsed fields | PASS | Queue shows `Ready for Search · n / 15 fields parsed`. |
| `docs/design/file_list.html` | 15-field, 3-category covered/missing | PASS | Coverage panel lists all 15 fields grouped by the three categories with text status. |

---

## 5. Known Limitations

* Extraction uses a deterministic label-based heuristic; the runtime AI adapter (`t09`) performs
  richer extraction in production. The embedding uses a deterministic hashing placeholder until a
  real embedding model is configured.
* The vector store defaults to an in-memory backend when ChromaDB is not installed (dev/test);
  production uses the ChromaDB adapter.
* Content is supplied to `/process` explicitly (t12 registers metadata only); wiring upload bytes to
  automatic processing is an integration concern beyond this task boundary.

---

## 6. Next Suggested Task

**Next task:** stage `S09` (`t14` file list/detail/deletion, `t16` retrieval & matching) from
`docs/workflow/tasks/o00/plan.md`.
