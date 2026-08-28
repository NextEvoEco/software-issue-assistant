# Testing Strategy

> **Language:** en
> **Status:** foundation suites implemented by task T01; feature suites pending T02-T07.

---

## Writing Method

- Describe tests that exist and can be run.
- Source commands from package scripts, task runners, CI files, or documented tooling.
- Do not describe aspirational test levels as implemented.
- Keep coverage thresholds aligned with enforced configuration.
- Mark unavailable test layers as `Not applicable: {reason}` or `Pending implementation`.

---

## Test Levels

> Tooling is **confirmed** by
> [o01-engineering-baseline](../formulation/objectives/o01-engineering-baseline.md) §3 Q3 and
> maps to the Unit/Integration/E2E layers in `docs/specs/sts.md` (`STS-TC-UNIT-*`,
> `STS-TC-INT-*`, `STS-TC-E2E-*`). Task T01 created the first runnable suites.

### Frontend Unit / Integration

- **Scope:** Isolated component, hook, and state logic; the frontend portion of `STS-TC-UNIT-*`
- **Location:** co-located with source as `src/frontend/**/*.test.{ts,tsx}`
- **Tooling:** Vitest 4 + Testing Library, jsdom environment
- **Status:** implemented (shell providers, routing, API client)
- **Notes:** Config lives in the `test` block of `vite.config.ts`; shared setup is
  `src/frontend/test-setup.ts`, which stubs `matchMedia` because jsdom does not implement it.

### Backend Unit

- **Scope:** Isolated service/domain logic; the backend portion of `STS-TC-UNIT-*`
- **Location:** `src/backend/tests/`
- **Tooling:** pytest 9
- **Status:** implemented (adapter and domain-level assertions)
- **Notes:** `Pending implementation` for feature-level unit suites (T02-T07).

### Backend Integration

- **Scope:** API/service/adapter/persistence interaction; `STS-TC-INT-*`
- **Location:** `src/backend/tests/test_infrastructure_boundaries.py` (`STS-TC-INT-007`),
  `src/backend/tests/test_layering.py` (`STS-TC-INT-008`)
- **Tooling:** pytest + FastAPI `TestClient` (httpx transport)
- **Status:** implemented for the foundation boundaries
- **Notes:** `STS-TC-INT-001` through `STS-TC-INT-006` are `Pending implementation` (T02-T07).

### End-To-End

- **Scope:** Full user workflows through the UI; `STS-TC-E2E-*`
- **Location:** `Pending implementation`
- **Tooling:** Playwright 1.62 (installed; no spec files or `playwright.config.ts` yet)
- **Status:** pending
- **Notes:** T01 produces no user workflow, so there is nothing to drive end to end yet. The
  first E2E spec belongs to T02 (`STS-TC-E2E-001`).

---

## Running Tests Locally

Backend commands assume the Python 3.12 virtual environment at `.venv`.

```bash
# Backend: unit + integration
.venv/Scripts/python -m pytest            # Windows
.venv/bin/python -m pytest                # macOS / Linux

# Backend: lint, format, type-check
.venv/Scripts/python -m ruff check src
.venv/Scripts/python -m ruff format src
.venv/Scripts/python -m mypy

# Frontend: unit + integration
npm test

# Frontend: type-check, lint, format, production build
npm run typecheck
npm run lint
npm run format:check
npm run build

# Frontend: end-to-end (no specs yet)
npm run test:e2e
```

Run the backend locally with `uvicorn app.main:app --app-dir src/backend --reload`; the Vite dev
server proxies `/api` to `http://127.0.0.1:8000`.

---

## Test Data And Fixtures

- `src/backend/tests/conftest.py` provides a `settings` fixture pointing every storage path at a
  pytest `tmp_path`, so no test touches a developer's real SQLite file, upload directory, or
  ChromaDB store.
- The same file provides `FakeAiProvider` and `FakeMailSender` doubles. No test contacts the
  OpenAI API or an SMTP server.
- `src/frontend/test-setup.ts` exposes `setSystemPrefersDark()` so a test can drive the operating
  system theme preference.

---

## Coverage Expectations

`Pending implementation` — no coverage threshold has been confirmed. `@vitest/coverage-v8` is
installed so a threshold can be enforced once a technical round decides one.

---

## CI Gates

`Pending implementation` — CI/CD is explicitly out of scope for
[o01-engineering-baseline](../formulation/objectives/o01-engineering-baseline.md); record CI
gates here once a later technical round confirms them.

---

## Manual Verification

Booting the backend under uvicorn and requesting `GET /api/health` returns the state of all five
infrastructure boundaries. This is the quickest check that the layering is wired correctly.

---

## Known Gaps

- No end-to-end suite yet; the first Playwright spec belongs to T02.
- No feature-level unit or integration tests; those arrive with T02-T07.
- No coverage threshold and no CI gate.
