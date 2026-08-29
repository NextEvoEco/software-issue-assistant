---
meta:
  type: evidence
  id: 'o00-t07-feedback-knowledge-enrichment'
  title: 'Feedback, AI Self-Evaluation, and New Issue Enrichment'
  track: 'requirement'
  status: 'completed'
  author: human user
  generate: AI Model
  owner_role: 'quality-engineer'
  executed_by: 'Cursor (Grok 4.6)'
  execution_date: '2026-08-29'
  execution_time: '08:15-08:25 (UTC+8), approx. 10m'
  created: '2026-08-29'
  updated: '2026-08-29'
refs:
  goal: 'docs/formulation/goals/g00-product-goals-roadmap.md'
  objective: 'docs/formulation/objectives/o00-software-issue-assistant-product-baseline.md'
  requirements_baseline: 'srs'
  task: 'docs/workflow/tasks/o00/t07-feedback-knowledge-enrichment.md'
  execution_boundary: 'docs/workflow/boundaries/o00-t07-feedback-knowledge-enrichment.md'
  specifications:
    - 'docs/specs/srs.md'
    - 'docs/specs/sds.md'
    - 'docs/specs/sts.md'
    - 'docs/specs/cas.md'
    - 'docs/specs/cis.md'
    - 'docs/specs/css.md'
  primary: 'docs/workflow/tasks/o00/t07-feedback-knowledge-enrichment.md'
  related:
    - 'docs/workflow/tasks/o00/plan.md'
    - 'docs/design/chat_history.html'
    - 'docs/design/feedback_history.html'
    - 'docs/workflow/evidence/o00-t06-problem-trace-search-answer.md'
relations:
  supersedes: []
  superseded_by: null
---

# Evidence: Feedback, AI Self-Evaluation, and New Issue Enrichment

---

## 1. Summary

T07 added answer rating (half-star to 10-point), multi-select tags, optional comments, AI
self-evaluation on five 0–10 dimensions, Chat History analytics, New Issue capture of the 15
Problem Trace fields plus source query / related answer / linked evidence, and Feedback History
with filters and a right-side detail drawer. Submit stays disabled until a rating is chosen.
Self-evaluation failure is stored on the feedback record rather than dropping the submit.
Validated New Issues hand off to the existing T05 intake path as document type `Issue`.
Verification is 188 passing backend tests (19 skipped by design), 61 passing frontend tests, and
11 passing Playwright specs covering `STS-TC-E2E-006`, with ruff, mypy `strict`, ESLint,
TypeScript `strict`, Prettier, and a production Vite build all clean.

---

## 2. Files Changed

### Backend

| File                                                 | Change Type | Description                                                                 |
| ---------------------------------------------------- | ----------- | --------------------------------------------------------------------------- |
| `src/backend/app/domain/feedback.py`                 | created     | Rating conversion, tags, self-eval, New Issue records.                      |
| `src/backend/app/services/feedback.py`               | created     | `FeedbackEnrichmentService` submit, analytics, issue handoff.               |
| `src/backend/app/persistence/feedback_repository.py` | created     | SQLite feedback and new_issues tables.                                      |
| `src/backend/app/api/routes/feedback.py`             | created     | `POST /api/feedback`, analytics, issues list/create.                        |
| `src/backend/app/persistence/schema.py`              | modified    | `feedback_records` and `new_issues`.                                        |
| `src/backend/app/adapters/contracts.py`              | modified    | `AiProvider.evaluate_answer`.                                               |
| `src/backend/app/adapters/openai_provider.py`        | modified    | Self-eval hook (returns `None` without a live call).                        |
| `src/backend/app/api/dependencies.py`                | modified    | Composition root for feedback enrichment.                                   |
| `src/backend/app/api/router.py`                      | modified    | Mounted feedback router.                                                    |
| `src/backend/tests/conftest.py`                      | modified    | Fake self-eval scores; TestClient override.                                 |
| `src/backend/tests/e2e_seed.py`                      | modified    | Clears feedback and new_issues between Playwright runs.                     |

### Frontend

| File                                                              | Change Type | Description                                              |
| ----------------------------------------------------------------- | ----------- | -------------------------------------------------------- |
| `src/frontend/features/feedback/FeedbackPanel.tsx`                | created     | Rating, tags, comment, New Issue form on Search.         |
| `src/frontend/features/feedback/ChatHistoryPage.tsx`              | created     | Analytics, dimension bars, trend, rated chats.           |
| `src/frontend/features/feedback/FeedbackHistoryPage.tsx`          | created     | Filters, stats, table, detail drawer.                    |
| `src/frontend/features/feedback/feedbackApi.ts`                   | created     | Typed feedback/issue client.                             |
| `src/frontend/features/search/SearchPage.tsx`                     | modified    | Feedback panel on answering / low-confidence answers.    |
| `src/frontend/app/routes.tsx`                                     | modified    | `/history` and `/feedback`.                              |
| `src/frontend/app/layouts/navigationDestinations.ts`              | modified    | Chat History and Feedback History rail entries.          |
| `src/frontend/app/styles/global.css`                              | modified    | Stars, tag toggles, metric bars, weekly trend.           |
| `src/frontend/e2e/feedback.spec.ts`                               | created     | `STS-TC-E2E-006`.                                        |

### Tests

| File                                                              | Change Type | Description                                              |
| ----------------------------------------------------------------- | ----------- | -------------------------------------------------------- |
| `src/backend/tests/test_feedback.py`                              | created     | `STS-TC-UNIT-006`.                                       |
| `src/backend/tests/test_feedback_api.py`                          | created     | `STS-TC-INT-005`.                                        |
| `src/frontend/features/feedback/FeedbackPanel.test.tsx`           | created     | Submit disabled until rating; 10-point save.             |
| `src/frontend/features/feedback/ChatHistoryPage.test.tsx`         | created     | Analytics and search filter.                             |
| `src/frontend/features/feedback/FeedbackHistoryPage.test.tsx`     | created     | Drawer with coverage.                                    |

---

## 3. Behavior Added

* Supported answers show a feedback panel. Half-star ratings convert to a 10-point scale.
  Submit Feedback stays disabled until a rating is chosen.
* Users can multi-select quick tags and add an optional comment; both persist with the record.
* Each submit triggers five-dimension self-evaluation. If the AI adapter returns nothing or
  raises, the user feedback is still stored with `self_eval_status=failed`.
* Chat History shows average rating, rated count, low scores (< 6.0), New Issues created,
  dimension averages, weekly trend, tag counts, and a rated-chat table.
* New Issue captures source query, related answer, linked evidence, and the 15 fields in three
  categories, then hands a markdown `Issue` document to T05 intake. Success shows the issue ID
  and sets workflow status `linked`.
* Feedback History filters by search, creator, field count, and status; stats include open count
  and fields captured; a row opens a drawer with issue ID, document type, and RAG coverage.

---

## 4. Test Results

### Acceptance Criteria Verification

| Criterion                                                                                         | Result | Notes                                                                 |
| ------------------------------------------------------------------------------------------------- | ------ | --------------------------------------------------------------------- |
| 5-star half-star rating; 10-point conversion; Submit disabled until rated                         | PASS   | Unit + Vitest + Playwright.                                           |
| Multi-select tags and optional comment                                                            | PASS   | Saved on the record; E2E Helpful + comment.                           |
| Five 0–10 self-eval dimensions; failure still keeps the feedback                                  | PASS   | Unit fail path; TestClient completed scores; E2E shows Self-evaluation |
| Chat History analytics per `chat_history.html`                                                    | PASS   | Vitest + Playwright Chat History.                                     |
| New Issue 15 fields + query/answer/evidence; no type/severity/status/source payload fields        | PASS   | Integration asserts field ids only.                                   |
| Confirmation with issue ID; visible in Feedback History                                           | PASS   | Playwright `Issue ISS-` then history row.                             |
| Feedback History filters, open/fields stats, drawer with ID, type, coverage                       | PASS   | Vitest drawer + Playwright Apply filters + details.                   |

### STS Coverage

| Trace ID          | Implementing file                                                         | Result |
| ----------------- | ------------------------------------------------------------------------- | ------ |
| `STS-TC-UNIT-006` | `test_feedback.py`                                                        | PASS   |
| `STS-TC-INT-005`  | `test_feedback_api.py`                                                    | PASS   |
| `STS-TC-E2E-005`  | feedback-derived half in `feedback.spec.ts` (search half remains T06)     | PASS   |
| `STS-TC-E2E-006`  | `src/frontend/e2e/feedback.spec.ts`                                       | PASS   |

### Test Output

```
$ .venv/Scripts/python -m pytest
188 passed, 19 skipped in 20.41s

$ .venv/Scripts/python -m ruff check src/backend
All checks passed!
$ .venv/Scripts/python -m mypy
Success: no issues found in 58 source files

$ npm test
 Test Files  19 passed (19)
      Tests  61 passed (61)

$ npx playwright test
  11 passed (24.4s)

$ npm run lint && npm run typecheck && npm run format:check && npm run build
(no errors; Vite production build succeeded)
```

### UI Design Verification

| Design Reference                       | State / Check                                                              | Result | Evidence / Notes                                    |
| -------------------------------------- | -------------------------------------------------------------------------- | ------ | --------------------------------------------------- |
| `docs/design/chat_history.html`        | Four rating stats, dimension bars, weekly trend, tag cloud, rated table    | PASS   | `ChatHistoryPage.test.tsx` + Playwright             |
| `docs/design/feedback_history.html`    | Filters, open/fields stats, row opens drawer, issue ID, type, coverage     | PASS   | `FeedbackHistoryPage.test.tsx` + Playwright         |
| Search answer surface                  | Rating before submit, tags, comment, New Issue confirmation                | PASS   | `FeedbackPanel.test.tsx` + Playwright               |

Playwright exercised the flow in Chromium. A separate live-dev-server browser session was not
kept after the E2E servers shut down.

---

## 5. Known Limitations

* **OpenAI self-evaluation is unused in production without a key.** The adapter returns `None`;
  the record is stored as failed. Tests inject `FakeAiProvider` scores. E2E asserts the
  Self-evaluation line, which covers both completed and unavailable copy.
* **New Issue workflow status is metadata** (`open` / `triaged` / `linked` / `closed`), not a
  Problem Trace field. Successful T05 handoff sets `linked`.
* **Playwright seed runs once per suite.** Upload filenames must stay unique across specs;
  T07 uses `ISS-feedback-e2e.md` so it does not collide with T05's `ISS-20260701-004.md`.
* **Chat History does not persist ordinary transcripts.** It analyses feedback records only,
  which matches `FR-SEARCH-008` / `FR-FEEDBACK-005`.

---

## 6. Next Suggested Task

**Next task:** none for this Objective's implementation set. T01–T07 all have evidence.

**Context:** Run `/adc-loop test --objective docs/formulation/objectives/o00-software-issue-assistant-product-baseline.md`
for the Objective-level system test report. Keep using `.venv\Scripts\python.exe`.
