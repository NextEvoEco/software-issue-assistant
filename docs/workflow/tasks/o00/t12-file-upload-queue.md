---
meta:
  type: task
  id: "o00-t12-file-upload-queue"
  title: "File upload & queue"
  track: "requirement"
  status: "completed"
  complexity: "M"
  estimated_duration: "3 days"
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
  execution_boundary: "docs/workflow/boundaries/o00-t12-file-upload-queue.md"
  evidence: "docs/workflow/evidence/o00-t12-file-upload-queue.md"
  primary: "docs/workflow/tasks/o00/plan.md"
  related:
    - "docs/design/file_upload.html"
relations:
  depends_on:
    - "docs/workflow/tasks/o00/t02-persistence-retrieval-foundation.md"
    - "docs/workflow/tasks/o00/t03-frontend-app-shell.md"
    - "docs/workflow/tasks/o00/t05-authorization-protected-routes.md"
    - "docs/workflow/tasks/o00/t10-llm-test-connection-blocking.md"
  supersedes: []
  superseded_by: null
---

# Task: File upload & queue

> Implementation Task. Its Execution Task Boundary is separate from all specification Boundaries.

---

## 1. Purpose

After this task, users upload one or more documents via picker or drag/drop, pick a document type,
and watch an upload queue with per-file stage and progress — with format/size validation and the
LLM-blocked state honored when no valid LLM config exists (SDS-CMP-005 intake, FR-FILES-001/002/005).

---

## 2. Boundary

### In Scope

* File picker + drag/drop, single/multi upload, required document type selection (8 types).
* Upload queue: pending/uploading/parsing/indexing/ready/error, name/size/progress/stage/error.
* Cancellation for in-progress items; format + 20MB size validation with unsupported messaging.
* Blocked state when t10 determination says no valid LLM config; upload screen per `file_upload.html`.

### Out of Scope

* Parsing/indexing/extraction (t13) and file list/detail/delete (t14) — queue reflects their state.

---

## 3. Must / Must Not

### Must

* Accept Markdown/TXT/PDF/DOCX ≤ 20MB; reject others with clear messages (FR-FILES-005).
* Honor centralized LLM blocking from t10 (FR-LLM-008), not reimplement it.

### Must Not

* Begin processing when the workflow is blocked by missing LLM config.

## 4. Inputs

| Artifact | Source |
| -------- | ------ |
| File intake component | docs/specs/sds.md (SDS-CMP-005, SDS-FLOW-002) |
| File requirements | docs/specs/srs.md (FR-FILES-001/002/005) |
| Upload screen | docs/design/file_upload.html |

## 5. Outputs

| Artifact | Path |
| -------- | ---- |
| Upload intake backend | src/backend/files/intake/ |
| Upload + queue UI | src/frontend/src/features/files/upload/ |
| Test code | src/backend/tests/test_file_upload.py |
| Execution Task Boundary | docs/workflow/boundaries/o00-t12-file-upload-queue.md |
| Evidence | docs/workflow/evidence/o00-t12-file-upload-queue.md |

## 6. Acceptance Criteria

* [x] Users upload single/multiple files and pick a document type; screen matches `file_upload.html`.
* [x] Queue shows stage and progress; in-progress items can cancel.
* [x] Markdown/TXT/PDF/DOCX ≤ 20MB accepted; oversize/unsupported rejected with clear messages.
* [x] When no valid LLM config, upload is blocked with reason before entering the pipeline.

## 7. Test Plan

```
cd src/backend && pytest tests/test_file_upload.py
cd src/frontend && npm test -- features/files/upload
```

## 8. Notes

Hands accepted files to t13 pipeline; queue reflects t13/t14 lifecycle states.
