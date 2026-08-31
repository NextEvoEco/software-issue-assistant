---
id: "review-sba"
title: "Review SBA"
category: "review"
version: "1.0"
ai_role: "product-manager"
est_token_cost: 5000
depends_on:
  - ".adc/templates/specification/sba.md"
  - ".adc/templates/reports/review.md"
  - ".adc/templates/workflow/boundary.md"
  - ".adc/roles/product-manager.md"
  - ".adc/skills/interview/sba.md"
  - "docs/specs/sba.md"
outputs:
  - path: "docs/reports/review/review-sba-o{NN}-{slug}.md"
    description: "Review report generated from .adc/templates/reports/review.md"
  - path: "docs/specs/sba.md"
    description: "Reviewed Business Analysis or proposed adjustment"
---

# Review SBA

Review exactly one `docs/specs/sba.md` against its Objective, SBA Boundary, `sba` interview,
template, role ownership, and the role-split baseline contract.

## Command

```text
/adc-review sba [--file <sba-path>] [--objective <objective-path>] [--boundary <boundary-path>] [--interview <interview-path>] [--apply]
```

## Review Contract

Check that:

- front matter has `requirements_baseline: role-split`, `owner_role: product-manager`, and
  stable `refs.objective`, `refs.boundary`, and `refs.interview`;
- the SBA Boundary exists, is applicable to the same Objective, and is not confirmed with a
  stale or ambiguous scope;
- every business rule has exactly one stable `BA-{COMPONENT}-{SEQUENCE}` Trace ID;
- each rule is supported by the `sba` interview and records authority, conditions, outcome,
  exceptions, and unresolved questions where applicable;
- the document contains business analysis only and does not invent functional behavior,
  architecture, implementation details, source code, tests, or task planning;
- sibling `docs/specs/sfr.md` and `docs/specs/snfr.md` are either present for a complete
  baseline or explicitly reported as missing; do not silently mark SBA complete alone;
- template-defined sections and existing BA Trace IDs are preserved.

## Result and Execution

Return `approved`, `changes_requested`, or `stale`. Every finding includes severity, file and
section, violated contract, Trace ID impact, and corrective action. Use IDs such as
`REVIEW-SBA-001`.

Write the result as a Markdown report in `docs/reports/review/` using
`.adc/templates/reports/review.md`, and return the report path with the overall result.

By default, report findings without modifying files except setting the SBA status to
`confirmed` when the review result is `approved`. With `--apply`, modify only
`docs/specs/sba.md`; do not modify the interview, Boundary, Objective, sibling specifications,
engineering context, task, source, test, or evidence artifacts. Do not mark a Boundary
confirmed during artifact review.

An approved SBA can proceed with SFR and SNFR review, then downstream SDS/STS generation.
