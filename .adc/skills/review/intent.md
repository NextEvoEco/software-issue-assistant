---
id: "review-intent"
title: "Review Intent"
category: "review"
version: "1.0"
ai_role: "product-manager"
est_token_cost: 4000
depends_on:
  - ".adc/templates/formulation/intent.md"
  - ".adc/templates/reports/review.md"
  - ".adc/templates/workflow/interview.md"
  - ".adc/roles/product-manager.md"
  - "docs/formulation/intents/i{NN}-{slug}.md"
  - "docs/formulation/goals/"
  - "docs/formulation/objectives/"
  - "docs/workflow/interviews/"
outputs:
  - path: "docs/reports/review/review-intent-i{NN}-{slug}.md"
    description: "Review report generated from .adc/templates/reports/review.md"
  - path: "docs/formulation/intents/i{NN}-{slug}.md"
    description: "Reviewed intent artifact or proposed adjustment"
---

# Review Intent

## 1. Purpose

Review one existing Intent against its formulation template, Goal-to-Intent-to-Objective
chain, original request, scope, constraints, unknowns, and source traceability. The review
must determine whether the Intent is approved, requires clarification or changes, or is stale.

## 2. Inputs

### 2.1 Syntax

```text
/adc-review intent [--file <intent-path>] [--goal <goal-path>] [--interview <interview-path>] [--apply]
```

### 2.2 Resolution

- Resolve exactly one Intent from `--file` or the active artifact chain.
- Read the linked Goal, expected Objective, and interview record when their paths exist.
- Read the Intent template and Product Manager role before reviewing.
- Read referenced design or engineering documents only when the Intent cites them or depends
  on them for a confirmed constraint.

## 3. Review Contract

Check all of the following:

- front matter matches `.adc/templates/formulation/intent.md` and has valid `meta.type`, `id`,
  `track`, `status`, `author`, `generate`, `owner_role`, `source`, and dates;
- the Intent belongs to exactly one Goal and maps to exactly one Objective;
- `refs.goal`, `refs.interview`, `refs.objective`, `refs.design`, and `refs.tech` are preserved
  when those relationships are known;
- Original Request preserves the user's framing without turning it into a solution plan;
- Motivation explains why the request matters;
- Known Constraints contain confirmed facts, while Unknowns contain unresolved decisions;
- the Intent remains a request interpretation and does not become an Objective, task plan,
  implementation design, specification, or evidence log;
- requirement-track technical concerns are identified for technical follow-up instead of being
  silently resolved inside the Intent;
- any changed Intent is checked for impact on its linked Objective and downstream Boundary
  chain.

When the review result is `approved`, set the Intent `status` to `confirmed`; the approved
review is the confirmation action for the target artifact. Do not silently rewrite the linked
Goal or Objective during review.

## 4. Review Result

Return one overall result:

- `approved`: no blocking findings and the Intent is structurally and traceably valid;
- `changes_requested`: one or more findings must be corrected before Objective work;
- `stale`: the linked Goal, source request, or confirmed constraint changed and the Intent chain
  requires review or regeneration.

Each finding must include severity (`blocker`, `warning`, or `note`), the file and section,
the violated contract, and a concrete corrective action. Use stable IDs such as
`REVIEW-INTENT-001`.

## 5. Execution Rules

1. Review exactly one Intent per invocation.
2. Load the target, template, role, linked artifacts, and applicable interview record before
   reporting findings.
3. Preserve existing metadata and references when proposing an adjustment.
4. By default, do not modify files except setting the selected Intent status to `confirmed`
   when the review result is `approved`; return findings and a proposed patch or content
   change for any other adjustment.
5. With `--apply`, modify only the selected Intent and preserve its artifact identity. Never
   create or modify Goal, Objective, task, specification, source, test, or evidence files.
6. Stop when the Intent, its source, or its linked chain is missing or ambiguous.

## 6. Output

| Output          | Purpose                                                                                    |
| --------------- | ------------------------------------------------------------------------------------------ |
| Review report   | Markdown report written to `docs/reports/review/` using `.adc/templates/reports/review.md` |
| Review result   | Overall status, findings, traceability impact, and proposed or applied changes             |
| Intent artifact | Status updated to `confirmed` when approved; other changes require `--apply`               |

The handoff is to Objective review or Intent generation after all blocking findings are
resolved.
