---
meta:
  type: task
  id: "o00-t13-upload-processing-pipeline"
  title: "Upload processing & indexing pipeline"
  track: "requirement"
  status: "completed"
  complexity: "L"
  estimated_duration: "4-5 days"
  source: "o00 task plan"
  author: human user
  generate: AI Model
  created: "2026-09-02"
  updated: "2026-09-02"
  owner_role: "software-engineer"
refs:
  goal: "docs/formulation/goals/g00-product-goals-roadmap.md"
  objective: "docs/formulation/objectives/o00-software-issue-assistant-product-baseline.md"
  requirements_baseline: "srs"
  specifications:
    - "docs/specs/srs.md"
    - "docs/specs/sds.md"
    - "docs/specs/cas.md"
    - "docs/specs/cis.md"
    - "docs/specs/css.md"
    - "docs/specs/sts.md"
  execution_boundary: "docs/workflow/boundaries/o00-t13-upload-processing-pipeline.md"
  evidence: "docs/workflow/evidence/o00-t13-upload-processing-pipeline.md"
  primary: "docs/workflow/tasks/o00/plan.md"
  related:
    - "docs/design/file_upload.html"
    - "docs/design/file_list.html"
relations:
  depends_on:
    - "docs/workflow/tasks/o00/t12-file-upload-queue.md"
    - "docs/workflow/tasks/o00/t09-llm-provider-model-configuration.md"
    - "docs/workflow/tasks/o00/t02-persistence-retrieval-foundation.md"
  supersedes: []
  superseded_by: null
---

# Task: Upload processing & indexing pipeline

> Implementation Task. Its Execution Task Boundary is separate from all specification Boundaries.

---

## 1. Purpose

After this task, uploaded files move through Upload → Parsing → Indexing → Ready, are decomposed
into evidence chunks mapped to the 15 Problem Trace fields with stable source references, indexed
into ChromaDB, and show RAG field coverage by the three categories (SDS-CMP-006, FR-FILES-003/006).

---

## 2. Boundary

### In Scope

* Four-stage pipeline with observable stage transitions (FR-FILES-003, NFR-PERF-001).
* Problem Trace extraction into chunks mapped to 15 fields; stable chunk/source/location refs.
* Vector indexing via t02 ChromaDB adapter; RAG field-coverage computation (3 categories).
* Unsupported/image-only content produces explicit unsupported state.

### Out of Scope

* Upload intake/queue UI (t12) and file list/detail/delete (t14) — this task drives their state.

---

## 3. Must / Must Not

### Must

* Use the runtime AI adapter from t09 for extraction; honor t10 blocking.
* Keep chunk identifiers stable and traceable to source files (FR-FILES-006, BA-TRACE-001).

### Must Not

* Fabricate field coverage for missing/unsupported content (NFR-REL-001).

## 4. Inputs

| Artifact | Source |
| -------- | ------ |
| Extraction/indexing component | docs/specs/sds.md (SDS-CMP-006) |
| File requirements | docs/specs/srs.md (FR-FILES-003/006, NFR-USE-001) |
| Pipeline architecture | docs/specs/cas.md (CAS-MOD-005) |

## 5. Outputs

| Artifact | Path |
| -------- | ---- |
| Processing pipeline backend | src/backend/files/pipeline/, src/backend/files/extraction/ |
| Coverage UI hooks | src/frontend/src/features/files/ (ready/coverage) |
| Test code | src/backend/tests/test_processing_pipeline.py |
| Execution Task Boundary | docs/workflow/boundaries/o00-t13-upload-processing-pipeline.md |
| Evidence | docs/workflow/evidence/o00-t13-upload-processing-pipeline.md |

## 6. Acceptance Criteria

* [x] Each file transitions through Upload/Parsing/Indexing/Ready with visible progress.
* [x] Documents decompose into evidence chunks mapped to 1+ of the 15 fields; refs stable.
* [x] Ready files show RAG coverage by the three categories with covered/missing semantics.
* [x] Unsupported/image-only content yields an explicit unsupported state, no fabricated coverage.

## 7. Test Plan

```
cd src/backend && pytest tests/test_processing_pipeline.py
```

## 8. Notes

Produces the indexed evidence that t16 retrieval queries; New Issue evidence handoff (t20) reuses it.
