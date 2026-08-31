---
id: "review-sts"
title: "Review STS"
category: "review"
version: "1.0"
ai_role: "test-analyst"
est_token_cost: 8000
depends_on:
  - ".adc/templates/specification/sts.md"
  - ".adc/templates/reports/review.md"
  - ".adc/templates/workflow/boundary.md"
  - ".adc/roles/test-analyst.md"
  - "docs/formulation/objectives/o{NN}-{slug}.md"
  - "docs/specs/srs.md"
  - "docs/specs/sds.md"
  - "docs/specs/cas.md"
  - "docs/specs/cis.md"
  - "docs/specs/css.md"
  - "docs/specs/sts.md"
  - "docs/workflow/boundaries/srs-b{NN}-{slug}.md"
  - "docs/workflow/boundaries/sds-b{NN}-{slug}.md"
  - "docs/workflow/boundaries/cas-b{NN}-{slug}.md"
  - "docs/workflow/boundaries/cis-b{NN}-{slug}.md"
  - "docs/workflow/boundaries/css-b{NN}-{slug}.md"
  - "docs/workflow/boundaries/sts-b{NN}-{slug}.md"
  - "docs/workflow/interviews/sts-i{NN}-{slug}.md"
  - "docs/workflow/evidence/sts-e{NN}-{slug}.md"
outputs:
  - path: "docs/reports/review/review-sts-o{NN}-{slug}.md"
    description: "Review report generated from .adc/templates/reports/review.md"
  - path: "docs/specs/sts.md"
    description: "Reviewed STS or proposed adjustment"
---

# Review STS

## 1. Purpose

Review one Software Test Specification (STS) against its template, Objective, the selected
requirements baseline, the four other upstream specifications, their Boundaries, and the STS
Boundary. The review must ensure that
test strategy and cases are complete, observable, traceable, and implementation-agnostic.

## 2. Inputs

```text
/adc-review sts [--file <sts-path>] [--srs <srs-path>] [--sds <sds-path>] [--cas <cas-path>] [--cis <cis-path>] [--css <css-path>] [--objective <objective-path>] [--boundary <boundary-path>] [--apply]
```

- Resolve exactly one STS, Objective, one complete requirements baseline, SDS, CAS, CIS, CSS,
  all applicable upstream Boundaries, and the STS Boundary.
- Read the STS template, test-analyst role, applicable interview, and impact evidence when
  their references exist.
- Compare changed upstream Boundary Trace IDs with related STS content and stop on ambiguity.

## 3. Review Contract

Check that:

- front matter matches `.adc/templates/specification/sts.md` and preserves Objective,
  Boundary, interview, impact-report, primary, related, selected baseline, and all upstream references;
- the STS obeys the STS Boundary's In Scope, Out of Scope, Constraints, and Expected Output;
- every test case traces to applicable baseline, SDS, CAS, CIS, or CSS IDs and Objective success
  criteria;
- all changed Trace IDs from the baseline, SDS, CAS, CIS, and CSS Boundaries have their related test
  coverage represented in the STS and STS Boundary;
- unit, integration, and end-to-end scenarios have observable preconditions, actions, and
  expected results;
- the STS is complete before implementation task splitting and contains no source code, test
  code, implementation task, or execution-boundary content;
- test strategy remains implementation-agnostic and does not invent behavior outside the
  upstream specifications;
- template-defined sections and existing test-case IDs are preserved when reviewing a
  revision.

## 4. Review Result

Return `approved`, `changes_requested`, or `stale`. Each finding must include severity
(`blocker`, `warning`, or `note`), file and section, violated contract, upstream Trace ID
impact, and corrective action. Use IDs such as `REVIEW-STS-001`.

Write the result as a Markdown report in `docs/reports/review/` using
`.adc/templates/reports/review.md`, and return the report path with the overall result.

## 5. Execution Rules

1. Review exactly one STS per invocation.
2. By default, return findings and a proposed adjustment without modifying files except
   setting the STS status to `confirmed` when the review result is `approved`.
3. With `--apply`, modify only `docs/specs/sts.md`; never modify upstream specifications,
   Objective, Boundaries, interview, impact evidence, source code, or test code.
4. When the review result is `approved`, update the STS status to `confirmed`. Do not mark a
   Boundary confirmed during artifact review.
5. Stop rather than guess when upstream Trace IDs, dependency links, or Boundary scope are
   ambiguous.

## 6. Handoff

An approved STS can proceed to implementation task splitting. A stale upstream specification
or STS requires review of affected test coverage and execution planning artifacts.
