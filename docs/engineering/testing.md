# Testing Strategy

> **Language:** en
> **Status:** Target testing strategy (pre-implementation). No test suite exists yet. This document
> defines the test levels, commands, and expectations that tasks establish — the backend suite is
> created with `t01` and the frontend suite with `t03`; every subsequent task adds tests and records
> evidence at `docs/workflow/evidence/o00-t{NN}-{slug}.md`. Grounded in the STS (`docs/specs/sts.md`)
> and `NFR-MAINT-001`. Concrete tooling pins are `Pending implementation`.

---

## Test Levels

### Backend unit / service tests

- **Scope:** application services, domain logic, adapters (with fakes), API error envelope.
- **Location:** `src/backend/tests/` — planned (`t01`+).
- **Tooling:** `pytest` (target; exact plugins `Pending implementation`).
- **Status:** pending.
- **Notes:** each backend task ships `src/backend/tests/test_<feature>.py`; external providers
  (AI/SMTP/ChromaDB) are faked behind their adapter boundaries.

### Backend integration tests

- **Scope:** API-through-persistence flows (auth, upload pipeline, search, feedback) against a
  temporary SQLite DB and a local/ephemeral ChromaDB.
- **Location:** `src/backend/tests/integration/` — planned.
- **Tooling:** `pytest` + FastAPI test client.
- **Status:** pending.
- **Notes:** LLM/SMTP calls stubbed; verifies the shared error envelope and blocked-workflow paths.

### Frontend unit / component tests

- **Scope:** feature screens, shared components, state, RAG field presentation, accessibility hooks.
- **Location:** `src/frontend/src/**/__tests__/` — planned (`t03`+).
- **Tooling:** `npm test` (Vitest + React Testing Library target; `Pending implementation`).
- **Status:** pending.
- **Notes:** design-contract behavior verified against `docs/design/*.html`.

### Accessibility checks

- **Scope:** WCAG 2.1 AA — keyboard access, focus, accessible names, status-not-by-color-alone,
  responsive non-overlap (`NFR-USE-002`).
- **Location:** `src/frontend/src/shared/__tests__/` + a dedicated pass in `t22`.
- **Tooling:** `npm run test:a11y` (target; `Pending implementation`).
- **Status:** pending.

---

## Running Tests Locally

> Commands match those referenced by the task files. Exact runner flags are finalized in `t01`/`t03`.

```bash
# Backend (from repo root)
cd src/backend && pytest

# A single backend task's tests
cd src/backend && pytest tests/test_login_session.py

# Frontend
cd src/frontend && npm test

# A single frontend feature
cd src/frontend && npm test -- features/auth

# Accessibility pass (t22)
cd src/frontend && npm run test:a11y
```

---

## Test Data And Fixtures

- Backend: fixtures create a temporary SQLite database and seed users/roles per test; uploaded
  files use small in-repo sample documents; ChromaDB uses an ephemeral local collection. Fixtures
  live under `src/backend/tests/` and clean up on teardown. `Pending implementation`.
- Frontend: component tests use mocked API clients and fixture payloads under
  `src/frontend/src/**/__tests__/`. `Pending implementation`.
- No real provider secrets in tests: AI/SMTP are faked at the adapter boundary.

---

## Coverage Expectations

### Baseline coverage

- **Threshold:** `Pending implementation` (target: meaningful per-task coverage of acceptance
  criteria, not a blanket percentage).
- **Enforced by:** CI once configured.
- **Source:** `Pending implementation` (`t01`/`t03` test config).
- **Notes:** each task's Acceptance Criteria in its task file are the concrete coverage contract;
  evidence is recorded per task.

---

## CI Gates

### Test + lint gate

- **Command / Workflow:** `Pending implementation` (backend `pytest`, frontend `npm test` + lint).
- **Blocks merge:** intended yes, once CI exists.
- **Source:** `Pending implementation`.
- **Notes:** no CI workflow is committed yet; add it alongside `t01`/`t03`.

---

## Manual Verification

### UI design-contract review

- **Procedure:** compare each implemented screen against its `docs/design/*.html` reference
  (states, interactions, responsive, accessibility) per `CON-UI-001`.
- **Required when:** any UI task (`t03`, `t08`, `t09`, `t11`–`t20`, `t22`).
- **Evidence:** reviewer note / screenshot in the task's evidence file.

### LLM blocked-workflow check

- **Procedure:** with no valid LLM configuration, confirm upload and search are blocked with a clear
  reason and unblock when a valid configuration is restored (`FR-LLM-008`).
- **Required when:** `t10`, `t12`, `t15`.
- **Evidence:** note in the task's evidence file.

---

## Known Gaps

- No test suite, runner config, or CI workflow exists yet — all `Pending implementation` until
  `t01`/`t03` establish them.
- Coverage thresholds are intentionally unset until the suites exist; per-task acceptance criteria
  are the interim contract.
- End-to-end (browser) tests are out of scope for the baseline unless added later.
