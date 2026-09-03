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
| Current Task                               | Loop-safe stage `S13` (`t20`) complete                                                                                                                                   |
| Current Technical Objective (`o{NN}`)      | None (requirement track only)                                                                                                                                              |
| Current Role                               | Task Loop Orchestrator (`/adc-loop task s13`)                                                                                                                              |
| Progress                                   | `/adc-loop task s13` complete: implemented `t20-new-issue-enrichment` (NewIssueService: 15-field Issue creation with no type/severity/status/source, Feedback History list/summary/detail/filters, enrich→retrievable via shared vector store; New Issue modal + Feedback History screen). Backend `pytest` 73 passed; frontend 37 passed (16 files); `npm run build` passed. Task marked `completed`; evidence at `docs/workflow/evidence/o00-t20-*.md`. |
| Resume Point                               | S13 done. Completed tasks: `t01`–`t21` except `t22`. Ready for stage `S14` (`t22` accessibility & consistent RAG presentation) — the final task. |
| Next Action                                | Run `/adc-loop task s14` to execute `t22` (depends on `t11`, `t14`, `t17`, `t20` — complete). After `t22`, all 22 tasks are done; `/adc-loop test` can run the system test. |

---

## Active References

Fill paths only when the corresponding artifact exists.

| Artifact            | Path                                                                         |
| ------------------- | ---------------------------------------------------------------------------- |
| Intent              | docs/formulation/intents/i00-software-issue-assistant-product-baseline.md           |
| Objective           | docs/formulation/objectives/o00-software-issue-assistant-product-baseline.md        |
| Task Plan           | docs/workflow/tasks/o00/plan.md (22 tasks, draft)                            |
| Task                | docs/workflow/tasks/o00/t01..t22 (`t01`–`t21` completed; `t22` pending) |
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
