---
id: "review-cis"
title: "Review CIS"
category: "review"
version: "1.0"
ai_role: "implementation-analyst"
est_token_cost: 7000
depends_on:
  - ".adc/templates/specification/cis.md"
  - ".adc/templates/reports/review.md"
  - ".adc/templates/workflow/boundary.md"
  - ".adc/roles/implementation-analyst.md"
  - "docs/formulation/objectives/o{NN}-{slug}.md"
  - "docs/specs/sds.md"
  - "docs/specs/cas.md"
  - "docs/specs/cis.md"
  - "docs/workflow/boundaries/sds-b{NN}-{slug}.md"
  - "docs/workflow/boundaries/cas-b{NN}-{slug}.md"
  - "docs/workflow/boundaries/cis-b{NN}-{slug}.md"
  - "docs/workflow/interviews/cis-i{NN}-{slug}.md"
  - "docs/workflow/evidence/cis-e{NN}-{slug}.md"
outputs:
  - path: "docs/reports/review/review-cis-o{NN}-{slug}.md"
    description: "Review report generated from .adc/templates/reports/review.md"
  - path: "docs/specs/cis.md"
    description: "Reviewed CIS or proposed adjustment"
---

# Review CIS

## 1. Purpose

Review one Conceptual Implementation Specification (CIS) against its template, Objective,
SDS, CAS, their Boundaries, and the CIS Boundary. The review must ensure that implementation
guidance remains conceptual, traceable, and within architecture constraints.

## 2. Inputs

```text
/adc-review cis [--file <cis-path>] [--sds <sds-path>] [--cas <cas-path>] [--objective <objective-path>] [--boundary <boundary-path>] [--apply]
```

- Resolve exactly one CIS, Objective, SDS, CAS, SDS Boundary, CAS Boundary, and CIS Boundary.
- Read the CIS template, implementation-analyst role, applicable interview, and impact
  evidence when their references exist.
- Compare changed SDS and CAS Boundary Trace IDs with related CIS content and stop on
  ambiguity.

## 3. Review Contract

Check that:

- front matter matches `.adc/templates/specification/cis.md` and preserves Objective,
  Boundary, interview, impact-report, primary, related, and SDS/CAS upstream references;
- the CIS obeys the CIS Boundary's In Scope, Out of Scope, Constraints, and Expected Output;
- every guidance item traces to valid SDS and/or CAS IDs and the source items exist;
- all changed SDS and CAS Boundary Trace IDs have their related guidance represented in the CIS
  and CIS Boundary;
- sequencing, mapping, integration patterns, and technical considerations are consistent with
  SDS and constrained by CAS;
- unresolved decisions are recorded instead of silently choosing beyond the role boundary;
- the CIS remains conceptual and contains no executable algorithms, file-level structure,
  source code, test code, task, or execution-boundary content;
- template-defined sections and existing guidance IDs are preserved when reviewing a revision.

## 4. Review Result

Return `approved`, `changes_requested`, or `stale`. Each finding must include severity
(`blocker`, `warning`, or `note`), file and section, violated contract, upstream Trace ID
impact, and corrective action. Use IDs such as `REVIEW-CIS-001`.

Write the result as a Markdown report in `docs/reports/review/` using
`.adc/templates/reports/review.md`, and return the report path with the overall result.

## 5. Execution Rules

1. Review exactly one CIS per invocation.
2. By default, return findings and a proposed adjustment without modifying files except
   setting the CIS status to `confirmed` when the review result is `approved`.
3. With `--apply`, modify only `docs/specs/cis.md`; never modify SDS, CAS, Objective,
   Boundaries, interview, impact evidence, or downstream specifications.
4. When the review result is `approved`, update the CIS status to `confirmed`. Do not mark a
   Boundary confirmed during artifact review.
5. Stop rather than guess when upstream Trace IDs, dependency links, or Boundary scope are
   ambiguous.

## 6. Handoff

An approved CIS can proceed to CSS review or generation. A stale SDS, CAS, or CIS requires
review of affected CSS and STS artifacts.
