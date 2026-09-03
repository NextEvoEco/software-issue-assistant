---
meta:
  type: task
  id: "o00-t20-new-issue-enrichment"
  title: "New Issue creation & enrichment"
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
  execution_boundary: "docs/workflow/boundaries/o00-t20-new-issue-enrichment.md"
  evidence: "docs/workflow/evidence/o00-t20-new-issue-enrichment.md"
  primary: "docs/workflow/tasks/o00/plan.md"
  related:
    - "docs/design/feedback_history.html"
    - "docs/design/issue_trace_chat.html"
relations:
  depends_on:
    - "docs/workflow/tasks/o00/t17-structured-answer-trace.md"
    - "docs/workflow/tasks/o00/t19-ai-self-evaluation-history.md"
    - "docs/workflow/tasks/o00/t13-upload-processing-pipeline.md"
  supersedes: []
  superseded_by: null
---

# Task: New Issue creation & enrichment

> Implementation Task. Its Execution Task Boundary is separate from all specification Boundaries.

---

## 1. Purpose

After this task, users create a New Issue from an answer capturing the 15 Problem Trace fields in
three categories plus source query, related answer, and linked evidence; it is confirmed with an
ID, appears in Feedback History, and becomes retrievable Issue evidence (SDS-CMP-009 enrichment,
CAS-MOD-007, FR-FEEDBACK-006/007/008, BA-FEEDBACK-001).

---

## 2. Boundary

### In Scope

* New Issue modal: 15 fields (3 categories) + source query + related answer + linked evidence;
  document type `Issue`; no type/severity/status/source fields (FR-FEEDBACK-006).
* Creation confirmation with issue ID (FR-FEEDBACK-007).
* Feedback History: view feedback + New Issue records; filter by creator/fields/status/search;
  open count, fields captured; detail with issue ID/document type/RAG coverage (FR-FEEDBACK-008).
* Enrichment-to-evidence handoff: validated New Issue becomes retrievable via t13 indexing.

### Out of Scope

* Chat History summaries (t19); rating input (t18).

---

## 3. Must / Must Not

### Must

* Reuse the same 3 RAG categories as answers/file coverage (NFR-USE-001).
* Hand validated Issue records to the extraction/indexing boundary (BA-FEEDBACK-001).

### Must Not

* Require `type`/`severity`/`status`/`source` fields on New Issue.

## 4. Inputs

| Artifact | Source |
| -------- | ------ |
| Feedback/enrichment component | docs/specs/sds.md (SDS-CMP-009), cas (CAS-MOD-007) |
| Feedback requirements | docs/specs/srs.md (FR-FEEDBACK-006/007/008, BA-FEEDBACK-001) |
| Feedback history screen | docs/design/feedback_history.html |

## 5. Outputs

| Artifact | Path |
| -------- | ---- |
| New Issue + history backend | src/backend/feedback/issues/ |
| New Issue + Feedback History UI | src/frontend/src/features/feedback/issues/ |
| Test code | src/backend/tests/test_new_issue.py |
| Execution Task Boundary | docs/workflow/boundaries/o00-t20-new-issue-enrichment.md |
| Evidence | docs/workflow/evidence/o00-t20-new-issue-enrichment.md |

## 6. Acceptance Criteria

* [x] Users open New Issue from chat; modal limited to 15 fields + source query/answer/evidence.
* [x] New Issue uses document type `Issue`; no type/severity/status/source required.
* [x] Creation confirms with an ID; record appears in Feedback History with filters/summary/detail.
* [x] Validated New Issue becomes retrievable Issue evidence; screen matches `feedback_history.html`.

## 7. Test Plan

```
cd src/backend && pytest tests/test_new_issue.py
cd src/frontend && npm test -- features/feedback/issues
```

## 8. Notes

Closes the knowledge-enrichment loop; reuses t13 indexing for the created Issue document.
