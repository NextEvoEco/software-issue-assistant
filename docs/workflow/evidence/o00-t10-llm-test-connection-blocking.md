---
meta:
  type: evidence
  id: "o00-t10-llm-test-connection-blocking"
  title: "LLM test connection & workflow blocking"
  track: "requirement"
  status: "completed"
  author: human user
  generate: AI Model
  owner_role: "quality-engineer"
  executed_by: "Claude Code"
  execution_date: "2026-09-02"
  execution_time: "2026-09-02 15:05-15:25 +08:00"
  created: "2026-09-02"
  updated: "2026-09-02"
refs:
  goal: "docs/formulation/goals/g00-product-goals-roadmap.md"
  objective: "docs/formulation/objectives/o00-software-issue-assistant-product-baseline.md"
  requirements_baseline: "srs"
  task: "docs/workflow/tasks/o00/t10-llm-test-connection-blocking.md"
  execution_boundary: "docs/workflow/boundaries/o00-t10-llm-test-connection-blocking.md"
  specifications:
    - "docs/specs/srs.md"
    - "docs/specs/sds.md"
    - "docs/specs/cas.md"
    - "docs/specs/cis.md"
    - "docs/specs/css.md"
    - "docs/specs/sts.md"
  primary: "docs/workflow/tasks/o00/plan.md"
  related:
    - "docs/design/llm_settings.html"
relations:
  supersedes: []
  superseded_by: null
---

# Evidence: LLM test connection & workflow blocking

---

## 1. Summary

Implemented and verified the `t10` LLM connection/blocking boundary (stage `S06`), extending the
`t09` LLM module. Added an admin test-connection operation (diagnostic only, never persisted as a
configure state), a runtime connection state log kept distinct from test results, and a centralized
blocked/unblocked determination based on active provider/model, `.env` secret readability, and the
latest runtime connection state. The blocking status is exposed to any authenticated workflow so
upload/search (future tasks) consume one shared source. The LLM settings screen now runs a
diagnostic test connection and explains the determination basis.

---

## 2. Files Changed

| File | Change Type | Description |
| ---- | ----------- | ----------- |
| `src/backend/llm/connection.py` | created | Probe boundary, ConnectionTestResult, runtime-state log, blocking determination. |
| `src/backend/llm/service.py` | modified | Added `active_configuration()` (no admin gate) for the blocking check. |
| `src/backend/llm/router.py` | modified | Added `/test-connection`, `/runtime-state` (admin) and `/api/llm/blocking-status` (any auth). |
| `src/backend/llm/__init__.py` | modified | Exported `LLMConnectionService`. |
| `src/backend/app/main.py` | modified | Wired LLMConnectionService + blocking router. |
| `src/backend/tests/test_llm_connection_blocking.py` | created | Save/test separation, non-persistence, runtime-state → blocking, blocked-without-config. |
| `src/frontend/src/features/admin/llm/LLMSettingsScreen.tsx` | modified | Diagnostic test-connection result + workflow-status panel. |
| `src/frontend/src/features/admin/llm/__tests__/connection.test.tsx` | created | Diagnostic test + determination-basis UI tests. |

---

## 3. Behavior Added

* `POST /api/admin/llm/test-connection` probes the active provider/model for a purpose and returns
  a diagnostic `{ok, provider, model, purpose, error}`; it does not write any `verified`/configure
  state (asserted against the stored configuration document).
* Configuration still saves independently of a passing test (provider offline still saves).
* `record_runtime_state(...)` writes to a separate `llm_runtime_connection` collection; admins read
  it via `GET /api/admin/llm/runtime-state`.
* `GET /api/llm/blocking-status` returns `{blocked, reasons, active_*_provider, contact_admin}` using
  active provider/model + `.env` secret readability + latest runtime state — never solely a past
  test result — and is readable by any authenticated user.
* No provider secret plaintext appears in any connection result, runtime state, or blocking payload.

---

## 4. Test Results

### Acceptance Criteria Verification

| Criterion | Result | Notes |
| --------- | ------ | ----- |
| Config saves without passing test connection; provider offline still saves. | PASS | `test_config_saves_independently_of_test_connection` saves with a failing probe. |
| Test connection runs on current or saved config; result diagnostic only, not persisted. | PASS | `test_test_connection_result_is_not_persisted_as_configure_state`. |
| Runtime connection failures are logged distinctly from test results; no secret plaintext. | PASS | `test_runtime_state_is_logged_distinctly_and_drives_blocking`; separate collection. |
| No valid LLM config → upload/search blocked with reason + admin path; unblock when restored. | PASS | `test_workflows_blocked_without_valid_configuration`; unblocked when config+secret present. |
| Blocking determination is one shared source, not reimplemented per feature. | PASS | Single `LLMConnectionService.blocking_status()` behind `/api/llm/blocking-status`. |

### Test Output

```text
cd src/backend && pytest tests/test_llm_connection_blocking.py
4 passed

cd src/backend && pytest
39 passed

cd src/frontend && npm test -- --run features/admin/llm
5 passed

cd src/frontend && npm run build
built in 2.50s
```

### UI Design Verification

| Design Reference | State / Check | Result | Notes |
| ---------------- | ------------- | ------ | ----- |
| `docs/design/llm_settings.html` | Diagnostic test-connection result | PASS | Test connection reveals a diagnostic-only result, separate from save. |
| `docs/design/llm_settings.html` | Workflow status + determination basis | PASS | Panel shows ready/blocked and explains the determination basis. |

---

## 5. Known Limitations

* `StandardLLMConnectionProbe` treats a missing secret as failure and is otherwise optimistic; real
  provider reachability is performed through the provider client (adapter boundary) when a live
  provider is configured. Tests inject a fake probe.
* Upload (`t12`/`t13`) and search (`t15`/`t17`) will call `blocking_status()` / `record_runtime_state`
  to enforce and observe blocking; those consumers land in their own tasks.

---

## 6. Next Suggested Task

**Next task:** stage `S07` (`t12` file upload, `t15` search input/clarification) from
`docs/workflow/tasks/o00/plan.md`.
