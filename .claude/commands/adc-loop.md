---
id: adc-loop
name: adc-loop
category: workflow
version: 1
---

# ADC Loop Command

## Syntax

```text
/adc-loop <target> --objective <objective-path>
```

## Targets

| Target | Skill                      | Responsibility                                                        |
| ------ | -------------------------- | --------------------------------------------------------------------- |
| `task` | `.adc/skills/loop/task.md` | Execute every task belonging to one Objective in dependency order.    |
| `test` | `.adc/skills/loop/test.md` | Run the Objective-level system test and produce a system test report. |

Allowed targets are `task` and `test` only.

## Examples

```text
/adc-loop task --objective docs/formulation/objectives/o01-example.md
/adc-loop test --objective docs/formulation/objectives/o01-example.md
```

## Rules

1. Resolve exactly one Objective and its task plan.
2. Resolve exactly one complete requirements baseline route before resolving task order:
   `srs`, or `sfr + snfr + sba`.
3. Read the selected baseline review results, Boundary set, plan, and engineering context before
   resolving task order or dependencies.
4. Stop when a required task, execution boundary, baseline artifact, review result, engineering
   document, or test command is missing or ambiguous.
4. `task` runs sequentially and does not skip an unfinished dependency.
5. `task` and `test` must preserve the selected baseline route and must not mix SRS with SFR,
   SNFR, or SBA artifacts.
6. `test` requires the Objective task set to have task-level evidence, unless the test skill
   explicitly records a blocked or partial report.
7. Keep `/adc-execution task` and `/adc-execution test` as the single-task execution interface.
8. Write the Objective system report to `docs/reports/tests/o{NN}-system-test.md`.
