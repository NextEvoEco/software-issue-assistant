---
id: "adc-plan"
name: "ADC Plan"
version: "1.0"
category: "planning"
est_execution_time: 180
---

# ADC Plan Command

## 1. DESCRIPTION

Run exactly one planning skill selected by a required positional target. Specification targets
create or revise a draft Boundary. The `task` target creates the complete implementation task
set; planning never generates specifications, source code, test code, or evidence.

## 2. SYNTAX

```text
/adc-plan <target> [options]
```

## 3. TARGET

| Target | Stage file                 | Boundary output                                                                   |
| ------ | -------------------------- | --------------------------------------------------------------------------------- |
| `srs`  | `.adc/skills/plan/srs.md`  | `docs/workflow/boundaries/srs-b{NN}-{slug}.md`                                    |
| `sfr`  | `.adc/skills/plan/sfr.md`  | `docs/workflow/boundaries/sfr-b{NN}-{slug}.md`                                    |
| `snfr` | `.adc/skills/plan/snfr.md` | `docs/workflow/boundaries/snfr-b{NN}-{slug}.md`                                   |
| `sba`  | `.adc/skills/plan/sba.md`  | `docs/workflow/boundaries/sba-b{NN}-{slug}.md`                                    |
| `sds`  | `.adc/skills/plan/sds.md`  | `docs/workflow/boundaries/sds-b{NN}-{slug}.md`                                    |
| `sts`  | `.adc/skills/plan/sts.md`  | `docs/workflow/boundaries/sts-b{NN}-{slug}.md`                                    |
| `cas`  | `.adc/skills/plan/cas.md`  | `docs/workflow/boundaries/cas-b{NN}-{slug}.md`                                    |
| `cis`  | `.adc/skills/plan/cis.md`  | `docs/workflow/boundaries/cis-b{NN}-{slug}.md`                                    |
| `css`  | `.adc/skills/plan/css.md`  | `docs/workflow/boundaries/css-b{NN}-{slug}.md`                                    |
| `task` | `.adc/skills/plan/task.md` | `docs/workflow/tasks/o{NN}/plan.md` plus task files and Execution Task Boundaries |

The following targets are valid:

```text
srs | sfr | snfr | sba | sds | sts | cas | cis | css | task
```

The target is required; do not infer a default when it is omitted.

## 4. EXECUTION RULES

1. Validate that the target is one of the allowed values.
2. Load only the stage file corresponding to the selected target.
3. Resolve the required Objective and target-specific upstream specifications before writing.
   For SDS and STS, resolve exactly one complete requirements baseline route.
4. For specification targets, create or revise only one specification Boundary using
   `.adc/templates/workflow/boundary.md`.
5. For `task`, create the Objective-level task plan, task definitions, and Execution Task
   Boundaries using `.adc/skills/plan/task.md`.
6. Stop on a missing or ambiguous Objective or upstream artifact, an ambiguous existing
   Boundary or task candidate, or an unresolved output path.
7. Never overwrite a confirmed Boundary and never generate specifications, source code, test
   code, or evidence during planning.
8. Stop and report an error for an invalid or missing target, a missing stage file, or a
   failed stage.

## 5. INVALID TARGET MESSAGE

```text
Invalid target. Allowed values: srs | sfr | snfr | sba | sds | sts | cas | cis | css | task
```
