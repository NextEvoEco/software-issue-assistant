---
meta:
  type: evidence
  id: "o00-t02-persistence-retrieval-foundation"
  title: "Persistence & retrieval foundation"
  track: "requirement"
  status: "completed"
  author: human user
  generate: AI Model
  owner_role: "quality-engineer"
  executed_by: "Codex"
  execution_date: "2026-09-02"
  execution_time: "2026-09-02 13:00-13:37 +08:00"
  created: "2026-09-02"
  updated: "2026-09-02"
refs:
  goal: "docs/formulation/goals/g00-product-goals-roadmap.md"
  objective: "docs/formulation/objectives/o00-software-issue-assistant-product-baseline.md"
  requirements_baseline: "srs"
  task: "docs/workflow/tasks/o00/t02-persistence-retrieval-foundation.md"
  execution_boundary: "docs/workflow/boundaries/o00-t02-persistence-retrieval-foundation.md"
  specifications:
    - "docs/specs/srs.md"
    - "docs/specs/sds.md"
    - "docs/specs/cas.md"
    - "docs/specs/cis.md"
    - "docs/specs/css.md"
    - "docs/specs/sts.md"
  primary: "docs/workflow/tasks/o00/plan.md"
  related:
    - "docs/engineering/architecture.md"
    - "docs/engineering/stack.md"
    - "docs/engineering/testing.md"
relations:
  supersedes: []
  superseded_by: null
---

# Evidence: Persistence & retrieval foundation

---

## 1. Summary

Implemented the `t02` backend persistence and retrieval foundation under `src/backend/`.
SQLite structured storage now goes through a repository abstraction with CRUD operations and a
guard against conversation transcript persistence. Vector retrieval now goes through a
`ChromaVectorStore` adapter contract that preserves source file, chunk, and Problem Trace field
references; tests inject the deterministic in-memory backend while the adapter can use ChromaDB
when available in the runtime environment.

---

## 2. Files Changed

| File                                                              | Change Type | Description                                                                                              |
| ----------------------------------------------------------------- | ----------- | -------------------------------------------------------------------------------------------------------- |
| `src/backend/app/persistence/__init__.py`                         | created     | Exports persistence foundation types.                                                                    |
| `src/backend/app/persistence/database.py`                         | created     | SQLite connection and schema initialization boundary.                                                    |
| `src/backend/app/persistence/repositories.py`                     | created     | Collection-scoped SQLite repository with CRUD and transcript persistence guard.                          |
| `src/backend/app/retrieval/__init__.py`                           | created     | Exports retrieval adapter types.                                                                         |
| `src/backend/app/retrieval/vector_store.py`                       | created     | Chroma-compatible vector adapter, in-memory backend, source references, and query result model.          |
| `src/backend/pyproject.toml`                                      | modified    | Added the optional `vector` dependency extra for ChromaDB runtime support.                               |
| `src/backend/tests/test_persistence_retrieval.py`                 | created     | Tests for repository CRUD, transcript blocking, vector query ranking, and source reference preservation. |
| `docs/workflow/tasks/o00/t02-persistence-retrieval-foundation.md` | modified    | Marked task status as completed.                                                                         |

---

## 3. Behavior Added

* SQLite structured storage initializes a `records` table and supports upsert/get/list/delete
  through `SQLiteRepository`.
* Repository calls reject conversation transcript collections so normal search conversations are
  not persisted by this foundation.
* Vector documents retain `source_file_id`, `chunk_id`, and `field_name` references.
* Vector query returns ranked results with preserved source references through the adapter
  contract.

---

## 4. Test Results

### Acceptance Criteria Verification

| Criterion                                                                                   | Result | Notes                                                                                                                         |
| ------------------------------------------------------------------------------------------- | ------ | ----------------------------------------------------------------------------------------------------------------------------- |
| SQLite structured storage initializes and supports CRUD through the repository abstraction. | PASS   | Verified with a temporary SQLite database and `SQLiteRepository`.                                                             |
| ChromaDB adapter stores and queries vectors while retaining source file/chunk/field refs.   | PASS   | Verified through the adapter contract using `InMemoryVectorBackend`; `ChromaVectorStore` uses ChromaDB when installed.        |
| Feature modules access data only through abstractions (no direct schema coupling).          | PASS   | Exposed repository/vector adapter APIs; physical SQL and vector backend details remain inside persistence/retrieval packages. |
| No mechanism persists conversation transcripts outside feedback/New Issue flows.            | PASS   | Repository rejects transcript-like collections. Feedback/New Issue feature persistence is out of scope for `t02`.             |

### Test Output

```text
First run:
cd src/backend
pytest tests/test_persistence_retrieval.py

4 failed, 1 passed
Failure: SQLiteDatabase.connection returned a generator without context manager support.

Final task test:
cd src/backend
pytest tests/test_persistence_retrieval.py

5 passed in 0.14s

Backend regression:
cd src/backend
pytest

11 passed in 0.90s
```

### UI Design Verification

Not applicable; this is a backend-only task.

---

## 5. Known Limitations

* ChromaDB runtime support is declared through the backend `vector` extra; tests use the same
  adapter contract with a deterministic in-memory backend to avoid coupling feature tests to a
  local vector service.
* Concrete per-feature schemas remain out of scope and are extended by their owning tasks.

---

## 6. Next Suggested Task

**Next task:** `o00-t04-user-login-session`
**Context:** Stage `S03` contains `t04`, which can now build on the backend skeleton plus SQLite
repository foundation.
