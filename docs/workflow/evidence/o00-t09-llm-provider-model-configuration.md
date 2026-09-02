---
meta:
  type: evidence
  id: "o00-t09-llm-provider-model-configuration"
  title: "LLM provider/model configuration & clients"
  track: "requirement"
  status: "completed"
  author: human user
  generate: AI Model
  owner_role: "quality-engineer"
  executed_by: "Claude Code"
  execution_date: "2026-09-02"
  execution_time: "2026-09-02 14:40-14:55 +08:00"
  created: "2026-09-02"
  updated: "2026-09-02"
refs:
  goal: "docs/formulation/goals/g00-product-goals-roadmap.md"
  objective: "docs/formulation/objectives/o00-software-issue-assistant-product-baseline.md"
  requirements_baseline: "srs"
  task: "docs/workflow/tasks/o00/t09-llm-provider-model-configuration.md"
  execution_boundary: "docs/workflow/boundaries/o00-t09-llm-provider-model-configuration.md"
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
    - "docs/design/zh-tw/llm_settings.html"
relations:
  supersedes: []
  superseded_by: null
---

# Evidence: LLM provider/model configuration & clients

---

## 1. Summary

Verified the `t09` LLM configuration boundary as part of loop-safe stage `S05`. The backend provides
admin-only global LLM configuration with separate generation and embedding provider/model settings
across OpenAI / Claude / Ollama, `.env` secret reading with masking (never returning plaintext), and
per-provider model lists merged from four sources (static defaults, admin-maintained entries,
provider discovery, Ollama local discovery). A shared provider client backs an isolated admin-config
adapter and a runtime AI adapter (`CAS-INT-005` vs `CAS-INT-002`). The frontend provides an
admin-only LLM settings screen aligned to `docs/design/llm_settings.html`. Source and tests were
already present under `src/`; this loop iteration ran the suites and confirmed acceptance.

---

## 2. Files Verified

| File | Role |
| ---- | ---- |
| `src/backend/llm/models.py` | Provider enum, configuration model, static model defaults, secret env names. |
| `src/backend/llm/providers.py` | Shared provider client + isolated admin-config and runtime adapters. |
| `src/backend/llm/secrets.py` | `.env` secret reader + masking (`provider_secret_states`). |
| `src/backend/llm/service.py` | Admin-guarded config CRUD, model-list merge (4 sources), secret states. |
| `src/backend/llm/router.py` | `/api/admin/llm/configuration`, `/secrets`, `/models/{provider}/{purpose}`. |
| `src/backend/tests/test_llm_config.py` | Admin-only, secret masking, 4-source model-list tests. |
| `src/frontend/src/features/admin/llm/LLMSettingsScreen.tsx` | Admin LLM settings screen. |
| `src/frontend/src/features/admin/llm/__tests__/llm.test.tsx` | Screen render + model-list source tests. |

---

## 3. Behavior Confirmed

* Only admins can read or modify LLM configuration; a `user`-role request returns `403`.
* Generation and embedding are configured as independent provider+model pairs.
* Provider families are exactly OpenAI, Claude, Ollama; OpenAI remains the default configuration.
* Secrets are read from `.env` and returned only as `{configured, mask}`; the secret test confirms
  the plaintext (`sk-test-secret`, `anthropic-secret`) never appears in the response.
* Per-provider model lists merge `static_defaults`, `admin_entries`, `provider_discovery`, and
  `ollama_local_discovery`; admins can add custom entries.
* The runtime AI adapter and the admin-config adapter are separate boundaries sharing one
  `SharedProviderClient` (`CAS-INT-002` / `CAS-INT-005` isolation preserved).

---

## 4. Test Results

### Acceptance Criteria Verification

| Criterion | Result | Notes |
| --------- | ------ | ----- |
| Only admins can view/modify LLM provider/model config; users cannot via UI or API. | PASS | `test_only_admins_can_view_and_modify_llm_configuration` asserts user `403`, admin `200`. |
| Generation and embedding models are configured separately. | PASS | Distinct `generation_*`/`embedding_*` fields verified after save. |
| Admins select among OpenAI, Claude, Ollama; existing OpenAI support retained. | PASS | `providers == ["openai","claude","ollama"]`; OpenAI default configuration retained. |
| Secrets read from `.env`; UI/API/logs never contain plaintext (masked state only). | PASS | Secret test asserts plaintext absent; only `configured` + `mask` returned. |
| Per-provider model lists integrate the four sources; screen matches `llm_settings.html`. | PASS | Model-list test asserts all four source buckets; frontend test asserts source categories render. |

### Test Output

```text
cd src/backend && pytest tests/test_llm_config.py
4 passed

cd src/backend && pytest
31 passed

cd src/frontend && npm test -- --run features/admin/llm
3 passed
```

### UI Design Verification

| Design Reference | State / Check | Result | Notes |
| ---------------- | ------------- | ------ | ----- |
| `docs/design/llm_settings.html` | Admin-only generation + embedding config | PASS | Component test renders separate generation/embedding model configuration. |
| `docs/design/llm_settings.html` | Model-list source categories | PASS | Component test asserts source categories and admin-maintained entries render. |

---

## 5. Known Limitations

* Test connection, save/test separation state, runtime connection state log, and the centralized
  blocked/unblocked determination are owned by `t10` (LLM connection & blocking).
* Provider discovery uses an injectable `ProviderDiscovery`; the default is empty and real provider
  API discovery is wired when a live provider is configured.

---

## 6. Next Suggested Task

**Next task:** stage `S06` (`t08` account administration, `t10` LLM test connection & blocking)
from `docs/workflow/tasks/o00/plan.md`.
