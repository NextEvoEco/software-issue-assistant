---
id: "adc-interview"
name: "ADC Interview"
version: "1.0"
category: "interview"
est_execution_time: 180
---

# ADC Interview Command

## 1. DESCRIPTION

Run exactly one structured interview mode selected by a required positional target.

## 2. SYNTAX

```text
/adc-interview <target> [options]
```

## 3. TARGET

| Target        | Stage file                             | Purpose                                     |
| ------------- | -------------------------------------- | ------------------------------------------- |
| `goal`        | `.adc/skills/interview/goal.md`        | Clarify a recordable goal                   |
| `intent`      | `.adc/skills/interview/intent.md`      | Clarify the single intent for one ADC chain |
| `objective`   | `.adc/skills/interview/objective.md`   | Clarify a concrete objective                |
| `boundary`    | `.adc/skills/interview/boundary.md`    | Clarify one specification Boundary          |
| `srs`         | `.adc/skills/interview/srs.md`         | Clarify an SRS Boundary                     |
| `sds`         | `.adc/skills/interview/sds.md`         | Clarify an SDS Boundary                     |
| `sts`         | `.adc/skills/interview/sts.md`         | Clarify an STS Boundary                     |
| `cas`         | `.adc/skills/interview/cas.md`         | Clarify a CAS Boundary                      |
| `cis`         | `.adc/skills/interview/cis.md`         | Clarify a CIS Boundary                      |
| `css`         | `.adc/skills/interview/css.md`         | Clarify a CSS Boundary                      |
| `snfr`        | `.adc/skills/interview/snfr.md`        | Clarify non-functional requirements         |
| `sba`         | `.adc/skills/interview/sba.md`         | Clarify business analysis and rules         |
| `sfr`         | `.adc/skills/interview/sfr.md`         | Clarify functional requirements and scope   |
| `engineering` | `.adc/skills/interview/engineering.md` | Establish the initial engineering baseline  |

Only `goal`, `intent`, `objective`, `boundary`, `srs`, `sds`, `sts`, `cas`, `cis`, `css`,
`snfr`, `sba`, `sfr`, and `engineering` are valid targets. The target is
required; do not infer a default when it is omitted.

## 4. EXECUTION RULES

1. Validate that the target is exactly `goal`, `intent`, `objective`, `boundary`, `srs`,
   `sds`, `sts`, `cas`, `cis`, `css`, `snfr`, `sba`, `sfr`, or `engineering`.
2. Load the corresponding stage file listed above.
3. Apply the selected stage's documented options and workflow.
4. Execute only the selected interview stage.
5. Stop and report an error for an invalid or missing target, a missing stage file, or a
   failed stage.

## 5. INVALID TARGET MESSAGE

```text
Invalid target. Allowed values: goal | intent | objective | boundary | srs | sds | sts | cas | cis | css | snfr | sba | sfr | engineering
```
