---
id: "adc-analysis"
name: "AI Development Analysis"
version: "1.0"
category: "analysis"
est_execution_time: 180
---

# AI Development Analysis Command

## 1. DESCRIPTION

Run exactly one analysis mode selected by a required positional target. The command
supports impact analysis and Objective-level quality analysis.

## 2. SYNTAX

```text
/adc-analysis <target> [--objective <objective-path>]
```

## 3. TARGET

| Target    | Stage file                        | Purpose                                                                            |
| --------- | --------------------------------- | ---------------------------------------------------------------------------------- |
| `impact`  | `.adc/skills/analysis/impact.md`  | Build traceability chains and identify impact scope and gaps                       |
| `quality` | `.adc/skills/analysis/quality.md` | Review specifications, reconcile Boundary scope, and verify delivery/test evidence |

Only `impact` and `quality` are valid targets. The target is required. Quality analysis
also requires exactly one `--objective <objective-path>` argument; do not infer an
Objective from an ambiguous runtime state.

## 4. EXECUTION RULES

1. Validate that the target is exactly `impact` or `quality`.
2. Load the corresponding stage file listed above.
3. For `quality`, validate that exactly one Objective path is supplied and readable.
4. Execute only the selected analysis stage.
5. Stop and report an error for an invalid or missing target, a missing stage file, or
   a failed stage.

## 5. INVALID TARGET MESSAGE

```text
Invalid target. Allowed values: impact | quality
```

## QUALITY EXAMPLE

```text
/adc-analysis quality --objective docs/formulation/objectives/o01-example.md
```
