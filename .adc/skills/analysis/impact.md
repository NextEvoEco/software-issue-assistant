---
id: "generate-impact-report"
title: "Generate Impact Report"
category: "analysis"
version: "3.0"
ai_role: "system-analyst"
est_token_cost: 8000
depends_on:
  - ".adc/templates/reports/impact.md"
  - ".adc/templates/workflow/boundary.md"
  - "docs/formulation/objectives/o{NN}-{slug}.md"
  - "docs/specs/{target}.md"
outputs:
  - path: "docs/reports/impact/impact-o{NN}-{slug}.md"
    description: "Impact analysis report with traceability and propagation results"
  - path: "docs/workflow/boundaries/srs-b{NN}-{slug}.md"
    description: "SRS Boundary created, preserved, or marked for review"
  - path: "docs/workflow/boundaries/sfr-b{NN}-{slug}.md"
    description: "Functional Requirements Boundary created, preserved, or marked for review"
  - path: "docs/workflow/boundaries/snfr-b{NN}-{slug}.md"
    description: "Non-Functional Requirements Boundary created, preserved, or marked for review"
  - path: "docs/workflow/boundaries/sba-b{NN}-{slug}.md"
    description: "Business Analysis Boundary created, preserved, or marked for review"
  - path: "docs/workflow/boundaries/sds-b{NN}-{slug}.md"
    description: "SDS Boundary created, preserved, or marked for review"
  - path: "docs/workflow/boundaries/sts-b{NN}-{slug}.md"
    description: "STS Boundary created, preserved, or marked for review"
  - path: "docs/workflow/boundaries/cas-b{NN}-{slug}.md"
    description: "CAS Boundary created, preserved, or marked for review"
  - path: "docs/workflow/boundaries/cis-b{NN}-{slug}.md"
    description: "CIS Boundary created, preserved, or marked for review"
  - path: "docs/workflow/boundaries/css-b{NN}-{slug}.md"
    description: "CSS Boundary created, preserved, or marked for review"
---

# Impact Analysis

## 1. Purpose

Analyze a requested change against the current Objective, specifications, Boundaries,
Trace IDs, and available implementation evidence. Resolve or create the required
Boundary artifacts first, then produce one durable Impact Report based on those
Boundaries.

This skill is executed by:

```text
/adc-analysis impact
```

The report is an analysis result. It does not generate or rewrite specification content,
source code, test code, or implementation tasks.

## 2. Inputs

Read the following in order:

1. The current confirmed Objective and its referenced Goal and Intent.
2. The change request supplied by the user or the invoking task.
3. Existing specification artifacts under `docs/specs/`.
4. Existing specification Boundaries under `docs/workflow/boundaries/`, when present.
5. Related interview, review, execution, and verification evidence when referenced.
6. The previous Impact Report when the change is a revision of an earlier analysis.

The nine specification targets are:

```text
srs | sfr | snfr | sba | sds | sts | cas | cis | css
```

If an input is missing, record the missing path and its effect in the report. Do not
invent a requirement, Trace ID, dependency, or implementation result to fill the gap.

## 3. Specification Dependency Graph

Use this graph to determine direct and downstream impact:

| Target                | Direct inputs                                                                              |
| --------------------- | ------------------------------------------------------------------------------------------ |
| Requirements baseline | SRS Boundary and available clarification context, or the complete FR/NFR/BA Boundary set   |
| CAS                   | Objective, CAS Boundary, and available technical context                                   |
| SDS                   | Requirements baseline, SDS Boundary, and related clarification context                     |
| CIS                   | SDS, CAS, CIS Boundary, and related clarification context                                  |
| CSS                   | CAS, CIS, CSS Boundary, and related clarification context                                  |
| STS                   | Requirements baseline, SDS, CAS, CIS, CSS, STS Boundary, and related clarification context |

The downstream closure is route-dependent:

```text
SRS -> SDS -> CIS -> CSS -> STS
SFR + SNFR + SBA -> SDS -> CIS -> CSS -> STS
CAS -> CIS -> CSS -> STS
CAS -----------------> STS
Requirements baseline -> STS
```

`split` and `merge` are pre-downstream lineage transformations. They preserve source artifacts
and Trace IDs; impact analysis must still select exactly one complete requirements baseline for
the downstream closure.

STS is the final specification artifact. It must not be treated as depending on source
code, test code, or an implementation task.

## 4. Contract

### 4.1 Required behavior

- Interpret the requested change and state the visible and expected scope.
- Extract only Trace IDs that are present in the input artifacts.
- Resolve the directly affected target and calculate its downstream specification closure.
- Resolve or create a Boundary for the selected requirements baseline route and every
  downstream specification target before writing
  the Impact Report.
- Create a missing Boundary as a `draft` with `creation_method: impact`.
- Preserve the ID, body, and confirmed content of an existing Boundary.
- Record existing Boundary status as `needs_review` or `stale` when the impact affects it.
- Record the action taken for every target: `created`, `preserved`, `needs_review`, or
  `stale`.
- Preserve links between the Impact Report and every affected Boundary through
  `refs.impact_report` and `refs.related`.
- Generate the Impact Report from the resolved Boundary set, not from an implied or
  missing Boundary.
- Include the complete Traceability Index and the resulting gap analysis in the report.
- Use the report template in `.adc/templates/reports/impact.md` exactly.

### 4.2 Boundary resolver

Before writing the Impact Report, resolve Boundaries for the selected requirements baseline
route (`srs` OR all three role-split targets) and downstream targets `sds`, `sts`, `cas`,
`cis`, and `css`:

1. Find the Boundary at `docs/workflow/boundaries/{target}-b{NN}-{slug}.md` that is
   related to the current Objective.
2. If no Boundary exists, create one from `.adc/templates/workflow/boundary.md` with:
   `target`, `phase: specification`, `creation_method: impact`, the current Objective,
   the target artifact, applicable upstream references, and `status: draft`.
3. If a Boundary exists, preserve its content and identifier. Do not replace a confirmed
   Boundary with a newly generated version.
4. If the requested change touches its scope or Trace IDs, set its status to
   `needs_review` when review is required, or `stale` when its confirmed scope is no
   longer valid. Record the reason in the Boundary and the Impact Report.
5. Update only the minimum metadata needed to link the Boundary to the Impact Report.

Creation or status changes must be traceable; a Boundary must never be silently expanded.

### 4.3 Traceability rules

- Keep the Objective as the root requirement reference.
- Preserve the target Boundary reference in every target-specific analysis result.
- Use the actual Trace IDs from the source artifacts; never create placeholder IDs in a
  completed report.
- For each affected Trace ID, show its source artifact, target artifact, downstream
  dependants, and current status.
- A missing, ambiguous, or broken link is a gap and must be reported explicitly.
- An upstream change affects every downstream target in the dependency closure unless the
  evidence proves that a target is unaffected.
- Source and test code may be recorded as evidence, but they do not change the
  specification dependency graph.

## 5. Impact Classification

Classify each finding with one of these values:

| Classification | Meaning                                                            |
| -------------- | ------------------------------------------------------------------ |
| `direct`       | The requested change modifies the artifact or Boundary itself.     |
| `downstream`   | The artifact depends on a directly affected artifact.              |
| `indirect`     | The artifact is related through a Trace ID or supporting evidence. |
| `unaffected`   | The available evidence shows no impact.                            |
| `unknown`      | The required evidence is missing or ambiguous.                     |

Classify severity separately as `critical`, `high`, `medium`, `low`, or `none`. Explain
the evidence for every `critical` or `high` finding.

## 6. Report Requirements

Create one report at:

```text
docs/reports/impact/impact-o{NN}-{slug}.md
```

The report must contain these four major sections from the template:

1. Interpretation
2. Scope Definition, including the selected baseline and downstream Boundary actions
3. Anchor Index Chain (AIC), including specification anchors and optional code/test
   evidence
4. Complete Tracking Chain (CTC), including dependency, status, and gap analysis

The report front matter must include:

- `meta.type: impact-report`
- a stable `meta.id`
- `meta.status: draft | confirmed | superseded`
- the current Objective in `refs.objective`
- explicit Boundary references in `refs.boundaries`
- related input and output artifacts in `refs.related`
- applicable dependency references in `relations.depends_on`

## 7. Validation

Before completion, verify:

- the report path and all Boundary paths are valid;
- the selected requirements baseline route and all downstream specification targets are
  represented in the Boundary Outputs table;
- every created Boundary has `creation_method: impact` and `status: draft`;
- no confirmed Boundary was overwritten;
- every affected Boundary links back to the report;
- every reported Trace ID exists in a referenced artifact;
- downstream propagation follows the selected route graph in Section 3;
- STS has no source-code, test-code, or task dependency;
- missing evidence and unresolved gaps are explicit; and
- the output is written in English.

## 8. Completion

After writing the report and Boundary updates, summarize the affected targets, Boundary
actions, high-severity findings, unresolved gaps, and the next review or generation step.
Wait for user confirmation before treating the Impact Report or newly created Boundaries
as confirmed.
