---
meta:
  type: task
  id: "o00-t14-file-list-detail-deletion"
  title: "File list, detail & soft deletion"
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
  execution_boundary: "docs/workflow/boundaries/o00-t14-file-list-detail-deletion.md"
  evidence: "docs/workflow/evidence/o00-t14-file-list-detail-deletion.md"
  primary: "docs/workflow/tasks/o00/plan.md"
  related:
    - "docs/design/file_list.html"
relations:
  depends_on:
    - "docs/workflow/tasks/o00/t12-file-upload-queue.md"
    - "docs/workflow/tasks/o00/t13-upload-processing-pipeline.md"
    - "docs/workflow/tasks/o00/t06-audit-logging.md"
  supersedes: []
  superseded_by: null
---

# Task: File list, detail & soft deletion

> Implementation Task. Its Execution Task Boundary is separate from all specification Boundaries.

---

## 1. Purpose

After this task, users browse uploaded files in a list with search/filter, inspect a file in the
right-side detail panel (metadata, RAG coverage, processing timeline), and soft-delete files with
confirmation, a 30-day recovery window, and 90-day purge eligibility (SDS-CMP-005 lifecycle,
FR-FILES-004/007/008).

---

## 2. Boundary

### In Scope

* File persistence of metadata + stored-file/fragment references (FR-FILES-004).
* File list with type/name/size/parsed-field count; search/filter by status/coverage/type.
* Right-side detail panel: metadata, 15-field RAG coverage, processing timeline, delete action.
* Soft deletion with confirmation; 30-day recovery marker; 90-day purge eligibility marker.

### Out of Scope

* Upload intake/queue (t12), pipeline/extraction (t13), the purge scheduler job (t21).

---

## 3. Must / Must Not

### Must

* Keep file detail in the list right-side panel, no separate page (FR-FILES-008).
* Emit delete events to audit (t06); require confirmation.

### Must Not

* Hard-delete within the recovery window.

## 4. Inputs

| Artifact | Source |
| -------- | ------ |
| File lifecycle component | docs/specs/sds.md (SDS-CMP-005) |
| File requirements | docs/specs/srs.md (FR-FILES-004/007/008) |
| File list screen | docs/design/file_list.html |

## 5. Outputs

| Artifact | Path |
| -------- | ---- |
| File list/detail/delete backend | src/backend/files/management/ |
| File list UI | src/frontend/src/features/files/list/ |
| Test code | src/backend/tests/test_file_management.py |
| Execution Task Boundary | docs/workflow/boundaries/o00-t14-file-list-detail-deletion.md |
| Evidence | docs/workflow/evidence/o00-t14-file-list-detail-deletion.md |

## 6. Acceptance Criteria

* [x] File list shows type/name/size/parsed-field count; search/filter work.
* [x] Selecting a file updates the right-side detail panel with metadata, coverage, timeline.
* [x] File metadata persists; fragments retain source references.
* [x] Soft delete requires confirmation; files recover within 30 days; 90-day purge marked.
* [x] Screen matches `file_list.html`.

## 7. Test Plan

```
cd src/backend && pytest tests/test_file_management.py
cd src/frontend && npm test -- features/files/list
```

## 8. Notes

t21 runs the actual purge; delete events flow to t06 audit.
