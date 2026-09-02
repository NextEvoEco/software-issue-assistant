---
meta:
  type: boundary
  id: "o00-t09-llm-provider-model-configuration"
  target: "task"
  operation: "execution"
  requirements_baseline: "srs"
  input_requirements_baseline: "srs"
  output_requirements_baseline: "not_applicable"
  phase: "implementation"
  status: "confirmed"
  creation_method: "plan"
  author: human user
  generate: AI Model
  owner_role: "delivery-planner"
  created: "2026-09-02"
  updated: "2026-09-02"
refs:
  objective: "docs/formulation/objectives/o00-software-issue-assistant-product-baseline.md"
  artifact: "docs/workflow/tasks/o00/t09-llm-provider-model-configuration.md"
  interview: "not available"
  impact_report: "not available"
  upstream:
    - "docs/workflow/tasks/o00/plan.md"
    - "docs/workflow/tasks/o00/t02-persistence-retrieval-foundation.md"
    - "docs/workflow/tasks/o00/t03-frontend-app-shell.md"
    - "docs/workflow/tasks/o00/t05-authorization-protected-routes.md"
    - "docs/specs/srs.md"
    - "docs/specs/sds.md"
    - "docs/specs/cas.md"
  source_artifacts: []
  primary: "docs/workflow/tasks/o00/plan.md"
  related:
    - "docs/design/llm_settings.html"
relations:
  depends_on:
    - "docs/workflow/tasks/o00/t02-persistence-retrieval-foundation.md"
    - "docs/workflow/tasks/o00/t03-frontend-app-shell.md"
    - "docs/workflow/tasks/o00/t05-authorization-protected-routes.md"
  supersedes: []
  superseded_by: null
  derived_from: []
  merged_from: []
trace_ids:
  expected: []
---

# Boundary: task — o00-t09-llm-provider-model-configuration

## 1. Purpose

Controls source, tests, and evidence for admin LLM configuration and the shared provider clients.

## 2. Scope

### In Scope

* Admin-only provider/model config, generation/embedding separation, 3 provider families,
  `.env` secret read (masked), per-provider model lists, shared provider client, LLM settings screen.

### Out of Scope

* Test connection, save/test separation, runtime state log, workflow blocking (t10).

## 3. Constraints

| Type | Constraint |
| ---- | ---------- |
| Authorization | Admin-only (FR-LLM-001). |
| Secret | No plaintext in UI/API/log (NFR-LLM-001, CAS-CON-006). |
| Adapter | Runtime (CAS-INT-002) vs admin-config (CAS-INT-005) isolated, shared client. |

## 4. Inputs

| Artifact | Required use |
| -------- | ------------ |
| Objective | Full product baseline delivery boundary. |
| Upstream artifact | t02/t03/t05; SDS-CMP-010; CAS-MOD-008. |
| Interview record | not available |
| Impact report | not available |

## 5. Expected Output

| Output | Path | Trace IDs | Acceptance condition |
| ------ | ---- | --------- | -------------------- |
| LLM config + clients | src/backend/llm/, frontend admin llm | `FR-LLM-001` | Config/model-list/secret tests pass. |
| Test code | src/backend/tests/test_llm_config.py | `FR-LLM-009` | Tests pass. |
| Evidence | docs/workflow/evidence/o00-t09-llm-provider-model-configuration.md | — | Test run recorded. |

## 6. Traceability Rules

* Preserve `refs.objective` and `refs.artifact`.
* Record upstream in `refs.upstream` and `relations.depends_on`.
* Introduce no new requirements beyond confirmed specifications.

### 6.1 Expected Trace IDs

* `FR-LLM-001`, `FR-LLM-002`, `FR-LLM-003`, `FR-LLM-004`, `FR-LLM-009`, `CON-LLM-001`, `NFR-LLM-001`

## 7. Open Questions

| # | Question | Owner | Status |
| - | -------- | ----- | ------ |
| 1 | Exact default model lists/update strategy decided in this task. | software-engineer | open |

## 8. Confirmation

**Confirmed by:** user
**Confirmed at:** 2026-09-02

> Signature: Confirmed by user on 2026-09-02; o00 task plan and all 22 Execution Task Boundaries approved for execution.

## 9. Change Control

Execution Task Boundary confirmed 2026-09-02. A confirmed boundary must not be silently expanded; changes require re-confirmation and marking downstream artifacts for review.
