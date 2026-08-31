---
meta:
  type: review-report
  id: "review-{target}-{artifact-id}"
  status: "approved | changes_requested | stale"
  author: human user
  generate: AI Model
  owner_role: "{review-owner-role}"
  target: "goal | intent | objective | sfr | snfr | sba | srs | sds | cas | cis | css | sts"
  target_artifact: "{target-artifact-path}"
  created: "YYYY-MM-DD"
  updated: "YYYY-MM-DD"
refs:
  objective: null
  target: "{target-artifact-path}"
  template: ".adc/templates/{template-path}.md"
  role: ".adc/roles/{role}.md"
  boundary: null
  interview: null
  upstream: []
  related: []
relations:
  depends_on: []
  supersedes: []
  superseded_by: null
---

# Review Report: {{target_label}}

## 1. Summary

**Review target:** {{target}}
**Target artifact:** {{target_artifact}}
**Review date:** {{review_date}}
**Reviewer role:** {{reviewer_role}}
**Overall result:** `approved | changes_requested | stale`
**Highest severity:** `blocker | warning | note | none`

{{summary}}

## 2. Scope And Inputs

| Input Type        | Path                | Status               | Notes               |
| ----------------- | ------------------- | -------------------- | ------------------- |
| Target artifact   | {{target_artifact}} | {{target_status}}    | {{target_notes}}    |
| Template          | {{template_path}}   | {{template_status}}  | {{template_notes}}  |
| Role              | {{role_path}}       | {{role_status}}      | {{role_notes}}      |
| Objective         | {{objective_path}}  | {{objective_status}} | {{objective_notes}} |
| Boundary          | {{boundary_path}}   | {{boundary_status}}  | {{boundary_notes}}  |
| Interview         | {{interview_path}}  | {{interview_status}} | {{interview_notes}} |
| Upstream artifact | {{upstream_path}}   | {{upstream_status}}  | {{upstream_notes}}  |

## 3. Findings

| ID             | Severity     | File / Section   | Violated Contract     | Traceability Impact     | Corrective Action     |
| -------------- | ------------ | ---------------- | --------------------- | ----------------------- | --------------------- |
| {{finding_id}} | {{severity}} | {{file_section}} | {{violated_contract}} | {{traceability_impact}} | {{corrective_action}} |

Use the selected review skill's finding ID prefix, such as `REVIEW-SRS-001`.

## 4. Proposed Changes

{{proposed_changes}}

If `--apply` was provided, record the applied file changes instead of proposed changes.
When the overall result is `approved`, record the target artifact status update to
`confirmed` even when no other file changes were applied.

## 5. Decision

**Result:** `approved | changes_requested | stale`

**Target artifact status after review:** `confirmed | unchanged`

**Rationale:** {{decision_rationale}}

**Next action:** {{next_action}}

## 6. Limitations

{{limitations}}
