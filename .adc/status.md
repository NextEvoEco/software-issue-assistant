# Development Status

This file tracks the current runtime state of the repository.

Update it whenever the active intent, objective, task, role, or resume point changes.
Keep it lightweight and current.

---

## Current State

| Field                                      | Value                                                                                                                                                                      |
| ------------------------------------------ | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Current Intent                             | i00-software-issue-assistant-product-baseline (confirmed; LLM i01 merged in)                                                                                              |
| Current Objective                          | o00-software-issue-assistant-product-baseline (confirmed; LLM o01 merged in)                                                                                             |
| Requirements Baseline (`srs`/`role-split`) | srs (consolidated SRS route)                                                                                                                                               |
| Current Task                               | Loop-safe stage `S09` (`t14`, `t16`) complete                                                                                                                           |
| Current Technical Objective (`o{NN}`)      | None (requirement track only)                                                                                                                                              |
| Current Role                               | Task Loop Orchestrator (`/adc-loop task s09`)                                                                                                                              |
| Progress                                   | `/adc-loop task s09` complete: implemented `t14-file-list-detail-deletion` (FileManagementService: list/filter, detail+coverage+timeline, soft-delete with 30d recovery/90d purge markers + audit; file-list screen) and `t16-retrieval-matching` (RetrievalService over a shared vector store, ranked chunks with source refs + similarity + threshold). Backend `pytest` 55 passed; frontend 31 passed (12 files); `npm run build` passed. Both tasks marked `completed`; evidence at `docs/workflow/evidence/o00-t14-*.md` and `o00-t16-*.md`. |
| Resume Point                               | S09 done. Completed tasks: `t01`–`t16`. Ready for stage `S10` (`t17` structured answer/confidence/trace, `t21` retention purge). |
| Next Action                                | Run `/adc-loop task s10` to execute `t17` and `t21` (dependencies `t15`/`t16`/`t09`/`t06`/`t14` all complete).                                                            |

---

## Active References

Fill paths only when the corresponding artifact exists.

| Artifact            | Path                                                                         |
| ------------------- | ---------------------------------------------------------------------------- |
| Intent              | docs/formulation/intents/i00-software-issue-assistant-product-baseline.md           |
| Objective           | docs/formulation/objectives/o00-software-issue-assistant-product-baseline.md        |
| Task Plan           | docs/workflow/tasks/o00/plan.md (22 tasks, draft)                            |
| Task                | docs/workflow/tasks/o00/t01..t22 (`t01`–`t16` completed; `t17`–`t22` pending) |
| Technical Goal      |                                                                              |
| Technical Intent    |                                                                              |
| Technical Interview |                                                                              |
| Technical Objective |                                                                              |
| UI Design           | docs/design/ui-components.md; docs/design/llm_settings.html (new draft screen for `i01-llm-connection-model-configuration`, not yet spec-referenced); also localized into docs/design/{ar,es,fr,ja,ko,ru,zh-cn,zh-tw}/llm_settings.html with the nav icon added to all existing pages in every locale |
| Related Evidence    | docs/specs/sts.md                                                            |
| Goal Interview      | docs/workflow/interviews/i02-g01-llm-connection-model-configuration.md       |
| Goal                | docs/formulation/goals/g00-product-goals-roadmap.md                          |
| Goal Review         | docs/reports/review/review-goal-g01-llm-connection-model-configuration.md (g01 已合併進 g00) |
| Intent Interview    | docs/workflow/interviews/i03-i01-llm-connection-model-configuration.md       |
| Objective Interview | docs/workflow/interviews/i04-o01-llm-connection-model-configuration.md       |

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
