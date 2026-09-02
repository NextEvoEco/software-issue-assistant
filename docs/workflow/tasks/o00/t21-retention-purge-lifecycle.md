---
meta:
  type: task
  id: "o00-t21-retention-purge-lifecycle"
  title: "Retention & purge lifecycle"
  track: "requirement"
  status: "completed"
  complexity: "M"
  estimated_duration: "2 days"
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
  execution_boundary: "docs/workflow/boundaries/o00-t21-retention-purge-lifecycle.md"
  evidence: "docs/workflow/evidence/o00-t21-retention-purge-lifecycle.md"
  primary: "docs/workflow/tasks/o00/plan.md"
  related: []
relations:
  depends_on:
    - "docs/workflow/tasks/o00/t06-audit-logging.md"
    - "docs/workflow/tasks/o00/t14-file-list-detail-deletion.md"
  supersedes: []
  superseded_by: null
---

# Task: Retention & purge lifecycle

> Implementation Task. Its Execution Task Boundary is separate from all specification Boundaries.

---

## 1. Purpose

After this task, retention runs as domain lifecycle behavior: audit logs are retained 90 days,
soft-deleted files stay recoverable for 30 days, and deleted file content plus indexed content
purge after 90 days — implemented as a scheduled/lifecycle job, not ad hoc cleanup (CAS-CON-005,
SDS-FLOW-005, SDS-OPS-002, CON-DATA-001).

---

## 2. Boundary

### In Scope

* Audit log 90-day retention enforcement.
* File 30-day recovery window and 90-day purge of deleted file content + indexed content.
* Scheduled/lifecycle execution and observability of purge eligibility.

### Out of Scope

* Audit capture (t06) and file soft-delete UI/markers (t14) — this task acts on their markers.

---

## 3. Must / Must Not

### Must

* Represent retention as domain lifecycle state, centralized, not embedded in feature modules
  (CAS-CON-005).
* Purge both SQLite index content and ChromaDB vectors for purged files (CON-DATA-001).

### Must Not

* Purge files still inside the 30-day recovery window.

## 4. Inputs

| Artifact | Source |
| -------- | ------ |
| Retention constraint | docs/specs/cas.md (CAS-CON-005), srs (CON-DATA-001) |
| Retention flow/ops | docs/specs/sds.md (SDS-FLOW-005, SDS-OPS-002) |
| Audit + file markers | t06, t14 outputs |

## 5. Outputs

| Artifact | Path |
| -------- | ---- |
| Retention/purge job backend | src/backend/retention/ |
| Test code | src/backend/tests/test_retention_purge.py |
| Execution Task Boundary | docs/workflow/boundaries/o00-t21-retention-purge-lifecycle.md |
| Evidence | docs/workflow/evidence/o00-t21-retention-purge-lifecycle.md |

## 6. Acceptance Criteria

* [x] Audit logs older than 90 days are removed.
* [x] Soft-deleted files recover within 30 days; not purged before then.
* [x] After 90 days, deleted file content and indexed content (SQLite + ChromaDB) purge.
* [x] Retention runs as a centralized lifecycle job with observable eligibility.

## 7. Test Plan

```
cd src/backend && pytest tests/test_retention_purge.py
```

## 8. Notes

Acts on retention markers set by t06 (audit) and t14 (file deletion).
