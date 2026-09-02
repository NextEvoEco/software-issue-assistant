---
meta:
  type: task
  id: "o00-t09-llm-provider-model-configuration"
  title: "LLM provider/model configuration & clients"
  track: "requirement"
  status: "completed"
  complexity: "L"
  estimated_duration: "4 days"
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
  execution_boundary: "docs/workflow/boundaries/o00-t09-llm-provider-model-configuration.md"
  evidence: "docs/workflow/evidence/o00-t09-llm-provider-model-configuration.md"
  primary: "docs/workflow/tasks/o00/plan.md"
  related:
    - "docs/design/llm_settings.html"
    - "docs/design/zh-tw/llm_settings.html"
relations:
  depends_on:
    - "docs/workflow/tasks/o00/t02-persistence-retrieval-foundation.md"
    - "docs/workflow/tasks/o00/t03-frontend-app-shell.md"
    - "docs/workflow/tasks/o00/t05-authorization-protected-routes.md"
  supersedes: []
  superseded_by: null
---

# Task: LLM provider/model configuration & clients

> Implementation Task. Its Execution Task Boundary is separate from all specification Boundaries.

---

## 1. Purpose

After this task, admins manage global LLM configuration — provider family (OpenAI/Claude/Ollama),
separate generation and embedding models, and per-provider model lists — while `.env` secrets are
read but never exposed, and the shared multi-provider client (admin config adapter + runtime AI
adapter) is available to files/search/feedback (SDS-CMP-010, CAS-MOD-008, CAS-INT-002/005).

---

## 2. Boundary

### In Scope

* Admin-only global provider/model configuration; users cannot view/change (FR-LLM-001).
* Separate generation vs embedding model settings (FR-LLM-002).
* OpenAI/Claude/Ollama provider families (FR-LLM-003).
* `.env` secret read with masked presentation (FR-LLM-004, NFR-LLM-001).
* Per-provider model list/allowlist from static defaults, admin entries, provider discovery,
  Ollama local discovery (FR-LLM-009).
* Shared provider client foundation for admin-config adapter (CAS-INT-005) and runtime AI adapter
  (CAS-INT-002); LLM settings screen per `llm_settings.html`.

### Out of Scope

* Test connection, save/test separation, runtime state log, workflow blocking (t10).

---

## 3. Must / Must Not

### Must

* Enforce admin-only via t05 authorization (FR-LLM-001).
* Keep runtime AI adapter (CAS-INT-002) and admin config adapter (CAS-INT-005) isolated but
  sharing one underlying provider client.

### Must Not

* Return or log provider secret plaintext (NFR-LLM-001, CAS-CON-006).
* Hardcode exact model names in a way that blocks FR-LLM-009 sources.

## 4. Inputs

| Artifact | Source |
| -------- | ------ |
| LLM config component | docs/specs/sds.md (SDS-CMP-010, SDS-INT-005) |
| LLM requirements | docs/specs/srs.md (FR-LLM-001/002/003/004/009, CON-LLM-001) |
| LLM adapter architecture | docs/specs/cas.md (CAS-MOD-008, CAS-INT-002, CAS-INT-005) |
| LLM settings screen | docs/design/llm_settings.html |

## 5. Outputs

| Artifact | Path |
| -------- | ---- |
| LLM config + provider clients | src/backend/llm/ (config, providers, adapters) |
| LLM settings UI | src/frontend/src/features/admin/llm/ |
| Test code | src/backend/tests/test_llm_config.py |
| Execution Task Boundary | docs/workflow/boundaries/o00-t09-llm-provider-model-configuration.md |
| Evidence | docs/workflow/evidence/o00-t09-llm-provider-model-configuration.md |

## 6. Acceptance Criteria

* [x] Only admins can view/modify LLM provider/model config; users cannot via UI or API.
* [x] Generation and embedding models are configured separately.
* [x] Admins select among OpenAI, Claude, Ollama; existing OpenAI support retained.
* [x] Secrets read from `.env`; UI/API/logs never contain plaintext (masked state only).
* [x] Per-provider model lists integrate the four sources; screen matches `llm_settings.html`.

## 7. Test Plan

```
cd src/backend && pytest tests/test_llm_config.py
cd src/frontend && npm test -- features/admin/llm
```

## 8. Notes

t10 adds test connection + blocking on top; files/search/feedback runtime AI calls use this client.
