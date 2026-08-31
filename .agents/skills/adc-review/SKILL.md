---
name: adc-review
description: Review formulation or specification artifacts with the `/adc-review <target>` command.
---

# ADC Review Action

Use this skill when the user invokes `/adc-review <target>` or requests a structured
review of an existing formulation or specification artifact.

## Syntax

```text
/adc-review <target> [options]
```

## Targets

`<target>` is required. Valid targets are:

- `goal`: use `.adc/skills/review/goal.md`
- `intent`: use `.adc/skills/review/intent.md`
- `objective`: use `.adc/skills/review/objective.md`
- `sfr`: use `.adc/skills/review/sfr.md`
- `snfr`: use `.adc/skills/review/snfr.md`
- `sba`: use `.adc/skills/review/sba.md`
- `srs`: use `.adc/skills/review/srs.md`
- `sds`: use `.adc/skills/review/sds.md`
- `cas`: use `.adc/skills/review/cas.md`
- `cis`: use `.adc/skills/review/cis.md`
- `css`: use `.adc/skills/review/css.md`
- `sts`: use `.adc/skills/review/sts.md`

Reject any other value and report the allowed values:
`goal | intent | objective | sfr | snfr | sba | srs | sds | cas | cis | css | sts`.

Load and execute only the selected target skill. Resolve the artifact, Objective, Boundary,
template, role, interview, impact-report, and upstream references required by the selected
review skill before reporting findings. Do not run multiple review targets in one invocation.
Every review target must also load `.adc/templates/reports/review.md` and use it to create a
review report under `docs/reports/review/`.

## Review Rules

1. Validate that the target is exactly one of the allowed values.
2. Load only the corresponding `.adc/skills/review/{target}.md` file.
3. Resolve exactly one target artifact from explicit options or the active artifact chain.
4. Preserve artifact identity, Trace IDs, Objective links, Boundary links, and upstream
   references when proposing or applying changes.
5. By default, write a review report and return its path, findings, and proposed adjustments.
6. When the overall result is `approved`, update the reviewed target artifact status to
   `confirmed` and record that status change in the review report. This confirmation update is
   part of completing an approved review and does not require `--apply`.
7. Modify reviewed artifact content beyond the `confirmed` status update only when the selected
   review skill permits it and `--apply` is explicitly provided.
8. Stop on missing, stale, conflicting, or ambiguous artifact, Objective, Boundary, upstream,
   template, role, report-template, or evidence references.

## Review Result

Return one overall result from the selected review skill:

- `approved`: no blocking findings; the target artifact status is updated to `confirmed`, and
  the artifact can proceed to its next workflow stage.
- `changes_requested`: one or more findings must be corrected before the next stage.
- `stale`: upstream changes require review or regeneration of this artifact or downstream
  artifacts.

Each finding must include severity, file and section, violated contract, traceability impact,
and corrective action using the finding ID format defined by the selected review skill.

## Report Output

Use `.adc/templates/reports/review.md` for every review result. Write the report to:

```text
docs/reports/review/review-{target}-{artifact-id}.md
```

Use the target artifact ID as `{artifact-id}` for Goal, Intent, and Objective reviews. For
Objective-scoped specification reviews, use the Objective ID. Preserve stable IDs when
superseding an existing review report and record the relationship in front matter.
