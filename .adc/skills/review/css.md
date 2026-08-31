---
id: "review-css"
title: "Review CSS"
category: "review"
version: "1.0"
ai_role: "structure-designer"
est_token_cost: 7000
depends_on:
  - ".adc/templates/specification/css.md"
  - ".adc/templates/reports/review.md"
  - ".adc/templates/workflow/boundary.md"
  - ".adc/roles/structure-designer.md"
  - "docs/formulation/objectives/o{NN}-{slug}.md"
  - "docs/specs/cas.md"
  - "docs/specs/cis.md"
  - "docs/specs/css.md"
  - "docs/workflow/boundaries/cas-b{NN}-{slug}.md"
  - "docs/workflow/boundaries/cis-b{NN}-{slug}.md"
  - "docs/workflow/boundaries/css-b{NN}-{slug}.md"
  - "docs/workflow/interviews/css-i{NN}-{slug}.md"
  - "docs/workflow/evidence/css-e{NN}-{slug}.md"
outputs:
  - path: "docs/reports/review/review-css-o{NN}-{slug}.md"
    description: "Review report generated from .adc/templates/reports/review.md"
  - path: "docs/specs/css.md"
    description: "Reviewed CSS or proposed adjustment"
---

# Review CSS

## 1. Purpose

Review one Coding Structure Specification (CSS) against its template, Objective, CAS, CIS,
their Boundaries, and the CSS Boundary. The review must ensure that the code structure is
complete, traceable, and free of behavioral or algorithmic decisions.

## 2. Inputs

```text
/adc-review css [--file <css-path>] [--cas <cas-path>] [--cis <cis-path>] [--objective <objective-path>] [--boundary <boundary-path>] [--apply]
```

- Resolve exactly one CSS, Objective, CAS, CIS, CAS Boundary, CIS Boundary, and CSS Boundary.
- Read the CSS template, structure-designer role, applicable interview, and impact evidence
  when their references exist.
- Compare changed CAS and CIS Boundary Trace IDs with related CSS content and stop on
  ambiguity.

## 3. Review Contract

Check that:

- front matter matches `.adc/templates/specification/css.md` and preserves Objective,
  Boundary, interview, impact-report, primary, related, and CAS/CIS upstream references;
- the CSS obeys the CSS Boundary's In Scope, Out of Scope, Constraints, and Expected Output;
- every structural item traces to valid CAS and/or CIS IDs and the source items exist;
- all changed CAS and CIS Boundary Trace IDs have their related structural items represented in
  the CSS and CSS Boundary;
- packages, modules, classes, functions, signatures, and file responsibilities are complete,
  non-circular, and consistent with CAS and CIS;
- the CSS defines structure only and introduces no behavior, algorithms, source code, test
  code, task, or execution-boundary content;
- template-defined sections and existing structural IDs are preserved when reviewing a
  revision.

## 4. Review Result

Return `approved`, `changes_requested`, or `stale`. Each finding must include severity
(`blocker`, `warning`, or `note`), file and section, violated contract, upstream Trace ID
impact, and corrective action. Use IDs such as `REVIEW-CSS-001`.

Write the result as a Markdown report in `docs/reports/review/` using
`.adc/templates/reports/review.md`, and return the report path with the overall result.

## 5. Execution Rules

1. Review exactly one CSS per invocation.
2. By default, return findings and a proposed adjustment without modifying files except
   setting the CSS status to `confirmed` when the review result is `approved`.
3. With `--apply`, modify only `docs/specs/css.md`; never modify CAS, CIS, Objective,
   Boundaries, interview, impact evidence, or downstream specifications.
4. When the review result is `approved`, update the CSS status to `confirmed`. Do not mark a
   Boundary confirmed during artifact review.
5. Stop rather than guess when upstream Trace IDs, dependency links, or Boundary scope are
   ambiguous.

## 6. Handoff

An approved CSS can proceed to STS review or implementation task splitting. A stale CAS, CIS,
or CSS requires review of affected STS and execution planning artifacts.
