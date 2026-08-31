---
id: "review-cas"
title: "Review CAS"
category: "review"
version: "1.0"
ai_role: "coding-architect"
est_token_cost: 7000
depends_on:
  - ".adc/templates/specification/cas.md"
  - ".adc/templates/reports/review.md"
  - ".adc/templates/workflow/boundary.md"
  - ".adc/roles/coding-architect.md"
  - "docs/formulation/objectives/o{NN}-{slug}.md"
  - "docs/specs/cas.md"
  - "docs/workflow/boundaries/cas-b{NN}-{slug}.md"
  - "docs/workflow/interviews/cas-i{NN}-{slug}.md"
  - "docs/workflow/evidence/cas-e{NN}-{slug}.md"
outputs:
  - path: "docs/reports/review/review-cas-o{NN}-{slug}.md"
    description: "Review report generated from .adc/templates/reports/review.md"
  - path: "docs/specs/cas.md"
    description: "Reviewed CAS or proposed adjustment"
---

# Review CAS

## 1. Purpose

Review one Coding Architecture Specification (CAS) against its template, Objective, CAS
Boundary, technical source references, and architecture-only scope. CAS is parallel with SRS
and must not silently inherit unrelated specification content.

## 2. Inputs

```text
/adc-review cas [--file <cas-path>] [--objective <objective-path>] [--boundary <boundary-path>] [--apply]
```

- Resolve exactly one CAS, Objective, and CAS Boundary.
- Read the CAS template, coding-architect role, applicable interview, impact evidence, and
  referenced engineering context when available.
- Stop on missing or ambiguous target, Objective, Boundary, or technical source.

## 3. Review Contract

Check that:

- front matter matches `.adc/templates/specification/cas.md` and preserves Objective,
  Boundary, interview, impact-report, primary, related, and upstream references;
- the CAS obeys the CAS Boundary's In Scope, Out of Scope, Constraints, and Expected Output;
- every `ARCH-*` or equivalent architecture item has a source and Objective Trace ID;
- architecture layers, module boundaries, technology constraints, interfaces, and assurance
  criteria are explicit and internally consistent;
- confirmed decisions are separated from options and unresolved questions;
- the CAS remains separate from abstract SDS design, conceptual CIS guidance, and file-level
  CSS structure;
- no SRS, SDS, CIS, CSS, STS, source-code, test-code, task, or execution-boundary content has
  been introduced;
- template-defined sections and existing architecture IDs are preserved when reviewing a
  revision.

## 4. Review Result

Return `approved`, `changes_requested`, or `stale`. Each finding must include severity
(`blocker`, `warning`, or `note`), file and section, violated contract, Trace ID impact, and
corrective action. Use IDs such as `REVIEW-CAS-001`.

Write the result as a Markdown report in `docs/reports/review/` using
`.adc/templates/reports/review.md`, and return the report path with the overall result.

## 5. Execution Rules

1. Review exactly one CAS per invocation.
2. By default, return findings and a proposed adjustment without modifying files except
   setting the CAS status to `confirmed` when the review result is `approved`.
3. With `--apply`, modify only `docs/specs/cas.md`; never modify the Objective, Boundary,
   interview, impact evidence, or downstream specifications.
4. When the review result is `approved`, update the CAS status to `confirmed`. Do not mark a
   Boundary confirmed during artifact review.
5. Stop rather than guess when architecture scope, Objective Trace IDs, or Boundary status is
   ambiguous.

## 6. Handoff

An approved CAS can proceed with SDS to CIS review or generation. A stale CAS requires review
of CIS, CSS, and STS artifacts.
