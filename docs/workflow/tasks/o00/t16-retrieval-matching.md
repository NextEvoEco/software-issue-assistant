---
meta:
  type: task
  id: "o00-t16-retrieval-matching"
  title: "Retrieval & matching"
  track: "requirement"
  status: "completed"
  complexity: "M"
  estimated_duration: "2-3 days"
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
  execution_boundary: "docs/workflow/boundaries/o00-t16-retrieval-matching.md"
  evidence: "docs/workflow/evidence/o00-t16-retrieval-matching.md"
  primary: "docs/workflow/tasks/o00/plan.md"
  related:
    - "docs/design/issue_trace_chat.html"
relations:
  depends_on:
    - "docs/workflow/tasks/o00/t13-upload-processing-pipeline.md"
    - "docs/workflow/tasks/o00/t02-persistence-retrieval-foundation.md"
  supersedes: []
  superseded_by: null
---

# Task: Retrieval & matching

> Implementation Task. Its Execution Task Boundary is separate from all specification Boundaries.

---

## 1. Purpose

After this task, the system retrieves relevance-ranked evidence chunks from indexed documents for
a question plus clarification context, returning chunks with source attribution and similarity
information for the answer assembly step (FR-SEARCH-003, CAS-INT-004).

---

## 2. Boundary

### In Scope

* Vector retrieval against ChromaDB using question + clarification context (via t02 adapter).
* Relevance ranking; optional confidence thresholds; source attribution + similarity on results.

### Out of Scope

* Clarification/orchestration (t15) and answer assembly/confidence display (t17).

---

## 3. Must / Must Not

### Must

* Retain source file/chunk/field references and similarity on retrieved chunks (BA-TRACE-001).

### Must Not

* Query outside the persistence/retrieval adapter boundary (CAS-CON-002).

## 4. Inputs

| Artifact | Source |
| -------- | ------ |
| Retrieval requirement | docs/specs/srs.md (FR-SEARCH-003) |
| Retrieval/extraction components | docs/specs/sds.md (SDS-CMP-006/007) |
| Persistence/retrieval contract | docs/specs/cas.md (CAS-INT-004) |

## 5. Outputs

| Artifact | Path |
| -------- | ---- |
| Retrieval service backend | src/backend/search/retrieval/ |
| Test code | src/backend/tests/test_retrieval.py |
| Execution Task Boundary | docs/workflow/boundaries/o00-t16-retrieval-matching.md |
| Evidence | docs/workflow/evidence/o00-t16-retrieval-matching.md |

## 6. Acceptance Criteria

* [x] Retrieval uses the current question plus provided clarification context.
* [x] Retrieved chunks include source attribution and similarity information.
* [x] Results are relevance-ranked; optional thresholds apply.

## 7. Test Plan

```
cd src/backend && pytest tests/test_retrieval.py
```

## 8. Notes

Consumes t13 indexed evidence; feeds t17 answer assembly.
