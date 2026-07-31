# Testing Strategy

Test levels, running tests locally, coverage expectations, and CI gates.

---

## Test Levels

| Level           | Scope                                                          | Location                                                   | Tooling                             | Purpose                           |
| --------------- | -------------------------------------------------------------- | ---------------------------------------------------------- | ----------------------------------- | --------------------------------- |
| **Unit**        | Individual functions, classes, utilities; no I/O               | `src/backend/tests/unit/`, `src/frontend/src/**/*.test.ts` | pytest (backend), Vitest (frontend) | Validate logic in isolation       |
| **Integration** | Database, API routes, multi-component flows; uses real DB      | `src/backend/tests/integration/`                           | pytest + SQLite                     | Validate components work together |
| **End-to-End**  | Full user workflows (upload, chat, rating); frontend + backend | `src/frontend/tests/e2e/`                                  | Vitest (browser automation planned) | Validate complete user journeys   |

---

## Running Tests Locally

### Backend — Unit Tests

```bash
cd src/backend
pytest tests/unit/ -v
```

Expected: 30+ tests pass, all green.

### Backend — Integration Tests

```bash
cd src/backend
pytest tests/integration/ -v
```

Expected: 15+ tests pass; tests use isolated SQLite DB that is auto-cleaned.

### Backend — All Tests with Coverage

```bash
cd src/backend
pytest --cov=app tests/ -v --cov-report=html
```

Coverage report: `htmlcov/index.html`

### Backend — Specific Test

```bash
cd src/backend
pytest tests/unit/test_auth.py::test_login_success -v
```

### Frontend — Unit Tests

```bash
cd src/frontend
npm test
```

Expected: 20+ tests pass.

### Frontend — With Coverage

```bash
cd src/frontend
npm run test:coverage
```

Coverage report: `coverage/` directory.

### Frontend — Watch Mode (Auto-rerun on file change)

```bash
cd src/frontend
npm run test:watch
```

---

## Test Organization

### Backend

```
src/backend/tests/
├── unit/
│   ├── test_auth.py          # JWT, password hashing, login
│   ├── test_document_parser.py # PDF text extraction
│   ├── test_retrieval.py       # Vector search, embedding
│   ├── test_llm_provider.py    # LLM API mocking, response handling
│   ├── test_feedback.py        # Rating, feedback validation
│   └── test_issue.py           # Issue creation, ID generation
├── integration/
│   ├── test_auth_flow.py       # Signup, login, token refresh (DB)
│   ├── test_file_upload_flow.py # File upload, parsing, indexing
│   ├── test_chat_flow.py       # Conversation, retrieval, LLM response
│   ├── test_feedback_api.py    # Rating submission, assessment
│   ├── test_issue_api.py       # Issue creation and retrieval
│   └── test_knowledge_feedback_e2e.py # Full workflow: feedback → assessment → issue
└── conftest.py                # pytest fixtures (mock DB, LLM, etc.)
```

### Frontend

```
src/frontend/src/
├── __tests__/
│   ├── hooks/                  # Custom hook tests (useChat, useFeedback)
│   ├── services/               # API client mocking and tests
│   ├── components/             # Component unit tests (Login, ChatUI, RatingPanel)
│   ├── stores/                 # Zustand store tests
│   ├── utils/                  # Utility function tests
│   └── e2e/                    # End-to-end workflow tests (planned)
└── components/
    ├── Chat.tsx
    ├── FileUpload.tsx
    ├── RatingPanel.tsx
    └── ...
```

---

## Coverage Expectations

### Backend

- **Target:** 80% line coverage
- **Enforced:** Not yet (can be set via `pytest --cov-fail-under=80`)
- **Exclude:** Database migrations, main entry point
- **Check locally:** `pytest --cov=app tests/ --cov-report=term-missing`

### Frontend

- **Target:** 75% line coverage
- **Enforced:** Not yet
- **Exclude:** Main entry point (index.tsx), CSS-in-JS
- **Check locally:** `npm run test:coverage`

---

## Key Test Scenarios

### Backend — Critical Paths

| Scenario                       | Test                                                        | File        |
| ------------------------------ | ----------------------------------------------------------- | ----------- |
| User signup and login          | `test_auth_flow.py::test_signup_and_login`                  | integration |
| File upload, parsing, indexing | `test_file_upload_flow.py::test_upload_pdf_to_ready`        | integration |
| Chat: retrieval + LLM answer   | `test_chat_flow.py::test_chat_with_evidence_retrieval`      | integration |
| User feedback rating           | `test_feedback_api.py::test_submit_rating_idempotent`       | integration |
| Issue creation from answer     | `test_issue_api.py::test_create_issue_prefills_metadata`    | integration |
| Multi-user isolation           | `test_knowledge_feedback_e2e.py::test_cross_user_isolation` | integration |

### Frontend — Critical Paths

| Scenario                  | Test                                                                           | File |
| ------------------------- | ------------------------------------------------------------------------------ | ---- |
| Login form submission     | `components/Login.test.tsx::test_login_valid_email`                            | unit |
| File upload drag-and-drop | `components/FileUpload.test.tsx::test_upload_on_drop`                          | unit |
| Chat message send         | `hooks/useChat.test.ts::test_send_message_updates_conversation`                | unit |
| Rating panel appearance   | `components/RatingPanel.test.tsx::test_rating_panel_only_on_supported_answers` | unit |
| API error handling        | `services/api.test.ts::test_handle_cors_error`                                 | unit |

---

## CI Testing Gates

**Currently:** Not automated; manual local testing required before PR.

**Future:** CI/CD pipeline will enforce:

- [ ] `pytest` passes (backend)
- [ ] `npm test` passes (frontend)
- [ ] `mypy` type check (backend)
- [ ] `npm run type-check` (frontend)
- [ ] Coverage thresholds met (80% backend, 75% frontend)
- [ ] No console warnings or errors

---

## Best Practices

### Backend

- **Use pytest fixtures** for mocking (DB, LLM, file I/O)
- **Test happy path + error cases** — success and validation failures
- **Avoid hardcoded test data** — Use factories (e.g., `create_test_user()`)
- **Isolate external calls** — Mock OpenAI/Anthropic API responses
- **Clean up after tests** — `pytest` auto-rolls back DB transactions for unit/integration tests

### Frontend

- **Test behavior, not implementation** — Use `screen.getByRole`, not `wrapper.find('.class')`
- **Mock API calls** — Use MSW (Mock Service Worker) or Vitest mocks
- **Test user interactions** — Use `@testing-library/user-event` for realistic input
- **Check accessibility** — Use `@testing-library/jest-dom` matchers like `toBeInTheDocument()`

---

## Known Gaps / Future Work

* **E2E Browser Tests** — Vitest has basic browser automation; Playwright integration would improve full-flow coverage
* **Performance Tests** — No benchmarks for retrieval latency or LLM response time
* **Load Testing** — No stress tests for concurrent uploads or API traffic
* **Mobile Responsiveness Tests** — Frontend tests run in jsdom; real mobile browser testing would improve confidence
* **CI/CD Pipeline** — Tests currently run locally only; automating in GitHub Actions would enforce quality gates
