---
id: "adc-generate"
name: "ADC Generate"
version: "1.0"
category: "generation"
est_execution_time: 180
---

# ADC Generate Command

## 1. DESCRIPTION

Generate or revise exactly one formulation, specification, or implementation artifact
from a required positional target.

## 2. SYNTAX

```text
/adc-generate <target> [options]
```

## 3. TARGET

| Target      | Stage file                          | Purpose                                                                     |
| ----------- | ----------------------------------- | --------------------------------------------------------------------------- |
| `goal`      | `.adc/skills/generate/goal.md`      | Generate a goal artifact                                                    |
| `intent`    | `.adc/skills/generate/intent.md`    | Generate an intent artifact                                                 |
| `objective` | `.adc/skills/generate/objective.md` | Generate an objective artifact                                              |
| `sfr`       | `.adc/skills/generate/sfr.md`       | Generate functional requirements                                            |
| `snfr`      | `.adc/skills/generate/snfr.md`      | Generate non-functional requirements                                        |
| `sba`       | `.adc/skills/generate/sba.md`       | Generate business analysis                                                  |
| `srs`       | `.adc/skills/generate/srs.md`       | Generate software requirements                                              |
| `split`     | `.adc/skills/generate/split.md`     | Split SRS into SFR, SNFR, and SBA while preserving SRS                      |
| `merge`     | `.adc/skills/generate/merge.md`     | Merge SFR, SNFR, and SBA into SRS while preserving the role-split artifacts |
| `sds`       | `.adc/skills/generate/sds.md`       | Generate system design                                                      |
| `cas`       | `.adc/skills/generate/cas.md`       | Generate architectural constraints                                          |
| `cis`       | `.adc/skills/generate/cis.md`       | Generate implementation strategy                                            |
| `css`       | `.adc/skills/generate/css.md`       | Generate code structure and conventions                                     |
| `sts`       | `.adc/skills/generate/sts.md`       | Generate test strategy and test cases                                       |
| `source`    | `.adc/skills/generate/source.md`    | Generate source-code structure or code                                      |
| `test`      | `.adc/skills/generate/test.md`      | Generate test code                                                          |

Only the following targets are valid:

```text
goal | intent | objective | sfr | snfr | sba | srs | split | merge | sds | cas | cis | css | sts | source | test
```

The target is required; do not infer a default when it is omitted.

## 4. EXECUTION RULES

1. Validate that the target is one of the allowed values.
2. Load only the stage file corresponding to the selected target.
3. Resolve the selected stage's upstream artifacts before writing.
4. Preserve Objective, Boundary, interview, impact-report, role, and upstream references
   defined by the selected stage.
5. Execute exactly one generation target per invocation.
6. Reject ambiguous Objective, Boundary, or upstream candidates.
7. Stop and report an error for an invalid or missing target, a missing stage file, or a
   failed stage.

For specification targets (`sfr`, `snfr`,
`sba`, `srs`, `sds`, `sts`, `cas`, `cis`, and `css`), resolve the
target Boundary before reading generation inputs. For transformation targets (`split` and
`merge`), resolve an action Boundary before reading the source baseline:

1. Resolve the current Objective, target, and upstream artifact candidates.
2. Locate the unique Boundary at
   `docs/workflow/boundaries/{target}-b{NN}-{slug}.md`.
3. If it does not exist, create a draft Boundary from
   `.adc/templates/workflow/boundary.md` with `creation_method: generate`.
4. Populate `refs.objective`, `refs.upstream`, `relations.depends_on`, `owner_role`, and
   the target artifact reference from the resolved context.
5. Preserve existing Boundary metadata and content when the Boundary already exists.
6. Return the resolved Boundary path to the selected generation stage.

Transformation Boundary rules:

1. Use `docs/workflow/boundaries/{target}-b{NN}-{slug}.md`.
2. Set `meta.operation` to `split` or `merge`, and declare the input and output requirements
   baselines.
3. List every source artifact in `refs.source_artifacts` and record `derived_from` for split or
   `merged_from` for merge.
4. Preserve all source artifacts and their Trace IDs. Do not silently overwrite a conflicting
   confirmed output.
5. Execute exactly one transformation per invocation.

The resolver must not create an implementation Task Boundary or silently expand the
Objective.

## 5. INVALID TARGET MESSAGE

```text
Invalid target. Allowed values: goal | intent | objective | sfr | snfr | sba | srs | split | merge | sds | cas | cis | css | sts | source | test
```
