---
id: "review-objective"
title: "Review Objective"
category: "review"
version: "1.0"
ai_role: "product-manager"
est_token_cost: 5000
depends_on:
  - ".adc/templates/formulation/objective.md"
  - ".adc/templates/reports/review.md"
  - ".adc/templates/workflow/interview.md"
  - ".adc/roles/product-manager.md"
  - "docs/formulation/objectives/o{NN}-{slug}.md"
  - "docs/formulation/goals/"
  - "docs/formulation/intents/"
  - "docs/workflow/interviews/"
  - "docs/design/"
  - "docs/engineering/"
outputs:
  - path: "docs/reports/review/review-objective-o{NN}-{slug}.md"
    description: "Review report generated from .adc/templates/reports/review.md"
  - path: "docs/formulation/objectives/o{NN}-{slug}.md"
    description: "Reviewed objective artifact or proposed adjustment"
---

# Review Objective

## 1. Purpose

Review one existing Objective against its formulation template, Goal-to-Intent-to-Objective
chain, deliverable boundary, constraints, success criteria, open questions, and confirmation
state. The review must determine whether the Objective is ready for Specification Boundaries,
requires changes, or is stale.

## 2. Inputs

### 2.1 Syntax

```text
/adc-review objective [--file <objective-path>] [--goal <goal-path>] [--intent <intent-path>] [--interview <interview-path>] [--apply]
```

### 2.2 Resolution

- Resolve exactly one Objective from `--file` or the active artifact chain.
- Read the linked Goal, Intent, and interview record when their paths exist.
- Read the Objective template and Product Manager role before reviewing.
- Read applicable `docs/design/` and `docs/engineering/` references when the Objective cites
  them or includes UI or technical constraints.

## 3. Review Contract

Check all of the following:

- front matter matches `.adc/templates/formulation/objective.md` and has valid `meta.type`,
  `id`, `track`, `status`, `author`, `generate`, `owner_role`, `source`, and dates;
- the Objective belongs to exactly one Goal and one Intent, unless it is an allowed bounded
  bug-fix or maintenance direct entry with the reason recorded;
- `refs.goal`, `refs.intent`, `refs.interview`, `refs.primary`, and relevant `refs.related`
  paths are preserved when those relationships are known;
- Goal, Background, Scope, Constraints, Success Criteria, Open Questions, and Confirmation
  are complete and mutually consistent;
- In Scope and Out of Scope define one bounded deliverable and do not silently expand into
  unrelated objectives;
- Success Criteria are observable or testable, including applicable UI states, interactions,
  responsive behavior, and accessibility checks;
- blocking Open Questions are resolved before confirmation, with owner and status recorded;
- the Objective defines what must be delivered and verified, not how to implement it, and does
  not become a task plan, specification, source, test, or evidence artifact;
- the Objective is concrete enough to provide the upstream boundary for SRS, SDS, STS, CAS,
  CIS, and CSS;
- any changed Objective is checked for impact on all six specification Boundaries and linked
  downstream artifacts.

When the review result is `approved`, set the Objective `status` to `confirmed`; the approved
review is the confirmation action for the target artifact. Do not silently rewrite the linked
Goal or Intent during review.

## 4. Review Result

Return one overall result:

- `approved`: no blocking findings and the Objective is ready for Boundary planning or
  specification generation;
- `changes_requested`: one or more findings must be corrected before Boundary planning;
- `stale`: the linked Goal, Intent, source, design reference, or technical constraint changed
  and the Objective or downstream Boundaries require review or regeneration.

Each finding must include severity (`blocker`, `warning`, or `note`), the file and section,
the violated contract, traceability impact, and a concrete corrective action. Use stable IDs
such as `REVIEW-OBJECTIVE-001`.

## 5. Execution Rules

1. Review exactly one Objective per invocation.
2. Load the target, template, role, linked artifacts, interview record, and applicable design
   or engineering references before reporting findings.
3. Preserve existing metadata and references when proposing an adjustment.
4. By default, do not modify files except setting the selected Objective status to `confirmed`
   when the review result is `approved`; return findings and a proposed patch or content
   change for any other adjustment.
5. With `--apply`, modify only the selected Objective and preserve its artifact identity. Never
   create or modify Goal, Intent, task, Boundary, specification, source, test, or evidence
   files.
6. Stop when the Objective, its source, or its linked chain is missing or ambiguous.

## 6. Output

| Output             | Purpose                                                                                    |
| ------------------ | ------------------------------------------------------------------------------------------ |
| Review report      | Markdown report written to `docs/reports/review/` using `.adc/templates/reports/review.md` |
| Review result      | Overall status, findings, traceability impact, and proposed or applied changes             |
| Objective artifact | Status updated to `confirmed` when approved; other changes require `--apply`               |

The handoff is to Objective confirmation, `/adc-plan srs`, or direct generation after all
blocking findings are resolved.
