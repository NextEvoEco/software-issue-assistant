---
id: "review-snfr"
title: "Review SNFR"
category: "review"
version: "1.0"
ai_role: "technical-architect"
est_token_cost: 5000
depends_on:
  - ".adc/templates/specification/snfr.md"
  - ".adc/templates/reports/review.md"
  - ".adc/templates/workflow/boundary.md"
  - ".adc/roles/technical-architect.md"
  - ".adc/skills/interview/snfr.md"
  - "docs/specs/snfr.md"
outputs:
  - path: "docs/reports/review/review-snfr-o{NN}-{slug}.md"
    description: "Review report generated from .adc/templates/reports/review.md"
  - path: "docs/specs/snfr.md"
    description: "Reviewed Non-Functional Requirements or proposed adjustment"
---

# Review SNFR

Review exactly one `docs/specs/snfr.md` against its requirement Objective, optional technical
Objective, SNFR Boundary, `snfr` interview, template, role ownership, and the role-split
baseline contract.

## Command

```text
/adc-review snfr [--file <snfr-path>] [--objective <objective-path>] [--technical-objective <technical-objective-path>] [--boundary <boundary-path>] [--interview <interview-path>] [--apply]
```

## Review Contract

Check that:

- front matter has `requirements_baseline: role-split`, `owner_role: technical-architect`,
  stable `refs.objective`, `refs.boundary`, and `refs.interview`, and preserves
  `refs.technical_objective` when an `o{NN}` engineering decision is relevant;
- the SNFR Boundary exists, is applicable to the same requirement Objective, and does not
  silently absorb an Engineering Baseline decision;
- every requirement has exactly one stable `NFR-{COMPONENT}-{SEQUENCE}` Trace ID;
- each requirement is measurable or has an explicit verification method, and is supported by
  the `snfr` interview or a confirmed engineering constraint;
- the document contains quality requirements and enforceable constraints, not unresolved
  architecture options, source code, tests, or task planning;
- sibling `docs/specs/sfr.md` and `docs/specs/sba.md` are either present for a complete
  baseline or explicitly reported as missing;
- template-defined sections and existing NFR Trace IDs are preserved.

## Result and Execution

Return `approved`, `changes_requested`, or `stale`. Every finding includes severity, file and
section, violated contract, Trace ID impact, and corrective action. Use IDs such as
`REVIEW-SNFR-001`.

Write the result as a Markdown report in `docs/reports/review/` using
`.adc/templates/reports/review.md`, and return the report path with the overall result.

By default, report findings without modifying files except setting the SNFR status to
`confirmed` when the review result is `approved`. With `--apply`, modify only
`docs/specs/snfr.md`; do not modify the interview, Boundary, Objective, engineering context,
sibling specifications, task, source, test, or evidence artifacts. Do not mark a Boundary
confirmed during artifact review.

An approved SNFR can proceed with SFR and SBA review, then downstream SDS/STS generation.
