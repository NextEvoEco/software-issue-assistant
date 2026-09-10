# Development Status

This file tracks the current runtime state of the repository.

Update it whenever the active intent, objective, task, role, or resume point changes.
Keep it lightweight and current.

---

## Current State

| Field                                      | Value                                                                                                                                                                                                                                                   |
| ------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Current Intent                             | i01-frontend-style-conformance (confirmed)                                                                                                                                                                                                              |
| Current Objective                          | o01-frontend-style-conformance (confirmed)                                                                                                                                                                                                              |
| Requirements Baseline (`srs`/`role-split`) | srs (consolidated SRS route)                                                                                                                                                                                                                            |
| Current Task                               | o01-t09-fonts-states-a11y (completed). o01 implementation tasks t01–t09 are done.                                                                                                                                                                       |
| Current Technical Objective (`o{NN}`)      | o01-frontend-style-conformance                                                                                                                                                                                                                          |
| Current Role                               | Software Engineer (o01 implementation complete; next is acceptance)                                                                                                                                                                                     |
| Progress                                   | t01–t09 complete. t09: 9-locale fonts + hover/focus/disabled/skeleton/field-error. Evidence: `docs/workflow/evidence/o01-t09-fonts-states-a11y.md`.                                                                                                     |
| Resume Point                               | o01 implementation tasks are done. Next is the o01 acceptance report (do not start a t10).                                                                                                                                                              |
| Next Action                                | Prepare the o01 acceptance report. Do not add `[dir="rtl"]` CSS, hex in `app/styles.css`, or a 20th `--color-*` token. Do not edit `docs/design/`. Focus ring stays `outline: 2px solid var(--color-primary)`.                                          |

---

## Active References

Fill paths only when the corresponding artifact exists.

| Artifact             | Path                                                                                                                                            |
| -------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------- |
| Intent               | docs/formulation/intents/i01-frontend-style-conformance.md                                                                                      |
| Objective            | docs/formulation/objectives/o01-frontend-style-conformance.md                                                                                   |
| Task Plan            | docs/workflow/tasks/o01/plan.md (9 tasks, draft)                                                                                                |
| Task                 | docs/workflow/tasks/o01/t09-fonts-states-a11y.md (completed)                                                                                    |
| Technical Goal       | docs/formulation/goals/g01-frontend-style-conformance.md                                                                                        |
| Technical Intent     | docs/formulation/intents/i01-frontend-style-conformance.md                                                                                      |
| Technical Interview  | docs/workflow/interviews/i06-o01-frontend-style-conformance.md                                                                                  |
| Technical Objective  | docs/formulation/objectives/o01-frontend-style-conformance.md                                                                                   |
| UI Design            | docs/design/ (16 畫面 light); docs/design/dark/ (dark); docs/design/ar/ + docs/design/dark/ar/ (ar RTL); docs/design/components.html (元件狀態) |
| Related Evidence     | docs/workflow/evidence/o01-t09-fonts-states-a11y.md; docs/workflow/evidence/o01-t08-ar-rtl-conformance.md; docs/workflow/evidence/o01-t07-dark-theme-conformance.md; docs/workflow/evidence/o01-t06-light-theme-conformance.md; docs/workflow/evidence/o01-t05-bootstrap-csp.md; docs/workflow/evidence/o01-t04-locale-font-loader.md; docs/workflow/evidence/o01-t03-theme-manager.md; docs/workflow/evidence/o01-t02-token-repository.md; docs/reports/gap/o01-gap-analysis.md |
| Goal                 | docs/formulation/goals/g01-frontend-style-conformance.md                                                                                        |
| Execution Boundaries | docs/workflow/boundaries/o01-t01-gap-analysis.md … o01-t09-fonts-states-a11y.md                                                                 |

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
