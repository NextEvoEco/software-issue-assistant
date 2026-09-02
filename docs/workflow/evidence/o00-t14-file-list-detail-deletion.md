---
meta:
  type: evidence
  id: "o00-t14-file-list-detail-deletion"
  title: "File list, detail & soft deletion"
  track: "requirement"
  status: "completed"
  author: human user
  generate: AI Model
  owner_role: "quality-engineer"
  executed_by: "Claude Code"
  execution_date: "2026-09-02"
  execution_time: "2026-09-02 16:25-16:45 +08:00"
  created: "2026-09-02"
  updated: "2026-09-02"
refs:
  goal: "docs/formulation/goals/g00-product-goals-roadmap.md"
  objective: "docs/formulation/objectives/o00-software-issue-assistant-product-baseline.md"
  requirements_baseline: "srs"
  task: "docs/workflow/tasks/o00/t14-file-list-detail-deletion.md"
  execution_boundary: "docs/workflow/boundaries/o00-t14-file-list-detail-deletion.md"
  specifications:
    - "docs/specs/srs.md"
    - "docs/specs/sds.md"
    - "docs/specs/cas.md"
    - "docs/specs/cis.md"
    - "docs/specs/css.md"
    - "docs/specs/sts.md"
  primary: "docs/workflow/tasks/o00/plan.md"
  related:
    - "docs/design/file_list.html"
relations:
  supersedes: []
  superseded_by: null
---

# Evidence: File list, detail & soft deletion

---

## 1. Summary

Implemented and verified the `t14` file-management boundary (stage `S09`). Files are listed with
type/name/size/parsed-field count and can be filtered by status, document type, and minimum field
coverage. A detail view returns metadata, the 15-field RAG coverage (three categories), and a
processing timeline. Soft deletion sets a 30-day recovery window and a 90-day purge-eligibility
marker, records a `file_delete` audit event, and hides the file from the list; recovery within the
window restores it. A frontend file-list screen presents a left list + right detail panel with the
coverage breakdown and a delete confirmation, per `docs/design/file_list.html`. The purge job itself
is `t21`.

---

## 2. Files Changed

| File | Change Type | Description |
| ---- | ----------- | ----------- |
| `src/backend/files/management.py` | created | FileManagementService: list/detail/soft-delete/recover, retention markers, audit. |
| `src/backend/files/router.py` | modified | Added `/list`, `/{id}/detail`, `/{id}/delete`, `/{id}/recover`. |
| `src/backend/files/__init__.py` | modified | Exported FileManagementService. |
| `src/backend/app/main.py` | modified | Wired FileManagementService (shares ProcessingService coverage). |
| `src/backend/tests/test_file_management.py` | created | List/filter, detail/coverage/timeline, soft-delete/audit/recover tests. |
| `src/frontend/src/features/files/list/FileListScreen.tsx` | created | Left list + right detail panel with coverage and delete confirmation. |
| `src/frontend/src/features/files/list/__tests__/list.test.tsx` | created | List/detail-selection and soft-delete-confirmation tests. |
| `src/frontend/src/app/AppShell.tsx` | modified | Files route → file list; added an Upload route for the upload screen. |

---

## 3. Behavior Added

* `GET /api/files/list` returns non-deleted files with type/name/size/parsed-field count; filters by
  `status`, `document_type`, and `min_fields`.
* `GET /api/files/{id}/detail` returns metadata + 15-field coverage (3 categories) + timeline +
  retention markers.
* `POST /api/files/{id}/delete` soft-deletes: sets `deleted`, `recovery_until` (+30d),
  `purge_after` (+90d), records a `file_delete` audit event, and removes the file from the list.
* `POST /api/files/{id}/recover` restores a file inside the 30-day window; expired recovery is
  refused.
* The frontend file-list screen updates the right detail panel on selection (no separate page) and
  requires confirmation before deletion.

---

## 4. Test Results

### Acceptance Criteria Verification

| Criterion | Result | Notes |
| --------- | ------ | ----- |
| File list shows type/name/size/parsed-field count; search/filter work. | PASS | `test_file_list_shows_metadata_and_supports_filters`. |
| Selecting a file updates the right-side detail panel with metadata, coverage, timeline. | PASS | Backend detail test; frontend selection updates the detail panel. |
| File metadata persists; fragments retain source references. | PASS | Metadata in `upload_queue`; fragments (t13) keep stable source refs. |
| Soft delete requires confirmation; files recover within 30 days; 90-day purge marked. | PASS | `test_soft_delete_sets_recovery_window_audits_and_hides_from_list`; frontend confirm dialog. |
| Screen matches `file_list.html`. | PASS | Left list + right detail panel with coverage; delete confirmation. |

### Test Output

```text
cd src/backend && pytest tests/test_file_management.py
3 passed

cd src/backend && pytest
55 passed

cd src/frontend && npm test -- --run features/files/list
2 passed

cd src/frontend && npm run build
built
```

### UI Design Verification

| Design Reference | State / Check | Result | Notes |
| ---------------- | ------------- | ------ | ----- |
| `docs/design/file_list.html` | Left list + right detail panel | PASS | Split layout; selection updates detail. |
| `docs/design/file_list.html` | Detail coverage + delete confirmation | PASS | 15-field 3-category coverage; confirm dialog with 30-day recovery note. |

---

## 5. Known Limitations

* The 90-day purge execution is owned by `t21`; `t14` sets the markers only.
* The processing timeline is minimal (uploaded + current stage); richer per-stage timestamps can be
  added when the pipeline records them.

---

## 6. Next Suggested Task

**Next task:** stage `S10` (`t17` structured answer/confidence/trace, `t21` retention purge) from
`docs/workflow/tasks/o00/plan.md`.
