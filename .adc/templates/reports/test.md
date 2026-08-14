---
meta:
  type: system-test-report
  id: "o{NN}-system-test"
  status: "draft | completed | partial | blocked | superseded"
  author: human user
  generate: AI Model
  owner_role: "quality-engineer"
  created: "YYYY-MM-DD"
  updated: "YYYY-MM-DD"
refs:
  objective: "docs/formulation/objectives/o{NN}-{slug}.md"
  task_plan: "docs/workflow/tasks/o{NN}/plan.md"
  tasks: []
  evidences: []
  sts: "docs/specs/sts.md"
  related: []
relations:
  supersedes: []
  superseded_by: null
---

# Objective System Test Report

> This report records the system-test result for one Objective. It aggregates
> task evidence without replacing the evidence owned by individual tasks.

---

## 1. Executive Summary

**Objective:** {{objective_id}}
**Test Execution Date:** {{test_date}}
**Test Runner:** {{test_runner}}
**Execution Mode:** {{execution_mode}}
**Overall Status:** {{overall_status}}

### 1.1 Task Set Summary

| Task        | Evidence          | Result          | Notes          |
| ----------- | ----------------- | --------------- | -------------- |
| {{task_id}} | {{evidence_path}} | {{task_result}} | {{task_notes}} |

### 1.2 Result Summary

| Test Layer   |                 Total |                 Passed |                 Failed |                 Skipped |                  Pass Rate |
| ------------ | --------------------: | ---------------------: | ---------------------: | ----------------------: | -------------------------: |
| Unit         |        {{unit_total}} |        {{unit_passed}} |        {{unit_failed}} |        {{unit_skipped}} |        {{unit_pass_rate}}% |
| Integration  | {{integration_total}} | {{integration_passed}} | {{integration_failed}} | {{integration_skipped}} | {{integration_pass_rate}}% |
| E2E / System |         {{e2e_total}} |         {{e2e_passed}} |         {{e2e_failed}} |         {{e2e_skipped}} |         {{e2e_pass_rate}}% |
| **Total**    |   **{{total_count}}** |   **{{total_passed}}** |   **{{total_failed}}** |   **{{total_skipped}}** | **{{overall_pass_rate}}%** |

### 1.3 Coverage

| Metric            |               Coverage |               Threshold | Status              |
| ----------------- | ---------------------: | ----------------------: | ------------------- |
| Line coverage     |     {{line_coverage}}% |     {{line_threshold}}% | {{line_status}}     |
| Branch coverage   |   {{branch_coverage}}% |   {{branch_threshold}}% | {{branch_status}}   |
| Function coverage | {{function_coverage}}% | {{function_threshold}}% | {{function_status}} |

---

## 2. System-Test Scope

**Scope:** {{system_test_scope}}
**Test Specification:** {{sts_reference}}
**Test Levels:** {{test_levels}}
**Command:**

```text
{{system_test_command}}
```

**Start:** {{start_time}}
**End:** {{end_time}}
**Duration:** {{duration}}

### 2.1 Acceptance and Test Cases

| Test Case / Acceptance ID | Description               | Result     | Evidence / Log    |
| ------------------------- | ------------------------- | ---------- | ----------------- |
| {{test_case_id}}          | {{test_case_description}} | {{result}} | {{test_evidence}} |

---

## 3. Task-Evidence Aggregation

For each task in the Objective plan, summarize the linked evidence, test result,
limitations, and traceability. The linked evidence files remain authoritative for
task-level implementation details.

{{task_evidence_summary}}

---

## 4. Failure Analysis

### 4.1 Failed Tests

| Test Case / Reference     | Failure Reason     | Related Task     |     Retry Count |
| ------------------------- | ------------------ | ---------------- | --------------: |
| {{failed_test_reference}} | {{failure_reason}} | {{related_task}} | {{retry_count}} |

### 4.2 Failure Patterns

{{failure_patterns}}

### 4.3 Recommendations

{{recommendations}}

---

## 5. Traceability

**Objective:** {{objective_reference}}
**Task Plan:** {{task_plan_reference}}
**STS:** {{sts_reference}}
**Total Required Test Cases:** {{sts_total}}
**Traced Test Cases:** {{traced_count}}
**Traceability Rate:** {{traceability_rate}}%

| Requirement / STS Reference | Objective / Task | Test Case           | Result           |
| --------------------------- | ---------------- | ------------------- | ---------------- |
| {{trace_reference}}         | {{trace_task}}   | {{trace_test_case}} | {{trace_result}} |

---

## 6. Test Environment

**OS:** {{os}}
**Runtime:** {{runtime_version}}
**Database:** {{database}}
**External Services:** {{external_services}}

**Environment Variables:**

```text
{{environment_variables}}
```

**Dependencies:**

```text
{{dependencies}}
```

---

## 7. Detailed Logs

```text
{{system_test_log}}
```

**Artifact Paths:**

{{log_artifact_paths}}

---

## 8. Limitations and Next Action

**Limitations:**

{{limitations}}

**Next Action:**

{{next_action}}

---

## 9. Sign-off

**Prepared by:** {{prepared_by}}
**Date:** {{sign_off_date}}
**Status:** {{sign_off_status}}

**Approval (if required):**

- [ ] QA Lead
- [ ] Project Manager
- [ ] Technical Lead

---

## 10. Notes

{{notes}}
