---
id: "adc-review"
name: "ADC Review"
version: "1.0"
category: "review"
est_execution_time: 180
---

# ADC Review Command

## 1. DESCRIPTION

Review exactly one formulation or specification artifact selected by a required positional
target. Reviews write a review report, report whether the artifact is approved, requires
changes, or is stale, and mark an approved target artifact `confirmed`.

## 2. SYNTAX

```text
/adc-review <target> [options]
```

## 3. TARGET

| Target      | Stage file                        | Purpose                               |
| ----------- | --------------------------------- | ------------------------------------- |
| `goal`      | `.adc/skills/review/goal.md`      | Review a goal artifact                |
| `intent`    | `.adc/skills/review/intent.md`    | Review an intent artifact             |
| `objective` | `.adc/skills/review/objective.md` | Review an objective artifact          |
| `sfr`       | `.adc/skills/review/sfr.md`       | Review functional requirements        |
| `snfr`      | `.adc/skills/review/snfr.md`      | Review non-functional requirements    |
| `sba`       | `.adc/skills/review/sba.md`       | Review business analysis              |
| `srs`       | `.adc/skills/review/srs.md`       | Review software requirements          |
| `sds`       | `.adc/skills/review/sds.md`       | Review system design                  |
| `cas`       | `.adc/skills/review/cas.md`       | Review architectural constraints      |
| `cis`       | `.adc/skills/review/cis.md`       | Review implementation strategy        |
| `css`       | `.adc/skills/review/css.md`       | Review code structure and conventions |
| `sts`       | `.adc/skills/review/sts.md`       | Review test strategy and test cases   |

Only the following targets are valid:

```text
goal | intent | objective | sfr | snfr | sba | srs | sds | cas | cis | css | sts
```

The target is required; do not infer a default when it is omitted.

## 4. EXECUTION RULES

1. Validate that the target is one of the allowed values.
2. Load only the stage file corresponding to the selected target.
3. Resolve exactly one target artifact from explicit options or the active artifact chain.
4. Resolve the target's required Objective, Boundary, template, role, interview,
   impact-report, upstream references, and `.adc/templates/reports/review.md` before
   reporting findings.
5. Preserve artifact identity, Trace IDs, Objective links, Boundary links, and upstream
   references when proposing or applying changes.
6. By default, write a review report and return its path, findings, and proposed adjustments.
7. When the overall result is `approved`, update the reviewed target artifact status to
   `confirmed` and record that status change in the review report. This confirmation update is
   part of completing an approved review and does not require `--apply`.
8. Apply content changes beyond the `confirmed` status update only when `--apply` is
   explicitly provided and only to files permitted by the selected review stage.
9. Execute exactly one review target per invocation.
10. Stop and report an error for an invalid or missing target, a missing stage file, a failed
   stage, or ambiguous artifact resolution.

## 5. REVIEW RESULT

Return one overall result:

- `approved`: no blocking findings; the target artifact status is updated to `confirmed`, and
  the artifact can proceed to its next workflow stage.
- `changes_requested`: one or more findings must be corrected before the next stage.
- `stale`: upstream changes require review or regeneration of this artifact or downstream
  artifacts.

Each finding must include severity, file and section, violated contract, traceability impact,
and corrective action using the finding ID format defined by the selected review stage.

## 6. REPORT OUTPUT

Use `.adc/templates/reports/review.md` for every review result. Write the report to:

```text
docs/reports/review/review-{target}-{artifact-id}.md
```

Use the target artifact ID as `{artifact-id}` for Goal, Intent, and Objective reviews. For
Objective-scoped specification reviews, use the Objective ID. Preserve stable IDs when
superseding an existing review report and record the relationship in front matter.

## 7. INVALID TARGET MESSAGE

```text
Invalid target. Allowed values: goal | intent | objective | sfr | snfr | sba | srs | sds | cas | cis | css | sts
```

## 8. EXAMPLES

```text
/adc-review objective --file docs/formulation/objectives/o01-example.md
/adc-review srs --file docs/specs/srs.md --boundary docs/workflow/boundaries/srs-b01-example.md
/adc-review sds --apply
```
