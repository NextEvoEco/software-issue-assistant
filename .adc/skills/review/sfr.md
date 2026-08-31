---
id: "review-sfr"
title: "Review SFR"
category: "review"
version: "1.0"
ai_role: "requirements-facilitator"
est_token_cost: 5000
depends_on:
  - ".adc/templates/specification/sfr.md"
  - ".adc/templates/reports/review.md"
  - ".adc/templates/workflow/boundary.md"
  - ".adc/roles/requirements-facilitator.md"
  - ".adc/skills/interview/sfr.md"
  - "docs/specs/sfr.md"
outputs:
  - path: "docs/reports/review/review-sfr-o{NN}-{slug}.md"
    description: "Review report generated from .adc/templates/reports/review.md"
  - path: "docs/specs/sfr.md"
    description: "Reviewed Functional Requirements or proposed adjustment"
---

# Review SFR

Review exactly one `docs/specs/sfr.md` against its Objective, SFR Boundary, `sfr` interview,
template, role ownership, and the role-split baseline contract.

## Command

```text
/adc-review sfr [--file <sfr-path>] [--objective <objective-path>] [--boundary <boundary-path>] [--interview <interview-path>] [--apply]
```

## Review Contract

Check that:

- front matter has `requirements_baseline: role-split`, `owner_role: requirements-facilitator`,
  and stable `refs.objective`, `refs.boundary`, and `refs.interview`;
- the SFR Boundary exists, is applicable to the same Objective, and constrains the generated
  scope without hidden expansion;
- every functional requirement has exactly one stable `FR-{COMPONENT}-{SEQUENCE}` Trace ID;
- each requirement is externally observable, atomic, testable, and supported by the `sfr`
  interview;
- the document does not decide architecture, technical mechanisms, business authority,
  source code, tests, or task planning;
- sibling `docs/specs/snfr.md` and `docs/specs/sba.md` are either present for a complete
  baseline or explicitly reported as missing;
- template-defined sections and existing FR Trace IDs are preserved.

## Result and Execution

Return `approved`, `changes_requested`, or `stale`. Every finding includes severity, file and
section, violated contract, Trace ID impact, and corrective action. Use IDs such as
`REVIEW-SFR-001`.

Write the result as a Markdown report in `docs/reports/review/` using
`.adc/templates/reports/review.md`, and return the report path with the overall result.

By default, report findings without modifying files except setting the SFR status to
`confirmed` when the review result is `approved`. With `--apply`, modify only
`docs/specs/sfr.md`; do not modify the interview, Boundary, Objective, sibling specifications,
engineering context, task, source, test, or evidence artifacts. Do not mark a Boundary
confirmed during artifact review.

An approved SFR can proceed with SBA and SNFR review, then downstream SDS/STS generation.
