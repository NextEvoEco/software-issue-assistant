---
meta:
  type: task
  id: "o00-t02-persistence-retrieval-foundation"
  title: "Persistence & retrieval foundation"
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
  execution_boundary: "docs/workflow/boundaries/o00-t02-persistence-retrieval-foundation.md"
  evidence: "docs/workflow/evidence/o00-t02-persistence-retrieval-foundation.md"
  primary: "docs/workflow/tasks/o00/plan.md"
  related:
    - "docs/engineering/architecture.md"
relations:
  depends_on:
    - "docs/workflow/tasks/o00/t01-backend-app-skeleton.md"
  supersedes: []
  superseded_by: null
---

# Task: Persistence & retrieval foundation

> Implementation Task. Its Execution Task Boundary is separate from all specification Boundaries.

---

## 1. Purpose

After this task, the backend has SQLite-backed structured persistence abstractions and a
ChromaDB-backed vector retrieval adapter, both behind logical repository/adapter boundaries, so
feature modules never couple directly to physical schemas.

---

## 2. Boundary

### In Scope

* SQLite connection/migration foundation and repository abstraction (CAS-CON-002, CAS-INT-004).
* ChromaDB vector adapter boundary preserving source file/chunk/field references.
* Base data-access patterns for users, files, audit, feedback, New Issue, and LLM config records
  (concrete per-feature schemas are extended by their owning tasks).

### Out of Scope

* Feature domain logic, API endpoints, and UI.
* Extraction/indexing orchestration (t13) — this task provides the adapter it calls.

---

## 3. Must / Must Not

### Must

* Route all structured records through the persistence abstraction (CAS-CON-002).
* Preserve source references in vector representations for traceability (CAS-INT-004, BA-TRACE-001).

### Must Not

* Expose physical schemas to feature modules.
* Persist user conversation transcripts (CAS-CON-004, FR-SEARCH-008).

## 4. Inputs

| Artifact | Source |
| -------- | ------ |
| Backend skeleton | t01 output |
| Data interface | docs/specs/srs.md (FR-DATA-001, CON-DATA-001) |
| Persistence architecture | docs/specs/cas.md (CAS-CON-002, CAS-INT-004) |

## 5. Outputs

| Artifact | Path |
| -------- | ---- |
| Persistence + retrieval foundation | src/backend/persistence/, src/backend/retrieval/ |
| Test code | src/backend/tests/test_persistence_retrieval.py |
| Execution Task Boundary | docs/workflow/boundaries/o00-t02-persistence-retrieval-foundation.md |
| Evidence | docs/workflow/evidence/o00-t02-persistence-retrieval-foundation.md |

## 6. Acceptance Criteria

* [ ] SQLite structured storage initializes and supports CRUD through the repository abstraction.
* [ ] ChromaDB adapter stores and queries vectors while retaining source file/chunk/field refs.
* [ ] Feature modules access data only through abstractions (no direct schema coupling).
* [ ] No mechanism persists conversation transcripts outside feedback/New Issue flows.

## 7. Test Plan

```
cd src/backend && pytest tests/test_persistence_retrieval.py
```

## 8. Notes

Provides the persistence/retrieval contracts consumed by auth, files, search, feedback, and LLM
config tasks.
