---
meta:
  type: evidence
  id: "o00-t20-new-issue-enrichment"
  title: "New Issue creation & enrichment"
  track: "requirement"
  status: "completed"
  author: human user
  generate: AI Model
  owner_role: "quality-engineer"
  executed_by: "Claude Code"
  execution_date: "2026-09-03"
  execution_time: "2026-09-03 10:00-10:25 +08:00"
  created: "2026-09-03"
  updated: "2026-09-03"
refs:
  goal: "docs/formulation/goals/g00-product-goals-roadmap.md"
  objective: "docs/formulation/objectives/o00-software-issue-assistant-product-baseline.md"
  requirements_baseline: "srs"
  task: "docs/workflow/tasks/o00/t20-new-issue-enrichment.md"
  execution_boundary: "docs/workflow/boundaries/o00-t20-new-issue-enrichment.md"
  specifications:
    - "docs/specs/srs.md"
    - "docs/specs/sds.md"
    - "docs/specs/cas.md"
    - "docs/specs/cis.md"
    - "docs/specs/css.md"
    - "docs/specs/sts.md"
  primary: "docs/workflow/tasks/o00/plan.md"
  related:
    - "docs/design/feedback_history.html"
    - "docs/design/issue_trace_chat.html"
relations:
  supersedes: []
  superseded_by: null
---

# Evidence: New Issue creation & enrichment

---

## 1. Summary

Implemented and verified the `t20` New Issue boundary (stage `S13`). Users create a New Issue from a
Problem Trace answer capturing the 15 RAG fields (three categories) plus source query, related
answer, and linked evidence. Records use the `Issue` document type and require no
type/severity/status/source. Creation confirms with an ID, and the record appears in Feedback
History with filters (creator/fields/status/search), an open/fields-captured summary, and a detail
view (issue ID, document type, RAG coverage). Validating (enriching) an issue indexes its fields
into the shared vector store, making it retrievable evidence (closing the knowledge-enrichment
loop). The chat answer card opens the New Issue modal; a Feedback History screen lists the records.

---

## 2. Files Changed

| File | Change Type | Description |
| ---- | ----------- | ----------- |
| `src/backend/feedback/issues.py` | created | NewIssueService: create/list/detail/enrich; 15-field validation, coverage, indexing. |
| `src/backend/feedback/issues_router.py` | created | `/api/issues` create/list/detail/enrich. |
| `src/backend/feedback/__init__.py` | modified | Exported NewIssueService. |
| `src/backend/app/main.py` | modified | Wired NewIssueService (shares the vector store) + router. |
| `src/backend/tests/test_new_issue.py` | created | Create/confirm, unknown-field, history summary/detail/filter, enrich→retrievable. |
| `src/frontend/src/features/feedback/issues/NewIssueModal.tsx` | created | 15-field / 3-category modal, Issue document type, ID confirmation. |
| `src/frontend/src/features/feedback/issues/FeedbackHistoryScreen.tsx` | created | List + summary + filters + detail panel. |
| `src/frontend/src/features/feedback/issues/__tests__/issues.test.tsx` | created | Modal + Feedback History tests. |
| `src/frontend/src/features/search/chat/IssueTraceChatScreen.tsx` | modified | "Create New Issue" opens the modal from the answer card. |
| `src/frontend/src/app/AppShell.tsx` | modified | Added a Feedback route/nav for the Feedback History screen. |

---

## 3. Behavior Added

* `POST /api/issues` creates a New Issue with the 15 RAG fields + source query/answer/evidence,
  fixed `document_type = "issue"`, no type/severity/status/source; returns a confirmation ID.
  Unknown field names are rejected.
* `GET /api/issues` returns Feedback History: open count, fields captured, and filtered records
  (creator/status/field/query); `GET /api/issues/{id}` returns detail with RAG coverage.
* `POST /api/issues/{id}/enrich` indexes the issue's fields as fragments + vectors in the shared
  store, so the validated issue is retrievable — a subsequent `/api/search/retrieve` returns the
  issue's chunks (verified end-to-end).
* The chat answer card opens the New Issue modal; the Feedback History screen presents the list,
  summary, filters, and detail.

---

## 4. Test Results

### Acceptance Criteria Verification

| Criterion | Result | Notes |
| --------- | ------ | ----- |
| Users open New Issue from chat; modal limited to 15 fields + source query/answer/evidence. | PASS | Modal in the answer card; 15 fields in 3 categories; no extra required fields. |
| New Issue uses document type `Issue`; no type/severity/status/source required. | PASS | `test_new_issue_creation_confirms_id_and_uses_issue_document_type`. |
| Creation confirms with an ID; record appears in Feedback History with filters/summary/detail. | PASS | `test_new_issue_appears_in_feedback_history_with_summary_and_coverage`; frontend summary/filter test. |
| Validated New Issue becomes retrievable Issue evidence; screen matches `feedback_history.html`. | PASS | `test_enriched_issue_becomes_retrievable_evidence`; Feedback History split-panel screen. |

### Test Output

```text
cd src/backend && pytest tests/test_new_issue.py
4 passed

cd src/backend && pytest
73 passed

cd src/frontend && npm test -- --run features/feedback/issues
2 passed

cd src/frontend && npm run build
built
```

### UI Design Verification

| Design Reference | State / Check | Result | Notes |
| ---------------- | ------------- | ------ | ----- |
| `docs/design/issue_trace_chat.html` | New Issue modal (15 fields, Issue type) | PASS | Modal collects the 15 fields in 3 categories; confirms with an ID. |
| `docs/design/feedback_history.html` | List + summary + filters + detail | PASS | Open/fields-captured summary, creator/status/search filters, detail panel. |

---

## 5. Known Limitations

* Enrichment indexes the issue fields with the shared deterministic hashing embedder (t13/t16); the
  real embedding model applies when a provider is configured.
* Frontend screens are presentational (seeded/local state); wiring the modal and Feedback History to
  `/api/issues` is a straightforward integration.
* Chat History's `new_issues_created` (t19) now has a populated `new_issues` collection to count.

---

## 6. Next Suggested Task

**Next task:** stage `S14` (`t22` accessibility & consistent RAG presentation) — the final
cross-screen pass; then the o00 task set is complete and `/adc-loop test` can run the system test.
