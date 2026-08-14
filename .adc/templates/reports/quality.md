---
meta:
  type: quality-report
  id: "quality-o{NN}-{slug}"
  status: "draft | completed | partial | blocked | superseded"
  author: human user
  generate: AI Model
  owner_role: "quality-engineer"
  objective: "o{NN}"
  requirements_baseline: "srs | role-split"
  created: "YYYY-MM-DD"
  updated: "YYYY-MM-DD"
refs:
  objective: "docs/formulation/objectives/o{NN}-{slug}.md"
  task_plan: "docs/workflow/tasks/o{NN}/plan.md"
  specifications: []
  boundaries: []
  tasks: []
  evidences: []
  system_test_report: "docs/reports/tests/o{NN}-system-test.md"
  engineering: []
  related: []
relations:
  supersedes: []
  superseded_by: null
---

# Objective Quality Report

## 1. Executive Summary

**Objective:** {{objective_id}}
**Analysis Date:** {{analysis_date}}
**Requirements baseline route:** `srs | role-split`
**Analyzer:** {{analyzer}}
**Overall Status:** {{overall_status}}
**Highest Severity:** {{highest_severity}}

### Quality Gate Summary

| Gate                  | Status                      | Evidence / Finding           |
| --------------------- | --------------------------- | ---------------------------- |
| Specification review  | {{spec_gate_status}}        | {{spec_gate_finding}}        |
| Boundary scope        | {{scope_gate_status}}       | {{scope_gate_finding}}       |
| Delivery completion   | {{delivery_gate_status}}    | {{delivery_gate_finding}}    |
| Test report integrity | {{test_gate_status}}        | {{test_gate_finding}}        |
| Traceability          | {{trace_gate_status}}       | {{trace_gate_finding}}       |
| Engineering context   | {{engineering_gate_status}} | {{engineering_gate_finding}} |

### Key Findings

{{key_findings}}

## 2. Specification Review Summary

### 2.1 Review Coverage

| Specification               | Path          | Status          | Reviewed          | Traceability          | Gaps          |
| --------------------------- | ------------- | --------------- | ----------------- | --------------------- | ------------- |
| SRS                         | {{srs_path}}  | {{srs_status}}  | {{srs_reviewed}}  | {{srs_traceability}}  | {{srs_gaps}}  |
| Functional Requirements     | {{sfr_path}}  | {{sfr_status}}  | {{sfr_reviewed}}  | {{sfr_traceability}}  | {{sfr_gaps}}  |
| Non-Functional Requirements | {{snfr_path}} | {{snfr_status}} | {{snfr_reviewed}} | {{snfr_traceability}} | {{snfr_gaps}} |
| Business Analysis           | {{sba_path}}  | {{sba_status}}  | {{sba_reviewed}}  | {{sba_traceability}}  | {{sba_gaps}}  |
| SDS                         | {{sds_path}}  | {{sds_status}}  | {{sds_reviewed}}  | {{sds_traceability}}  | {{sds_gaps}}  |
| STS                         | {{sts_path}}  | {{sts_status}}  | {{sts_reviewed}}  | {{sts_traceability}}  | {{sts_gaps}}  |
| CAS                         | {{cas_path}}  | {{cas_status}}  | {{cas_reviewed}}  | {{cas_traceability}}  | {{cas_gaps}}  |
| CIS                         | {{cis_path}}  | {{cis_status}}  | {{cis_reviewed}}  | {{cis_traceability}}  | {{cis_gaps}}  |
| CSS                         | {{css_path}}  | {{css_status}}  | {{css_reviewed}}  | {{css_traceability}}  | {{css_gaps}}  |

**Specification Review Rate:** {{specification_review_rate}}%
**Trace IDs Reviewed:** {{trace_ids_reviewed}}
**Baseline Route Gaps:** {{baseline_route_gaps}}
**Broken or Missing Links:** {{broken_spec_links}}

### 2.2 Cross-Specification Findings

| Finding          | Related Artifacts  | Severity          | Evidence          |
| ---------------- | ------------------ | ----------------- | ----------------- |
| {{spec_finding}} | {{spec_artifacts}} | {{spec_severity}} | {{spec_evidence}} |

## 3. Boundary Scope Reconciliation

### 3.1 Expected Scope

**Boundary References:** {{boundary_references}}
**In Scope:** {{expected_in_scope}}
**Expected Outputs:** {{expected_outputs}}
**Acceptance Criteria:** {{expected_acceptance}}
**Constraints / Exclusions:** {{expected_constraints}}

### 3.2 Expected-vs-Actual Matrix

| Expected Output / Criterion | Actual Output   | Status                                                         | Evidence           | Notes           |
| --------------------------- | --------------- | -------------------------------------------------------------- | ------------------ | --------------- |
| {{expected_item}}           | {{actual_item}} | complete / missing / unverified / extra / out-of-scope / stale | {{scope_evidence}} | {{scope_notes}} |

### 3.3 Scope Metrics

| Metric               |                                    Formula Result |
| -------------------- | ------------------------------------------------: |
| Scope completion     |                             {{scope_completion}}% |
| Complete outputs     | {{complete_outputs}} / {{total_expected_outputs}} |
| Missing outputs      |                               {{missing_outputs}} |
| Unverified outputs   |                            {{unverified_outputs}} |
| Extra outputs        |                                 {{extra_outputs}} |
| Out-of-scope outputs |                          {{out_of_scope_outputs}} |

## 4. Delivery And Test Verification

### 4.1 Output Lifecycle

| Output          | Produced    | Verified              | Accepted              | Related Task / Evidence | Notes            |
| --------------- | ----------- | --------------------- | --------------------- | ----------------------- | ---------------- |
| {{output_path}} | PASS / FAIL | PASS / FAIL / PENDING | PASS / FAIL / PENDING | {{output_evidence}}     | {{output_notes}} |

### 4.2 Test Report Integrity

| Report               | Command          |     Exit Code | Counts / Coverage | Raw Output          | Consistency          |
| -------------------- | ---------------- | ------------: | ----------------- | ------------------- | -------------------- |
| {{test_report_path}} | {{test_command}} | {{exit_code}} | {{test_counts}}   | {{raw_output_path}} | {{test_consistency}} |

`PASS` claims without reproducible output are `unverified`. Contradictions between
reported values and raw output are failed findings.

### 4.3 Completion Metrics

| Metric                           |                         Result |
| -------------------------------- | -----------------------------: |
| Production completion            |     {{production_completion}}% |
| Verification completion          |   {{verification_completion}}% |
| Acceptance completion            |     {{acceptance_completion}}% |
| Test-report evidence consistency | {{test_evidence_consistency}}% |
| Test result status               |         {{test_result_status}} |

## 5. Traceability And Completion Metrics

### 5.1 Traceability Chain

```text
Objective -> Specification -> Boundary -> Task -> Source/Test -> Evidence
```

| Objective / Requirement | Specification      | Boundary               | Task               | Source / Test                | Evidence               | Status                                |
| ----------------------- | ------------------ | ---------------------- | ------------------ | ---------------------------- | ---------------------- | ------------------------------------- |
| {{requirement_id}}      | {{spec_reference}} | {{boundary_reference}} | {{task_reference}} | {{implementation_reference}} | {{evidence_reference}} | complete / partial / broken / pending |

### 5.2 Traceability Findings

| Finding           | Related Trace ID | Severity           | Evidence           |
| ----------------- | ---------------- | ------------------ | ------------------ |
| {{trace_finding}} | {{trace_id}}     | {{trace_severity}} | {{trace_evidence}} |

**Traceability Completeness:** {{traceability_completeness}}%
**Total Required Chains:** {{total_chains}}
**Complete Chains:** {{complete_chains}}
**Broken Chains:** {{broken_chains}}

## 6. Recommendations And Quality Gates

### 6.1 Recommendations

| Priority                       | Recommendation     | Owner / Next Task        | Related Finding            |
| ------------------------------ | ------------------ | ------------------------ | -------------------------- |
| critical / high / medium / low | {{recommendation}} | {{recommendation_owner}} | {{recommendation_finding}} |

### 6.2 Limitations

{{limitations}}

### 6.3 Next Action

{{next_action}}

### 6.4 Evidence Index

| Artifact Type       | Path                            | Purpose                            |
| ------------------- | ------------------------------- | ---------------------------------- |
| Specification       | {{specification_evidence_path}} | {{specification_evidence_purpose}} |
| Boundary            | {{boundary_evidence_path}}      | {{boundary_evidence_purpose}}      |
| Task evidence       | {{task_evidence_path}}          | {{task_evidence_purpose}}          |
| System test report  | {{system_test_evidence_path}}   | {{system_test_evidence_purpose}}   |
| Engineering context | {{engineering_evidence_path}}   | {{engineering_evidence_purpose}}   |
