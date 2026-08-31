---
id: "review-goal"
title: "Review Goal"
category: "review"
version: "1.0"
ai_role: "project-manager"
est_token_cost: 4000
depends_on:
  - ".adc/templates/formulation/goal.md"
  - ".adc/templates/reports/review.md"
  - ".adc/templates/workflow/interview.md"
  - ".adc/roles/project-manager.md"
  - "docs/formulation/goals/g{NN}-{slug}.md"
  - "docs/formulation/intents/"
  - "docs/formulation/objectives/"
  - "docs/workflow/interviews/"
outputs:
  - path: "docs/reports/review/review-goal-g{NN}-{slug}.md"
    description: "Review report generated from .adc/templates/reports/review.md"
  - path: "docs/formulation/goals/g{NN}-{slug}.md"
    description: "Reviewed goal artifact or proposed adjustment"
---

# Review Goal

## 1. Purpose

Review one existing Goal against its formulation template, artifact-chain contract, source
traceability, scope, and confirmation state. The review must determine whether the Goal is
approved, requires changes, or is stale because its downstream chain is no longer valid.

## 2. Inputs

### 2.1 Syntax

```text
/adc-review goal [--file <goal-path>] [--interview <interview-path>] [--apply]
```

### 2.2 Resolution

- Resolve exactly one Goal from `--file` or the active artifact chain.
- Read the linked Intent, Objective, and interview record when their paths exist.
- Read the Goal template and Project Manager role before reviewing.
- Read referenced design or engineering documents only when the Goal cites them or depends on
  them for a confirmed decision.

## 3. Review Contract

Check all of the following:

- front matter matches `.adc/templates/formulation/goal.md` and has valid `meta.type`, `id`,
  `track`, `status`, `author`, `generate`, `owner_role`, `source`, and dates;
- exactly one Intent and one Objective are represented in the Artifact Chain;
- `refs.intent`, `refs.objective`, `refs.primary`, and relevant `refs.related` paths are
  present and point to the source chain;
- Purpose, Scope, Confirmed Decisions, and Success Condition describe one durable milestone,
  product direction, or technical decision boundary;
- Covers and Does Not Cover are explicit and do not silently expand the Goal;
- the Goal remains upstream framing and does not become an Intent, Objective, task plan,
  implementation design, specification, or evidence log;
- confirmed decisions are supported by the source or linked interview record;
- any changed Goal is checked for impact on its linked Intent and Objective.

When the review result is `approved`, set the Goal `status` to `confirmed`; the approved
review is the confirmation action for the target artifact. Do not silently rewrite the Goal,
its Intent, or its Objective during review.

## 4. Review Result

Return one overall result:

- `approved`: no blocking findings and the Goal is structurally and traceably valid;
- `changes_requested`: one or more findings must be corrected before downstream work;
- `stale`: an upstream source or Goal decision changed and the linked chain requires review or
  regeneration.

Each finding must include severity (`blocker`, `warning`, or `note`), the file and section,
the violated contract, and a concrete corrective action. Use stable IDs such as
`REVIEW-GOAL-001`.

## 5. Execution Rules

1. Review exactly one Goal per invocation.
2. Load the target, template, role, linked artifacts, and applicable interview record before
   reporting findings.
3. Preserve existing metadata and references when proposing an adjustment.
4. By default, do not modify files except setting the selected Goal status to `confirmed`
   when the review result is `approved`; return findings and a proposed patch or content
   change for any other adjustment.
5. With `--apply`, modify only the selected Goal and preserve its artifact identity. Never
   create or modify Intent, Objective, task, specification, source, test, or evidence files.
6. Stop when the Goal, its source, or its linked chain is missing or ambiguous.

## 6. Output

| Output        | Purpose                                                                                    |
| ------------- | ------------------------------------------------------------------------------------------ |
| Review report | Markdown report written to `docs/reports/review/` using `.adc/templates/reports/review.md` |
| Review result | Overall status, findings, traceability impact, and proposed or applied changes             |
| Goal artifact | Status updated to `confirmed` when approved; other changes require `--apply`               |

The handoff is to Intent review or Goal generation after all blocking findings are resolved.
