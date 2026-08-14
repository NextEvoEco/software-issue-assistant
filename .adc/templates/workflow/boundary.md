---
meta:
  type: boundary
  id: "{target}-b{NN}-{slug}"
  target: "srs | sds | sts | cas | cis | css | sfr | snfr | sba | split | merge | task"
  operation: "specification | split | merge | execution"
  requirements_baseline: "srs | role-split | not_applicable"
  input_requirements_baseline: "srs | role-split | not_applicable"
  output_requirements_baseline: "srs | role-split | not_applicable"
  phase: "specification | implementation"
  status: "draft | confirmed | needs_review | stale | superseded"
  creation_method: "plan | impact | generate"
  author: human user
  generate: AI Model
  owner_role: "{role-name}"
  created: "YYYY-MM-DD"
  updated: "YYYY-MM-DD"
refs:
  objective: "docs/formulation/objectives/{objective-id}.md"
  artifact: "docs/specs/{target}.md or transform output set"
  interview: "docs/workflow/interviews/{interview-id}.md"
  impact_report: "docs/reports/impact/{impact-report-id}.md"
  upstream: []
  source_artifacts: []
  primary: "{primary source path or text summary}"
  related: []
relations:
  depends_on: []
  supersedes: []
  superseded_by: null
  derived_from: []
  merged_from: []
trace_ids:
  expected: []
---

# Boundary: {target}

> File name: `docs/workflow/boundaries/{target}-b{NN}-{slug}.md`

## 1. Purpose

> What artifact or execution unit does this boundary control?

{Describe the target and why this boundary is needed.}

## 2. Scope

### In Scope

* {Content or change that is allowed}
* {Content or change that is allowed}

### Out of Scope

* {Content or change that is explicitly excluded}
* {Downstream artifact or phase that is not controlled here}

## 3. Constraints

| Type   | Constraint             |
| ------ | ---------------------- |
| {Type} | {Confirmed constraint} |

## 4. Inputs

| Artifact          | Required use                                 |
| ----------------- | -------------------------------------------- |
| Objective         | {Outcome and success boundary}               |
| Upstream artifact | {Information inherited by this target}       |
| Interview record  | {Clarification applied, or "not available"}  |
| Impact report     | {Impact finding applied, or "not available"} |

## 5. Expected Output

| Output            | Path   | Trace IDs    | Acceptance condition |
| ----------------- | ------ | ------------ | -------------------- |
| {Target artifact} | {path} | `{trace-id}` | {Condition}          |

## 6. Traceability Rules

* Preserve `refs.objective`.
* Preserve the target artifact reference in `refs.artifact`.
* Preserve `refs.interview` and `refs.impact_report` when they exist.
* Record all upstream dependencies in `refs.upstream` and `relations.depends_on`.
* For `split` and `merge`, preserve every source artifact and record source-to-output lineage
  in `refs.source_artifacts` and `relations.derived_from` or `relations.merged_from`.
* Every expected output item MUST have a stable Trace ID embedded in the target artifact.
* Trace IDs MUST remain within the target prefix and Expected Output declared by this Boundary.
* Do not introduce requirements, decisions, or scope that are not supported by the inputs.

### 6.1 Expected Trace IDs

List the Trace IDs that this Boundary permits the target artifact to produce.

* `{PREFIX}-{COMPONENT}-{SEQUENCE}`

## 7. Open Questions

| #   | Question   | Owner          | Status          |
| --- | ---------- | -------------- | --------------- |
| 1   | {Question} | {Role or user} | open / resolved |

## 8. Confirmation

**Confirmed by:** {Human name or "user"}
**Confirmed at:** YYYY-MM-DD HH:MM

> Signature: {Confirmation note, or "draft - not confirmed"}

## 9. Change Control

This boundary may be created by planning, impact analysis, or the target generation skill's
internal boundary resolver. An interview may clarify and revise it. Review may approve it,
request changes, or mark it stale. A confirmed boundary must not be silently expanded.

When a confirmed boundary changes, mark the affected target artifact and downstream artifacts
for review or regeneration.
