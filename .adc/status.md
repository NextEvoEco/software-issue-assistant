# Development Status

This file tracks the current runtime state of the repository.

Update it whenever the active intent, objective, task, role, or resume point changes.
Keep it lightweight and current.

---

## Current State

| Field                                      | Value                                                                                                                                                                      |
| ------------------------------------------ | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Current Intent                             | i00-software-issue-assistant-product-baseline (approved)                                                                                                                   |
| Current Objective                          | o00-software-issue-assistant-product-baseline (approved)                                                                                                                   |
| Requirements Baseline (`srs`/`role-split`) | srs (consolidated SRS route)                                                                                                                                               |
| Current Task                               | None (formulation phase complete)                                                                                                                                          |
| Current Technical Objective (`o{NN}`)      | None (requirement track only)                                                                                                                                              |
| Current Role                               | Test Analyst                                                                                                                                                               |
| Progress                                   | STS generation complete: draft STS Boundary and Software Test Specification created from the full specification graph.                                                     |
| Resume Point                               | Review and confirm `docs/specs/sts.md` and `docs/workflow/boundaries/sts-b00-software-issue-assistant-product-baseline.md`; then proceed to implementation task splitting. |
| Next Action                                | `/adc-review sts` or `/adc-plan task`                                                                                                                                      |

---

## Active References

Fill paths only when the corresponding artifact exists.

| Artifact            | Path                                                                         |
| ------------------- | ---------------------------------------------------------------------------- |
| Intent              | docs/formulation/intents/i00-software-issue-assistant-product-baseline.md    |
| Objective           | docs/formulation/objectives/o00-software-issue-assistant-product-baseline.md |
| Task                |                                                                              |
| Technical Goal      |                                                                              |
| Technical Intent    |                                                                              |
| Technical Interview |                                                                              |
| Technical Objective |                                                                              |
| UI Design           | docs/design/ui-components.md                                                 |
| Related Evidence    | docs/specs/sts.md                                                            |

---

## Cross-Track Links

List pairs when a technical Objective (`o{NN}`) was branched off from, or is blocking, a
requirement-track item (`i{NN}`/`o{NN}`). Leave empty when there are none.

| Requirement Artifact | Technical Artifact | Relationship |
| -------------------- | ------------------ | ------------ |
|                      |                    |              |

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
