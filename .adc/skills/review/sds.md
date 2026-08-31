---
id: "review-sds"
title: "Review SDS"
category: "review"
version: "1.0"
ai_role: "system-designer"
est_token_cost: 7000
depends_on:
  - ".adc/templates/specification/sds.md"
  - ".adc/templates/reports/review.md"
  - ".adc/templates/workflow/boundary.md"
  - ".adc/roles/system-designer.md"
  - "docs/formulation/objectives/o{NN}-{slug}.md"
  - "docs/specs/srs.md"
  - "docs/specs/sds.md"
  - "docs/workflow/boundaries/srs-b{NN}-{slug}.md"
  - "docs/workflow/boundaries/sds-b{NN}-{slug}.md"
  - "docs/workflow/interviews/sds-i{NN}-{slug}.md"
  - "docs/workflow/evidence/sds-e{NN}-{slug}.md"
outputs:
  - path: "docs/reports/review/review-sds-o{NN}-{slug}.md"
    description: "Review report generated from .adc/templates/reports/review.md"
  - path: "docs/specs/sds.md"
    description: "Reviewed SDS or proposed adjustment"
---

# Review SDS

## 1. Purpose

Review one Software Design Specification (SDS) against its template, Objective, selected
requirements baseline, and SDS Boundary. The review must ensure that the design remains abstract,
traceable, and within the confirmed design scope.

## 2. Inputs

```text
/adc-review sds [--file <sds-path>] [--srs <srs-path>] [--objective <objective-path>] [--boundary <boundary-path>] [--apply]
```

- Resolve exactly one SDS, Objective, one complete requirements baseline, and SDS Boundary.
- Read the SDS template, system-designer role, applicable interview, and impact evidence when
  their references exist.
- Compare changed requirements-baseline Boundary Trace IDs with the related SDS content and
  stop on ambiguity.

## 3. Review Contract

Check that:

- front matter matches `.adc/templates/specification/sds.md` and preserves Objective,
  Boundary, interview, impact-report, primary, related, and selected requirements-baseline references;
- the SDS obeys the SDS Boundary's In Scope, Out of Scope, Constraints, and Expected Output;
- every design item has a valid requirements-baseline Trace ID and the source item exists;
- all selected baseline Boundary Trace IDs changed in the reviewed revision have their related design items
  represented in the SDS and SDS Boundary;
- components, responsibilities, interfaces, interactions, errors, and operations remain
  abstract and implementation-neutral;
- no CAS, CIS, CSS, STS, source-code, test-code, task, or execution-boundary content has
  been introduced;
- template-defined sections and existing design IDs are preserved when reviewing a revision.

## 4. Review Result

Return `approved`, `changes_requested`, or `stale`. Each finding must include severity
(`blocker`, `warning`, or `note`), file and section, violated contract, upstream Trace ID
impact, and corrective action. Use IDs such as `REVIEW-SDS-001`.

Write the result as a Markdown report in `docs/reports/review/` using
`.adc/templates/reports/review.md`, and return the report path with the overall result.

## 5. Execution Rules

1. Review exactly one SDS per invocation.
2. By default, return findings and a proposed adjustment without modifying files except
   setting the SDS status to `confirmed` when the review result is `approved`.
3. With `--apply`, modify only `docs/specs/sds.md`; never modify SRS, Objective, Boundaries,
   interview, impact evidence, or downstream specifications.
4. When the review result is `approved`, update the SDS status to `confirmed`. Do not mark a
   Boundary confirmed during artifact review.
5. Stop rather than guess when upstream Trace IDs or Boundary scope cannot be resolved.

## 6. Handoff

An approved SDS can proceed with CAS to CIS review or generation. A stale requirements baseline
or SDS requires
review of affected CIS, CSS, and STS artifacts.
