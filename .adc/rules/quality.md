# Quality Rules

## 1. Purpose

These rules define Objective-level delivery quality. Quality analysis verifies the
relationship between specifications, Boundaries, implementation outputs, test
reports, and evidence. It does not generate code, modify specifications, or run
tests.

The rules apply to:

```text
/adc-analysis quality --objective <objective-path>
```

## 2. Authoritative Inputs

The analysis MUST use the following sources in this order:

1. The confirmed Objective and its task plan.
2. The selected requirements baseline (`SRS` or the complete `FR`/`NFR`/`BA` set), plus
   SDS, STS, CAS, CIS, and CSS when applicable.
3. Specification and Execution Task Boundaries.
4. Task definitions and task evidence.
5. The Objective system-test report produced by `/adc-loop test`.
6. `docs/engineering/README.md`, `architecture.md`, `stack.md`, `api.md`, and
   `testing.md`.
7. Repository files and version-control output as supporting evidence of actual scope.

`.adc/config.yaml` and legacy Contract Coding configuration are not authoritative.
If an authoritative input is missing, record the missing path and mark the affected
finding `blocked`, `partial`, or `unverified`; do not infer its content.

## 3. Specification Review

### SPEC-REV-C01: Review Completeness

MUST review every required specification artifact for the Objective. For the selected
requirements baseline,
SDS, STS, CAS, CIS, and CSS, record:

- existence and document status;
- placeholder or pending content;
- Objective and upstream references;
- Trace ID presence, format, duplication, and orphan references;
- unresolved decisions, contradictions, and missing acceptance conditions.

### SPEC-REV-C02: Cross-Specification Consistency

MUST validate the traceability chain without creating new Trace IDs:

```text
Objective -> SRS or (FR + NFR + BA) / CAS
Requirements baseline / CAS -> SDS / CIS / CSS
Requirements baseline / SDS / CAS / CIS / CSS -> STS
STS -> task acceptance criteria and tests
```

Every missing, ambiguous, stale, or contradictory link MUST be listed as a gap.
Source code and test code are evidence of implementation; they do not alter the
specification dependency graph.

### SPEC-REV-C03: Specification Review Rate

Calculate:

```text
Specification Review Rate
= reviewed required specification artifacts
  / required specification artifacts * 100
```

If the denominator is zero, report `N/A`; do not report `100%`.

## 4. Boundary Scope Reconciliation

### SCOPE-BOUNDARY-C01: Expected Scope

Build Expected Scope from the applicable Boundary artifacts, including:

- In Scope;
- Expected Outputs;
- acceptance criteria;
- constraints and exclusions;
- required specification, source, test, and evidence paths.

### SCOPE-BOUNDARY-C02: Actual Scope

Build Actual Scope from verifiable repository artifacts:

- files created, modified, or deleted;
- generated source and test files;
- task evidence and test reports;
- acceptance results and referenced logs;
- version-control output when it is available.

Do not claim a file was changed solely because it exists. The analysis MUST retain
the evidence path or command supporting each actual-scope claim.

### SCOPE-BOUNDARY-C03: Difference Classification

Compare Expected Scope and Actual Scope. Every difference MUST receive one status:

| Status         | Meaning                                                                |
| -------------- | ---------------------------------------------------------------------- |
| `complete`     | Expected output exists, is within Boundary, and has required evidence. |
| `missing`      | Expected output or acceptance result is absent.                        |
| `unverified`   | Output exists but lacks required test or evidence support.             |
| `extra`        | Output exists but was not required by Expected Scope.                  |
| `out-of-scope` | Work violates the Boundary or an explicit exclusion.                   |
| `stale`        | Boundary no longer describes the confirmed work.                       |

`extra` and `out-of-scope` MUST NOT increase completion metrics.

### SCOPE-BOUNDARY-C04: Scope Completion

Calculate:

```text
Scope Completion
= complete Expected Outputs / total Expected Outputs * 100
```

Report missing, unverified, extra, and out-of-scope items separately. If a Boundary
is missing or stale, scope completion is `blocked`, not zero.

## 5. Test Report And Delivery Verification

### VERIFY-TEST-C01: Test Report Integrity

Every test report claim MUST be traceable to an actual result containing, when
applicable:

- exact command;
- test level and scope;
- start time, duration, and environment;
- exit code;
- total, passed, failed, and skipped counts;
- coverage output;
- raw log or reproducible artifact path.

A `PASS` without supporting output is `unverified`. A report whose counts or status
contradict the raw output is `failed` and MUST be reported as a quality finding.

### VERIFY-TEST-C02: Production, Verification, Acceptance

Evaluate every Expected Output through three independent states:

```text
Produced -> Verified -> Accepted
```

Calculate:

```text
Production Completion
= produced Expected Outputs / total Expected Outputs * 100

Verification Completion
= verified Expected Outputs / total Expected Outputs * 100

Acceptance Completion
= accepted Expected Outputs / total Expected Outputs * 100
```

Passing a test does not automatically make an output accepted. Acceptance requires
the applicable Boundary criteria and evidence to be satisfied.

### VERIFY-TEST-C03: Test Result Source

Quality analysis MUST consume test results from task evidence and the Objective
system-test report. It MUST NOT execute tests. Missing results are `pending` or
`unverified`, never an assumed pass or an assumed zero-percent result.

## 6. Traceability And Evidence

### TRACE-C01: Traceability

For each required Objective output, preserve links to:

```text
Objective -> Requirements baseline -> Specification -> Boundary -> Task -> Source/Test -> Evidence
```

Broken, missing, duplicate, or fabricated links are quality findings.

### TRACE-C02: Evidence Authority

Task evidence is authoritative for task-level implementation and test execution.
The Objective system-test report is authoritative for the Objective-level system
test. A quality report summarizes and evaluates these artifacts; it does not replace
them or create a second evidence record.

## 7. Quality Gates

| Gate                 | PASS condition                                                   | Blocking condition                                  |
| -------------------- | ---------------------------------------------------------------- | --------------------------------------------------- |
| Specification review | Required specs reviewed and no unresolved critical contradiction | Required spec missing or unreadable                 |
| Boundary scope       | No unresolved out-of-scope work; Expected Scope reconciled       | Boundary missing, stale, or violated                |
| Delivery             | Required outputs produced and accepted                           | Expected output missing or unverified               |
| Test report          | Claims match reproducible results                                | PASS claim lacks raw evidence or contradicts output |
| Traceability         | Required chains are intact                                       | Broken or fabricated traceability                   |
| Engineering context  | Applicable technical and test context is confirmed               | Required engineering input remains placeholder      |

Overall status MUST be the lowest applicable gate status:

```text
PASS > WARNING > PARTIAL > BLOCKED
```

Do not average metrics into a passing score when a blocking gate exists.

## 8. Report Requirements

The quality report MUST be written to:

```text
docs/reports/quality/quality-o{NN}-{slug}.md
```

It MUST contain exactly these six major sections:

1. Executive Summary
2. Specification Review Summary
3. Boundary Scope Reconciliation
4. Delivery And Test Verification
5. Traceability And Completion Metrics
6. Recommendations And Quality Gates

The report MUST include evidence paths for findings and distinguish `complete`,
`missing`, `unverified`, `extra`, `out-of-scope`, `stale`, and `blocked`.

## 9. Prohibited Behavior

- Do not read thresholds, paths, or language settings from `.adc/config.yaml`.
- Do not run or retry tests from quality analysis.
- Do not modify source code, test code, specifications, Boundaries, or evidence.
- Do not create Trace IDs, acceptance results, test results, or missing artifacts.
- Do not treat file existence alone as completion.
- Do not treat a test report's prose as proof without reproducible output.
