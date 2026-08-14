---
id: "analyze-objective-quality"
title: "Analyze Objective Quality"
category: "analysis"
version: "3.0"
ai_role: "quality-engineer"
depends_on:
  - "README.md"
  - "AGENTS.md"
  - ".adc/status.md"
  - "docs/formulation/objectives/o{NN}-{slug}.md"
  - "docs/workflow/tasks/o{NN}/plan.md"
  - "docs/specs/srs.md"
  - "docs/specs/sfr.md"
  - "docs/specs/snfr.md"
  - "docs/specs/sba.md"
  - "docs/specs/sds.md"
  - "docs/specs/sts.md"
  - "docs/specs/cas.md"
  - "docs/specs/cis.md"
  - "docs/specs/css.md"
  - "docs/workflow/boundaries/"
  - "docs/workflow/evidence/"
  - "docs/reports/tests/o{NN}-system-test.md"
  - "docs/engineering/README.md"
  - "docs/engineering/architecture.md"
  - "docs/engineering/stack.md"
  - "docs/engineering/api.md"
  - "docs/engineering/testing.md"
  - ".adc/roles/quality-engineer.md"
  - ".adc/rules/quality.md"
  - ".adc/templates/reports/quality.md"
outputs:
  - path: "docs/reports/quality/quality-o{NN}-{slug}.md"
    description: "Objective quality analysis report"
---

# Analyze Objective Quality

## 1. Purpose

Analyze one Objective's delivery quality across specifications, Boundaries, actual
outputs, test results, and evidence. This stage is invoked by:

```text
/adc-analysis quality --objective <objective-path>
```

This stage reports quality findings. It does not generate code, modify artifacts, or
run tests. Test execution belongs to `/adc-execution test` and `/adc-loop test`.

## 2. Inputs And Authority

Read the repository bootstrap files first, then resolve exactly one Objective and its
task plan. Load the following artifacts when they apply:

1. Objective, Goal/Intent references, and `docs/workflow/tasks/o{NN}/plan.md`.
2. The selected requirements baseline (`SRS` or the complete `FR`/`NFR`/`BA` set), plus
   SDS, STS, CAS, CIS, and CSS.
3. All specification and Execution Task Boundaries for the Objective.
4. Every task definition and task evidence referenced by the plan.
5. `docs/reports/tests/o{NN}-system-test.md`, when `/adc-loop test` has run.
6. The five `docs/engineering/` documents listed in the dependency metadata.
7. `.adc/rules/quality.md` and `.adc/templates/reports/quality.md`.

Do not use `.adc/config.yaml`, legacy Contract Coding settings, or hardcoded project
paths as authority. If an input is absent, preserve the missing path in the report
and classify its effect rather than inventing content.

## 3. Preconditions

Before analysis, verify:

- exactly one Objective is selected;
- the Objective and task plan are readable;
- the required Boundary set can be resolved;
- the engineering context is not a placeholder for a claim being assessed;
- source, test, evidence, and report paths are resolved from repository artifacts;
- the report template contains the six required major sections.

If the Objective, plan, required Boundary, or required engineering input is missing,
generate a `blocked` or `partial` report with the exact missing artifact. Do not
continue as if the missing input were complete.

## 4. Analysis Procedure

### Step 1: Resolve Objective Scope

Read the Objective and task plan. Build the ordered task set, dependency references,
Boundary references, expected outputs, and acceptance criteria. Keep task evidence
and the Objective system-test report as separate inputs.

### Step 2: Review All Specifications

For the selected requirements baseline, SDS, STS, CAS, CIS, and CSS, record existence, status, placeholders,
upstream references, Trace IDs, unresolved gaps, and review result. Check the chain:

```text
Objective -> SRS or (FR + NFR + BA) / CAS
Requirements baseline / CAS -> SDS / CIS / CSS
Requirements baseline / SDS / CAS / CIS / CSS -> STS
STS -> task acceptance criteria and tests
```

Do not create Trace IDs or silently resolve contradictions. Report missing or broken
links explicitly.

### Step 3: Reconcile Boundary Scope

Construct Expected Scope from Boundary In Scope, Expected Outputs, acceptance
criteria, constraints, and exclusions. Construct Actual Scope only from verifiable
files, task outputs, evidence, test reports, and supporting version-control output.

Classify each difference as `complete`, `missing`, `unverified`, `extra`,
`out-of-scope`, or `stale`. File existence alone is not proof of completion.

### Step 4: Verify Test Reports And Outputs

For every task evidence and the Objective system-test report:

- compare the claimed command and result with raw output or artifact paths;
- verify exit code, counts, duration, test level, and environment when available;
- map results to task acceptance criteria and Expected Outputs;
- identify claims that are missing, contradictory, or not reproducible.

Evaluate each Expected Output as `Produced -> Verified -> Accepted`. A passing test
does not automatically establish acceptance of documentation, configuration,
evidence, or other non-runtime outputs.

### Step 5: Calculate Metrics

Calculate the metrics defined in `.adc/rules/quality.md`:

- specification review rate;
- scope completion;
- production completion;
- verification completion;
- acceptance completion;
- test-report evidence consistency;
- traceability completeness.

For a zero denominator, return `N/A`. Do not convert missing input into zero or
full completion. Keep metric results separate from gate status.

### Step 6: Determine Quality Gates

Apply the gates in `.adc/rules/quality.md`. Use the lowest applicable status. A
blocking missing artifact, Boundary violation, unsupported test pass, or broken
required traceability chain cannot be hidden by a high percentage elsewhere.

### Step 7: Generate The Report

Write exactly one report using `.adc/templates/reports/quality.md`:

```text
docs/reports/quality/quality-o{NN}-{slug}.md
```

The report must include the Objective, task plan, reviewed specifications, Boundary
comparison, actual outputs, test-report validation, evidence paths, metrics, gate
status, limitations, and next actions.

## 5. Output Contract

The report front matter MUST include:

- `meta.type: quality-report`;
- stable Objective-level report ID;
- `meta.status: completed | partial | blocked | superseded`;
- `refs.objective` and `refs.task_plan`;
- all reviewed specifications and Boundaries;
- all task evidence and the system-test report used;
- related engineering context.

The report MUST contain exactly six major sections:

1. Executive Summary
2. Specification Review Summary
3. Boundary Scope Reconciliation
4. Delivery And Test Verification
5. Traceability And Completion Metrics
6. Recommendations And Quality Gates

## 6. Validation

Before completion, verify:

- the selected baseline route and all downstream specification targets are represented or
  explicitly marked not applicable;
- every Expected Output has a classified actual-scope result;
- test claims have supporting output or are marked `unverified`;
- Produced, Verified, and Accepted states are not conflated;
- every critical finding has an evidence path;
- metric denominators and formulas are correct;
- the report path and front matter are valid;
- no source, test, specification, Boundary, or evidence file was modified.

Return `completed`, `partial`, or `blocked` with the report path and the highest
severity findings. Do not wait for confirmation after each analysis step.

## 7. Failure Handling

| Condition                          | Result                                         |
| ---------------------------------- | ---------------------------------------------- |
| Objective or plan missing          | Blocked report                                 |
| Required specification missing     | Partial or blocked, depending on scope         |
| Boundary missing or stale          | Blocked scope reconciliation                   |
| Engineering context placeholder    | Blocked for affected metric                    |
| Test report lacks raw result       | Unverified test claim                          |
| Test report contradicts raw output | Failed quality gate                            |
| Expected output missing            | Missing delivery result                        |
| Report template invalid            | Stop before writing report                     |
| Write failure                      | Return error without changing source artifacts |

Never delete an existing report as rollback. If a new report cannot be validated,
leave the previous report untouched and return the validation failure.
