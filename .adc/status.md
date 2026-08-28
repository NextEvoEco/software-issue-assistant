# Development Status

This file tracks the current runtime state of the repository.

Update it whenever the active intent, objective, task, role, or resume point changes.
Keep it lightweight and current.

---

## Current State

| Field                                      | Value                                                                                                                                                                      |
| ------------------------------------------ | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Current Intent                             | i00-software-issue-assistant-product-baseline (approved)                                                                                                                   |
| Current Objective                          | o00-software-issue-assistant-product-baseline (confirmed 2026-08-27)                                                                                                       |
| Requirements Baseline (`srs`/`role-split`) | srs (consolidated SRS route)                                                                                                                                               |
| Current Task                               | T01 `foundation-infrastructure` (first in dependency order; status: pending)                                                                                              |
| Current Technical Objective (`o{NN}`)      | o01-engineering-baseline (confirmed)                                                                                                                                        |
| Current Role                               | Technical Architect (just completed) / Delivery Planner (next)                                                                                                             |
| Progress                                   | Full specification chain (SRS/SDS/CAS/CIS/CSS/STS) approved. `/adc-plan task` complete: 7-task plan (T01–T07), 100% Trace ID coverage. `/adc-interview engineering` complete: technical Objective o01 confirmed (npm/Vite/TS-strict/ESLint+Prettier frontend; pip+requirements.txt/ruff/mypy backend; Vitest+Testing Library+Playwright / pytest+TestClient testing; exact-pin dependency strategy). All 7 Execution Task Boundaries (T01–T07) confirmed 2026-08-27/28. CSS bumped to v0.1.2: source root consolidated from parallel `frontend/`/`backend/` to a single `src/` with `src/frontend/` and `src/backend/`; all task/Boundary/engineering-doc paths updated to match. |
| Resume Point                               | All blockers resolved: Objective o00 confirmed, all 7 Execution Task Boundaries confirmed, engineering baseline (o01) confirmed, `src/` path constraint applied everywhere. T01 is ready to execute (or re-execute under the new `src/` paths — an external, out-of-session `/adc-generate source` run previously produced scaffold code under the old `frontend/`/`backend/` paths, but no source files currently exist on disk under either the old or new convention). |
| Next Action                                | Begin/resume T01 execution under the new `src/frontend/`, `src/backend/` paths: generate source code, generate test code, run tests, produce evidence at `docs/workflow/evidence/o00-t01-foundation-infrastructure.md`.              |

---

## Active References

Fill paths only when the corresponding artifact exists.

| Artifact            | Path                                                                         |
| ------------------- | ---------------------------------------------------------------------------- |
| Intent              | docs/formulation/intents/i00-software-issue-assistant-product-baseline.md    |
| Objective           | docs/formulation/objectives/o00-software-issue-assistant-product-baseline.md |
| Task Plan           | docs/workflow/tasks/o00/plan.md                                             |
| Task                | docs/workflow/tasks/o00/t01-foundation-infrastructure.md                    |
| Technical Goal      | docs/formulation/goals/o01-engineering-baseline.md                          |
| Technical Intent    | docs/formulation/intents/o01-engineering-baseline.md                        |
| Technical Interview | docs/workflow/interviews/o01-engineering-baseline.md                        |
| Technical Objective | docs/formulation/objectives/o01-engineering-baseline.md                     |
| UI Design           | docs/design/ui-components.md                                                 |
| Related Evidence    | docs/specs/sts.md (no task evidence yet — execution has not started)         |

---

## Cross-Track Links

List pairs when a technical Objective (`o{NN}`) was branched off from, or is blocking, a
requirement-track item (`i{NN}`/`o{NN}`). Leave empty when there are none.

| Requirement Artifact | Technical Artifact | Relationship |
| -------------------- | ------------------ | ------------ |
| o00-software-issue-assistant-product-baseline (esp. T01 task/Boundary) | o01-engineering-baseline | o01 supplies the toolchain/testing/dependency-pinning decisions T01 needs before it can execute; o01 does not alter o00's product scope. |

---

## Resume Order

Any AI tool resuming work should read files in this order:

```text
1. README.md
2. AGENTS.md
3. CLAUDE.md                    # optional
4. .adc/status.md           # you are here
5. .adc/memory.md
6. Current Intent
7. Current Objective
8. Current Task
9. UI Design References         # required for UI-related work
10. Project Context             # as required
11. Related Evidence            # as required
```

If a referenced artifact does not exist yet, continue with the next relevant file and update the repository state when appropriate.

---

## Update Rules

- Use this file for current runtime state, not durable memory
- Keep entries concise and current
- Replace outdated values instead of appending chat-like logs
- Store cross-session discoveries in `.adc/memory.md`
- Store completed implementation results in evidence artifacts
- Keep the applicable `docs/design/` paths visible while UI work is active

---

## Starter Notes

- Leave fields blank until the project starts
- Do not pre-fill old project history into this file
- Keep the structure stable so future AI sessions can resume reliably
