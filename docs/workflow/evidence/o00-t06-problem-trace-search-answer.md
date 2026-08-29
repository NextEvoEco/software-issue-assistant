---
meta:
  type: evidence
  id: 'o00-t06-problem-trace-search-answer'
  title: 'Problem Trace Search, Clarification, and Structured Answers'
  track: 'requirement'
  status: 'completed'
  author: human user
  generate: AI Model
  owner_role: 'quality-engineer'
  executed_by: 'Cursor (Grok 4.6)'
  execution_date: '2026-08-29'
  execution_time: '08:00-08:15 (UTC+8), approx. 15m for verification after source'
  created: '2026-08-29'
  updated: '2026-08-29'
refs:
  goal: 'docs/formulation/goals/g00-product-goals-roadmap.md'
  objective: 'docs/formulation/objectives/o00-software-issue-assistant-product-baseline.md'
  requirements_baseline: 'srs'
  task: 'docs/workflow/tasks/o00/t06-problem-trace-search-answer.md'
  execution_boundary: 'docs/workflow/boundaries/o00-t06-problem-trace-search-answer.md'
  specifications:
    - 'docs/specs/srs.md'
    - 'docs/specs/sds.md'
    - 'docs/specs/sts.md'
    - 'docs/specs/cas.md'
    - 'docs/specs/cis.md'
    - 'docs/specs/css.md'
  primary: 'docs/workflow/tasks/o00/t06-problem-trace-search-answer.md'
  related:
    - 'docs/workflow/tasks/o00/plan.md'
    - 'docs/design/issue_trace_chat.html'
    - 'docs/workflow/evidence/o00-t05-file-upload-management.md'
relations:
  supersedes: []
  superseded_by: null
---

# Evidence: Problem Trace Search, Clarification, and Structured Answers

---

## 1. Summary

T06 added stateless Problem Trace Search: the home route is the chat surface, the frontend
keeps conversation history, and `POST /api/search` answers from the request body only.
Short questions trigger unlimited clarification with skip; retrieval ranks T05
`evidence_chunks` by lexical token overlap (hash embeddings are not semantic) with a SQLite
chunk fallback; answers always expose 15 fields in three categories with source refs and
missing markers, plus `clarifying` / `answering` / `low_confidence` / `no_results`, a 0–100%
confidence reading, a 0.6 similarity warning, and an inline expand/collapse trace. Verification
is 177 passing backend tests (18 skipped by design), 58 passing frontend tests, and 10 passing
Playwright specs covering `STS-TC-E2E-005`, with ruff, mypy `strict`, ESLint, TypeScript
`strict`, Prettier, and a production Vite build all clean.

---

## 2. Files Changed

### Backend

| File                                              | Change Type | Description                                                                 |
| ------------------------------------------------- | ----------- | --------------------------------------------------------------------------- |
| `src/backend/app/domain/consultation.py`          | created     | Answer states, clarification, lexical similarity, 15-field assembly.        |
| `src/backend/app/services/consultation.py`        | created     | Stateless consult; vector query then SQLite chunk fallback.                 |
| `src/backend/app/api/routes/search.py`            | created     | `POST /api/search` with messages + `skip_clarification`.                    |
| `src/backend/app/api/router.py`                   | modified    | Mounted search router.                                                      |
| `src/backend/app/api/routes/__init__.py`          | modified    | Exported search router.                                                     |
| `src/backend/app/api/dependencies.py`             | modified    | `build_consultation_service` / `get_consultation_service`.                  |
| `src/backend/app/adapters/contracts.py`           | modified    | `VectorIndex.query`; `AiProvider.suggest_clarification`.                    |
| `src/backend/app/adapters/vector_index.py`        | modified    | Lexical overlap query over stored chunk documents.                          |
| `src/backend/app/adapters/openai_provider.py`     | modified    | Clarification hook (returns `None`; domain heuristic is the fallback).      |
| `src/backend/app/persistence/file_repository.py`  | modified    | `all_chunks()` for retrieval fallback.                                      |
| `src/backend/app/services/__init__.py`            | modified    | Exported `ConsultationService`.                                             |
| `src/backend/tests/conftest.py`                   | modified    | `FakeAiProvider.suggest_clarification`; consultation composition.           |

### Frontend

| File                                                         | Change Type | Description                                              |
| ------------------------------------------------------------ | ----------- | -------------------------------------------------------- |
| `src/frontend/features/search/SearchPage.tsx`                | created     | Chat, clarification, 15-field answer, inline trace.      |
| `src/frontend/features/search/searchApi.ts`                  | created     | Typed `POST /api/search` client.                         |
| `src/frontend/app/routes.tsx`                                | modified    | Index route is Search.                                   |
| `src/frontend/app/layouts/navigationDestinations.ts`         | modified    | Rail label **Search** (was Workspace).                   |
| `src/frontend/app/styles/global.css`                         | modified    | Chat log and trace list.                                 |
| `src/frontend/app/App.test.tsx`                              | modified    | Home heading is Problem Trace Search.                    |
| `src/frontend/features/auth/SignInPage.test.tsx`             | modified    | Post-login heading.                                      |
| `src/frontend/features/settings/PersonalSettingsPage.tsx`    | modified    | Breadcrumb / dirty-leave target is Search.               |
| `src/frontend/e2e/auth.spec.ts`                              | modified    | Home heading.                                            |
| `src/frontend/e2e/admin.spec.ts`                             | modified    | Home heading.                                            |
| `src/frontend/e2e/settings.spec.ts`                          | modified    | Home heading.                                            |
| `src/frontend/e2e/search.spec.ts`                            | created     | `STS-TC-E2E-005`.                                        |

### Tests

| File                                                      | Change Type | Description                                              |
| --------------------------------------------------------- | ----------- | -------------------------------------------------------- |
| `src/backend/tests/test_consultation.py`                  | created     | `STS-TC-UNIT-005`.                                       |
| `src/backend/tests/test_consultation_api.py`              | created     | `STS-TC-INT-004`.                                        |
| `src/frontend/features/search/SearchPage.test.tsx`        | created     | Clarify, skip, structured answer, trace toggle.          |

---

## 3. Behavior Added

* Signed-in users land on Problem Trace Search and can submit support questions; the page keeps
  the conversation while the backend stays stateless.
* Questions under six tokens get a clarification prompt with quick options including
  **Skip clarification**; answering or skipping proceeds to retrieval.
* Retrieval ranks indexed chunks by token overlap, returns source file and location, and
  assembles all 15 Problem Trace fields in `Problem Profile` / `Cause & Scope` / `Resolution`.
* Covered fields cite evidence; missing fields are labelled missing rather than invented.
* The UI distinguishes clarifying, answering, low confidence, and no results; confidence is
  0–100% and average similarity below 0.6 shows a warning.
* An inline trace lists field, value, source, similarity, and confidence, and can be shown or
  hidden.

---

## 4. Test Results

### Acceptance Criteria Verification

| Criterion                                                                                         | Result | Notes                                                                 |
| ------------------------------------------------------------------------------------------------- | ------ | --------------------------------------------------------------------- |
| Submit a support question and keep conversation history in the UI                                 | PASS   | Chat log; Vitest + Playwright.                                        |
| Clarification when context is short; answer or skip to retrieve                                   | PASS   | `help` → clarifying; Skip then long question.                         |
| Retrieval returns ranked evidence chunks with source labels                                       | PASS   | Integration + E2E trace shows `ISS-20260701-004.md`.                  |
| All 15 fields in three categories; filled fields cite sources; missing fields marked              | PASS   | Unit + API + UI chips `(missing)`.                                    |
| UI distinguishes `clarifying`, `answering`, `lowConfidence`, `no_results`                         | PASS   | Tags/callouts; API state `low_confidence`.                            |
| Confidence 0–100% with visual indicator; avg similarity < 0.6 shows low-confidence warning        | PASS   | Unit low-similarity state; UI warning callout.                        |
| Inline expandable trace with field, value, source, confidence, similarity                         | PASS   | Show/Hide trace; Playwright.                                          |
| No backend conversation store; each request is independent                                        | PASS   | `test_search_api_is_stateless`; second POST has its own messages.     |

### STS Coverage

| Trace ID          | Implementing file                                                         | Result |
| ----------------- | ------------------------------------------------------------------------- | ------ |
| `STS-TC-UNIT-005` | `test_consultation.py`                                                    | PASS   |
| `STS-TC-INT-004`  | `test_consultation_api.py`                                                | PASS   |
| `STS-TC-E2E-005`  | `src/frontend/e2e/search.spec.ts`                                         | PASS   |

### Test Output

```
$ .venv/Scripts/python -m pytest
177 passed, 18 skipped in 18.61s

$ .venv/Scripts/python -m ruff check src/backend
All checks passed!
$ .venv/Scripts/python -m mypy
Success: no issues found in 54 source files

$ npm test
 Test Files  16 passed (16)
      Tests  58 passed (58)

$ npx playwright test
  10 passed (19.7s)

$ npm run lint && npm run typecheck && npm run format:check && npm run build
(no errors; Vite production build succeeded)
```

### UI Design Verification

| Design Reference                      | State / Check                                                                 | Result | Evidence / Notes                                      |
| ------------------------------------- | ----------------------------------------------------------------------------- | ------ | ----------------------------------------------------- |
| `docs/design/issue_trace_chat.html`   | Chat history, clarification options including skip, structured 15-field answer | PASS   | `SearchPage.test.tsx` + Playwright `search.spec.ts`   |
| `docs/design/issue_trace_chat.html`   | Confidence / low-confidence / no-results states                               | PASS   | Tags + callouts; unit tests for `low_confidence`      |
| `docs/design/issue_trace_chat.html`   | Inline Show/Hide trace with source file                                       | PASS   | Playwright Show trace / Hide trace                    |

The design file is a compiled JS bundle rather than a readable HTML mock. Layout uses the
existing authenticated workspace tokens (hero, card, field chips) instead of inventing a new
visual system. Playwright exercised the flow in Chromium; a separate live-dev-server browser
session was not kept after the E2E servers shut down.

---

## 5. Known Limitations

* **Retrieval is lexical, not embedding-semantic.** Hash embeddings stay in place so tests never
  download Chroma's default ONNX model. `VectorIndex.query` scores token overlap; empty vector
  hits fall back to SQLite `all_chunks()`. Questions that share no tokens with indexed text
  correctly return `no_results`.
* **OpenAI clarification is unused in tests.** `suggest_clarification` returns `None`; the
  domain heuristic (`looks_incomplete`, default options) drives clarifying.
* **Chroma still warns** that `HashEmbeddingFunction` has no `supported_spaces`. `is_legacy()`
  is a method returning `False`; no default embedding model is downloaded.
* **API uses `low_confidence`**, not the camelCase `lowConfidence` token from the SRS wording.
  The UI label is "Low confidence".
* **Pipeline remains the T05 synchronous intake.** Search only consumes already-indexed chunks.

---

## 6. Next Suggested Task

**Next task:** `T07 feedback-knowledge-enrichment` — Feedback, AI self-evaluation, and New Issue
enrichment (`docs/workflow/tasks/o00/t07-feedback-knowledge-enrichment.md`).

**Context:** Score T06 answers; do not persist ordinary chat on the backend except feedback /
New Issue records. New Issue must use the 15-field model only and hand off to the existing T05
intake path. Design: `docs/design/chat_history.html` and `docs/design/feedback_history.html`.
Keep using `.venv\Scripts\python.exe`.
