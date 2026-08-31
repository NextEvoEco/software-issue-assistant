---
id: "review-srs"
title: "Review SRS"
category: "review"
version: "1.0"
ai_role: "system-analyst"
est_token_cost: 7000
depends_on:
  - ".adc/templates/specification/srs.md"
  - ".adc/templates/reports/review.md"
  - ".adc/templates/workflow/boundary.md"
  - ".adc/roles/system-analyst.md"
  - "docs/formulation/objectives/o{NN}-{slug}.md"
  - "docs/specs/srs.md"
  - "docs/workflow/boundaries/srs-b{NN}-{slug}.md"
  - "docs/workflow/interviews/srs-i{NN}-{slug}.md"
  - "docs/workflow/evidence/srs-e{NN}-{slug}.md"
outputs:
  - path: "docs/reports/review/review-srs-o{NN}-{slug}.md"
    description: "Review report generated from .adc/templates/reports/review.md"
  - path: "docs/specs/srs.md"
    description: "Reviewed SRS or proposed adjustment"
---

# Review SRS

## 1. Purpose

Review one Software Requirements Specification (SRS) against its template, Objective, SRS
Boundary, source references, and solution-neutral scope. SRS review applies only to the
consolidated `srs` baseline route; it must not combine or substitute for `sba`, `sfr`, or
`snfr` review. The review determines whether the SRS is approved, requires changes, or is stale.

## 2. Inputs

```text
/adc-review srs [--file <srs-path>] [--objective <objective-path>] [--boundary <boundary-path>] [--apply]
```

- Resolve exactly one SRS, Objective, and SRS Boundary from explicit paths or the active chain.
- Read the SRS template, system-analyst role, applicable interview, and impact evidence when
  their references exist.
- Stop on missing or ambiguous target, Objective, Boundary, or upstream reference.

## 3. Review Contract

Check that:

- front matter matches `.adc/templates/specification/srs.md`, including `owner_role`,
  `refs.objective`, `refs.boundary`, `refs.interview`, `refs.impact_report`, `refs.primary`,
  and `refs.related`;
- the SRS obeys the Boundary's In Scope, Out of Scope, Constraints, and Expected Output;
- every `FR-*`, `NFR-*`, and `CON-*` item has a source and Objective trace;
- requirements are solution-neutral, testable, non-duplicated, and distinguish confirmed facts
  from assumptions or open questions;
- the document preserves the Objective and Boundary identity and does not silently expand
  either one;
- no SDS, CAS, CIS, CSS, STS, source-code, test-code, task, or execution-boundary content has
  been introduced;
- template-defined sections and existing requirement IDs are preserved when reviewing a
  revision;
- changed source or Boundary Trace IDs are reflected in all affected SRS items.

## 4. Review Result

Return `approved`, `changes_requested`, or `stale`. Each finding must include severity
(`blocker`, `warning`, or `note`), file and section, violated contract, Trace ID impact, and
corrective action. Use IDs such as `REVIEW-SRS-001`.

Write the result as a Markdown report in `docs/reports/review/` using
`.adc/templates/reports/review.md`, and return the report path with the overall result.

## 5. Execution Rules

1. Review exactly one SRS per invocation.
2. By default, return findings and a proposed adjustment without modifying files except
   setting the SRS status to `confirmed` when the review result is `approved`.
3. With `--apply`, modify only `docs/specs/srs.md`; never modify the Objective, Boundary,
   interview, impact evidence, or downstream specifications.
4. When the review result is `approved`, update the SRS status to `confirmed`. Do not mark a
   Boundary confirmed during artifact review.
5. Stop rather than guess when traceability, dependency, or Boundary resolution is ambiguous.

## 6. Handoff

An approved SRS can proceed to SDS and STS review or generation. A stale or changed SRS must
trigger review of affected downstream Boundaries and specifications.
