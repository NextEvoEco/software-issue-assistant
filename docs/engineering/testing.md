# Testing Strategy

> **Language:** en
> **Status:** template scaffold, not completed documentation.

---

## Writing Method

- Describe tests that exist and can be run.
- Source commands from package scripts, task runners, CI files, or documented tooling.
- Do not describe aspirational test levels as implemented.
- Keep coverage thresholds aligned with enforced configuration.
- Mark unavailable test layers as `Not applicable: {reason}` or `Pending implementation`.

---

## Test Levels

> Tooling below is **confirmed** by
> [o01-engineering-baseline](../formulation/objectives/o01-engineering-baseline.md) §3 Q3, and
> maps to the Unit/Integration/E2E layers already defined in `docs/specs/sts.md`
> (`STS-TC-UNIT-*`, `STS-TC-INT-*`, `STS-TC-E2E-*`). No test code exists yet — all entries are
> `pending`.

### Frontend Unit / Integration

- **Scope:** Isolated component, hook, and state logic; corresponds to the frontend portion of
  `STS-TC-UNIT-*` (e.g. `STS-TC-UNIT-003` settings state)
- **Location:** `Pending implementation` (co-located with source per the eventual CSS-approved
  layout)
- **Tooling:** Vitest + Testing Library
- **Status:** pending
- **Notes:** `Pending implementation`.

### Backend Unit

- **Scope:** Isolated service/domain logic; corresponds to the backend portion of
  `STS-TC-UNIT-*` (e.g. `STS-TC-UNIT-001` identity/session outcome)
- **Location:** `Pending implementation`
- **Tooling:** pytest
- **Status:** pending
- **Notes:** `Pending implementation`.

### Backend Integration

- **Scope:** API/service/adapter/persistence interaction; corresponds to `STS-TC-INT-*`
- **Location:** `Pending implementation`
- **Tooling:** pytest + FastAPI `TestClient` / `httpx`
- **Status:** pending
- **Notes:** `Pending implementation`.

### End-To-End

- **Scope:** Full user workflows through the UI; corresponds to `STS-TC-E2E-*`
- **Location:** `Pending implementation`
- **Tooling:** Playwright
- **Status:** pending
- **Notes:** `Pending implementation`.

---

## Running Tests Locally

```bash
Pending implementation — no test commands exist yet.
```

---

## Test Data And Fixtures

`Pending implementation`.

---

## Coverage Expectations

`Pending implementation` — no coverage threshold has been confirmed yet. Record it here if and
when a technical round decides one.

---

## CI Gates

`Pending implementation` — CI/CD is explicitly out of scope for
[o01-engineering-baseline](../formulation/objectives/o01-engineering-baseline.md); record CI
gates here once a later technical round confirms them.

---

## Manual Verification

`Pending implementation`.

---

## Known Gaps

- No test code exists yet; this is expected at the current specification/planning phase, not a
  defect. See [o01-engineering-baseline](../formulation/objectives/o01-engineering-baseline.md)
  and `docs/workflow/tasks/o00/t01-foundation-infrastructure.md` for the confirmed tooling and
  the task that will first produce runnable tests.
