---
meta:
  type: evidence
  id: "o00-t21-retention-purge-lifecycle"
  title: "Retention & purge lifecycle"
  track: "requirement"
  status: "completed"
  author: human user
  generate: AI Model
  owner_role: "quality-engineer"
  executed_by: "Claude Code"
  execution_date: "2026-09-02"
  execution_time: "2026-09-02 16:50-17:15 +08:00"
  created: "2026-09-02"
  updated: "2026-09-02"
refs:
  goal: "docs/formulation/goals/g00-product-goals-roadmap.md"
  objective: "docs/formulation/objectives/o00-software-issue-assistant-product-baseline.md"
  requirements_baseline: "srs"
  task: "docs/workflow/tasks/o00/t21-retention-purge-lifecycle.md"
  execution_boundary: "docs/workflow/boundaries/o00-t21-retention-purge-lifecycle.md"
  specifications:
    - "docs/specs/srs.md"
    - "docs/specs/sds.md"
    - "docs/specs/cas.md"
    - "docs/specs/cis.md"
    - "docs/specs/css.md"
    - "docs/specs/sts.md"
  primary: "docs/workflow/tasks/o00/plan.md"
  related: []
relations:
  supersedes: []
  superseded_by: null
---

# Evidence: Retention & purge lifecycle

---

## 1. Summary

Implemented and verified the `t21` retention boundary (stage `S10`). A centralized RetentionService
enforces the 90-day audit retention and purges deleted files once their 90-day purge marker has
passed — removing the file record, its Problem Trace fragments (SQLite), and its indexed vectors
(vector store) together. Files still inside the 30-day recovery window are never purged. An
eligibility query reports what is due without deleting anything. Admin endpoints expose the
eligibility view and a purge trigger. A `delete_document` capability was added to the vector store to
support index purging.

---

## 2. Files Changed

| File | Change Type | Description |
| ---- | ----------- | ----------- |
| `src/backend/retention/__init__.py` | created | Retention module export. |
| `src/backend/retention/service.py` | created | RetentionService: audit 90d + file purge (SQLite + vectors) + eligibility. |
| `src/backend/retention/router.py` | created | Admin `/api/admin/retention/eligibility` and `/purge`. |
| `src/backend/app/retrieval/vector_store.py` | modified | Added `delete_document` to the store + backends. |
| `src/backend/app/main.py` | modified | Wired RetentionService + router (shares vector store). |
| `src/backend/pyproject.toml` | modified | Added `retention*` to package discovery. |
| `src/backend/tests/test_retention_purge.py` | created | Audit purge, file+fragment+vector purge, recovery-window guard, eligibility tests. |

---

## 3. Behavior Added

* `purge()` deletes audit events whose `retention_expires_at` has passed; keeps current ones.
* `purge()` removes deleted files whose `purge_after` (90 days) has passed, together with their
  fragments (SQLite) and vectors (vector store); files still within the 30-day window are untouched.
* `eligibility()` reports `audit_events_due` and `files_due` counts without deleting.
* Admin-only endpoints expose eligibility and trigger the purge; retention is represented as a
  centralized domain lifecycle job, not ad hoc cleanup in feature modules.

---

## 4. Test Results

### Acceptance Criteria Verification

| Criterion | Result | Notes |
| --------- | ------ | ----- |
| Audit logs older than 90 days are removed. | PASS | `test_expired_audit_events_are_purged_but_current_ones_kept`. |
| Soft-deleted files recover within 30 days; not purged before then. | PASS | File inside the window is not purged (`file-2`). |
| After 90 days, deleted file content and indexed content (SQLite + ChromaDB) purge. | PASS | `test_deleted_files_past_purge_marker_are_removed_with_fragments_and_vectors`. |
| Retention runs as a centralized lifecycle job with observable eligibility. | PASS | `test_eligibility_reports_counts_without_deleting`. |

### Test Output

```text
cd src/backend && pytest tests/test_retention_purge.py
3 passed

cd src/backend && pytest
62 passed
```

---

## 5. Known Limitations

* The purge runs on demand via the admin endpoint (and is callable by a scheduler); wiring an actual
  cron/APScheduler trigger is a deployment concern noted in the task boundary.
* Retention acts on markers written by `t06` (audit) and `t14` (file deletion); it does not itself
  create those markers.

---

## 6. Next Suggested Task

**Next task:** stage `S11` (`t18` answer rating) — the retention lifecycle is complete.
