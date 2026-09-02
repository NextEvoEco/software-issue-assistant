---
meta:
  type: task
  id: "o00-t10-llm-test-connection-blocking"
  title: "LLM test connection & workflow blocking"
  track: "requirement"
  status: "completed"
  complexity: "M"
  estimated_duration: "2-3 days"
  source: "o00 task plan"
  author: human user
  generate: AI Model
  created: "2026-09-02"
  updated: "2026-09-02"
  owner_role: "software-engineer"
refs:
  goal: "docs/formulation/goals/g00-product-goals-roadmap.md"
  objective: "docs/formulation/objectives/o00-software-issue-assistant-product-baseline.md"
  requirements_baseline: "srs"
  specifications:
    - "docs/specs/srs.md"
    - "docs/specs/sds.md"
    - "docs/specs/cas.md"
    - "docs/specs/cis.md"
    - "docs/specs/css.md"
    - "docs/specs/sts.md"
  execution_boundary: "docs/workflow/boundaries/o00-t10-llm-test-connection-blocking.md"
  evidence: "docs/workflow/evidence/o00-t10-llm-test-connection-blocking.md"
  primary: "docs/workflow/tasks/o00/plan.md"
  related:
    - "docs/design/llm_settings.html"
relations:
  depends_on:
    - "docs/workflow/tasks/o00/t09-llm-provider-model-configuration.md"
  supersedes: []
  superseded_by: null
---

# Task: LLM test connection & workflow blocking

> Implementation Task. Its Execution Task Boundary is separate from all specification Boundaries.

---

## 1. Purpose

After this task, admins test provider connectivity independently of saving config; the system logs
runtime connection state separately from test results; and a centralized determination blocks
upload/search and other LLM-dependent workflows when there is no valid LLM configuration
(SDS-FLOW-006, SDS-FLOW-007, CAS-CON-007, BA-LLM-001).

---

## 2. Boundary

### In Scope

* Test connection against current input or saved config; save succeeds independently (FR-LLM-005).
* Test-connection-state as diagnostic only, not persisted configure state (FR-LLM-006).
* Runtime connection state log, separate from test results, no secret plaintext (FR-LLM-007).
* Centralized blocked/unblocked determination (active provider/model + `.env` secret readability +
  latest runtime state) shared by upload and consultation (FR-LLM-008, BA-LLM-001, CAS-CON-007).

### Out of Scope

* Provider config/model lists (t09); the per-feature blocked UI states consume this determination.

---

## 3. Must / Must Not

### Must

* Keep save and test as separate operations (FR-LLM-005).
* Provide one determination source for files (t12/t13) and search (t15/t17) to consume (CAS-CON-007).

### Must Not

* Persist a "verified" configure state or base blocking solely on historical test results
  (FR-LLM-006, BA-LLM-001).

## 4. Inputs

| Artifact | Source |
| -------- | ------ |
| LLM config + clients | t09 output |
| Blocking flow design | docs/specs/sds.md (SDS-FLOW-006, SDS-FLOW-007) |
| Blocking constraint | docs/specs/cas.md (CAS-CON-007), srs (FR-LLM-005/006/007/008, BA-LLM-001) |

## 5. Outputs

| Artifact | Path |
| -------- | ---- |
| Test connection + blocking | src/backend/llm/connection/, src/backend/llm/blocking/ |
| Test/runtime state UI | src/frontend/src/features/admin/llm/ |
| Test code | src/backend/tests/test_llm_connection_blocking.py |
| Execution Task Boundary | docs/workflow/boundaries/o00-t10-llm-test-connection-blocking.md |
| Evidence | docs/workflow/evidence/o00-t10-llm-test-connection-blocking.md |

## 6. Acceptance Criteria

* [x] Config saves without passing test connection; provider offline still saves.
* [x] Test connection runs on current or saved config; result shown as diagnostic only, not persisted.
* [x] Runtime connection failures are logged distinctly from test results; no secret plaintext.
* [x] With no valid LLM config, upload/search workflows report blocked with reason + admin path;
  they unblock when valid config is restored.
* [x] Blocking determination is one shared source, not reimplemented per feature.

## 7. Test Plan

```
cd src/backend && pytest tests/test_llm_connection_blocking.py
```

## 8. Notes

t12/t13 (files) and t15/t17 (search) consume this determination for their blocked states.
