---
meta:
  type: impact-report
  id: "impact-o{NN}-{slug}"
  status: "draft | confirmed | superseded"
  author: human user
  generate: AI Model
  owner_role: "system-analyst"
  created: "YYYY-MM-DD"
  updated: "YYYY-MM-DD"
  requirements_baseline: "srs | role-split"
refs:
  objective: "docs/formulation/objectives/{objective-id}.md"
  boundaries:
    srs: "docs/workflow/boundaries/srs-b{NN}-{slug}.md"
    sfr: "docs/workflow/boundaries/sfr-b{NN}-{slug}.md"
    snfr: "docs/workflow/boundaries/snfr-b{NN}-{slug}.md"
    sba: "docs/workflow/boundaries/sba-b{NN}-{slug}.md"
    sds: "docs/workflow/boundaries/sds-b{NN}-{slug}.md"
    sts: "docs/workflow/boundaries/sts-b{NN}-{slug}.md"
    cas: "docs/workflow/boundaries/cas-b{NN}-{slug}.md"
    cis: "docs/workflow/boundaries/cis-b{NN}-{slug}.md"
    css: "docs/workflow/boundaries/css-b{NN}-{slug}.md"
  related: []
relations:
  depends_on: []
  supersedes: []
  superseded_by: null
---

# Impact Analysis Report

## 1. Interpretation

{{input_interpretation}}

**Change request:** {{change_request}}

**Analysis date:** {{analysis_date}}

**Requirements baseline route:** `srs | role-split`

---

## 2. Scope Definition

### 2.1 Visible Scope

{{scope.visible}}

---

### 2.2 Expected Scope

{{scope.expected}}

### 2.3 Boundary Outputs

Record the Boundary action and resulting status for every specification target in scope.
Missing Boundaries are created as `draft` with `creation_method: impact`. Existing
confirmed Boundaries are preserved and may be marked `needs_review` or `stale`.

| Target                      | Boundary                                        | Action                     | Status                     | Reason / Trace IDs         |
| --------------------------- | ----------------------------------------------- | -------------------------- | -------------------------- | -------------------------- |
| SRS                         | `docs/workflow/boundaries/srs-b{NN}-{slug}.md`  | `{{boundary.srs.action}}`  | `{{boundary.srs.status}}`  | `{{boundary.srs.reason}}`  |
| Functional Requirements     | `docs/workflow/boundaries/sfr-b{NN}-{slug}.md`  | `{{boundary.sfr.action}}`  | `{{boundary.sfr.status}}`  | `{{boundary.sfr.reason}}`  |
| Non-Functional Requirements | `docs/workflow/boundaries/snfr-b{NN}-{slug}.md` | `{{boundary.snfr.action}}` | `{{boundary.snfr.status}}` | `{{boundary.snfr.reason}}` |
| Business Analysis           | `docs/workflow/boundaries/sba-b{NN}-{slug}.md`  | `{{boundary.sba.action}}`  | `{{boundary.sba.status}}`  | `{{boundary.sba.reason}}`  |
| SDS                         | `docs/workflow/boundaries/sds-b{NN}-{slug}.md`  | `{{boundary.sds.action}}`  | `{{boundary.sds.status}}`  | `{{boundary.sds.reason}}`  |
| STS                         | `docs/workflow/boundaries/sts-b{NN}-{slug}.md`  | `{{boundary.sts.action}}`  | `{{boundary.sts.status}}`  | `{{boundary.sts.reason}}`  |
| CAS                         | `docs/workflow/boundaries/cas-b{NN}-{slug}.md`  | `{{boundary.cas.action}}`  | `{{boundary.cas.status}}`  | `{{boundary.cas.reason}}`  |
| CIS                         | `docs/workflow/boundaries/cis-b{NN}-{slug}.md`  | `{{boundary.cis.action}}`  | `{{boundary.cis.status}}`  | `{{boundary.cis.reason}}`  |
| CSS                         | `docs/workflow/boundaries/css-b{NN}-{slug}.md`  | `{{boundary.css.action}}`  | `{{boundary.css.status}}`  | `{{boundary.css.reason}}`  |

### 2.4 Propagation Summary

| Target | Classification | Severity | Direct Cause | Downstream Effect |
| ------ | -------------- | -------- | ------------ | ----------------- |
{{scope.propagation_table}}

---

## 3. Anchor Index Chain (AIC)

List only anchors and Trace IDs found in the referenced artifacts. Leave optional code or
test tables empty when implementation evidence is not in scope.

### 3.1 SRS Anchors

| Anchor ID | Requirement | Trace IDs | Boundary | Status |
| --------- | ----------- | --------- | -------- | ------ |
{{anchor.srs_table}}

---

### 3.2 Role-Split Requirement Anchors

| Artifact                    | Anchor ID         | Requirement / Rule         | Trace IDs                | Boundary                | Owner Role               | Status                |
| --------------------------- | ----------------- | -------------------------- | ------------------------ | ----------------------- | ------------------------ | --------------------- |
| Functional Requirements     | {{anchor.fr_id}}  | {{anchor.fr_requirement}}  | {{anchor.fr_trace_ids}}  | {{anchor.fr_boundary}}  | Requirements Facilitator | {{anchor.fr_status}}  |
| Non-Functional Requirements | {{anchor.nfr_id}} | {{anchor.nfr_requirement}} | {{anchor.nfr_trace_ids}} | {{anchor.nfr_boundary}} | Technical Architect      | {{anchor.nfr_status}} |
| Business Analysis           | {{anchor.ba_id}}  | {{anchor.ba_rule}}         | {{anchor.ba_trace_ids}}  | {{anchor.ba_boundary}}  | Product Manager          | {{anchor.ba_status}}  |

---

### 3.3 SDS Anchors

| Anchor ID | Design Item | Trace To SRS | Trace IDs | Boundary | Status |
| --------- | ----------- | ------------ | --------- | -------- | ------ |
{{anchor.sds_table}}

---

### 3.4 STS Anchors

| Anchor ID | Test Strategy or Case | Trace To SRS | Trace To SDS | Trace To CAS/CIS/CSS | Boundary | Status |
| --------- | --------------------- | ------------ | ------------ | -------------------- | -------- | ------ |
{{anchor.sts_table}}

---

### 3.5 CAS Anchors

| Anchor ID | Architecture or Constraint | Trace IDs | Boundary | Status |
| --------- | -------------------------- | --------- | -------- | ------ |
{{anchor.cas_table}}

---

### 3.6 CIS Anchors

| Anchor ID | Implementation Strategy | Trace To SDS | Trace To CAS | Boundary | Status |
| --------- | ----------------------- | ------------ | ------------ | -------- | ------ |
{{anchor.cis_table}}

---

### 3.7 CSS Anchors

| Anchor ID | Code Structure Rule | Trace To CAS | Trace To CIS | Boundary | Status |
| --------- | ------------------- | ------------ | ------------ | -------- | ------ |
{{anchor.css_table}}

---

### 3.8 Test Code Evidence

| Anchor ID | Test File | Trace To STS | Trace To CSS | Evidence Status |
| --------- | --------- | ------------ | ------------ | --------------- |
{{anchor.test_code_table}}

---

### 3.9 Source Code Evidence

| Anchor ID | Source File | Trace To CSS | Trace To CAS/CIS | Evidence Status |
| --------- | ----------- | ------------ | ---------------- | --------------- |
{{anchor.source_code_table}}

---

## 4. Complete Tracking Chain (CTC)

### 4.1 Specification Dependency Chain

| Target                      | Boundary                   | Direct Dependencies                      | Downstream Targets | Impact Status         |
| --------------------------- | -------------------------- | ---------------------------------------- | ------------------ | --------------------- |
| SRS                         | `{{refs.boundaries.srs}}`  | Objective                                | SDS, CIS, CSS, STS | `{{ctc.srs_status}}`  |
| Functional Requirements     | `{{refs.boundaries.sfr}}`  | Objective + `sfr` interview              | SDS, STS           | `{{ctc.sfr_status}}`  |
| Non-Functional Requirements | `{{refs.boundaries.snfr}}` | Requirement Objective + `snfr` interview | SDS, CAS, STS      | `{{ctc.snfr_status}}` |
| Business Analysis           | `{{refs.boundaries.sba}}`  | Objective + `sba` interview              | SDS, STS           | `{{ctc.sba_status}}`  |
| SDS                         | `{{refs.boundaries.sds}}`  | SRS                                      | CIS, CSS, STS      | `{{ctc.sds_status}}`  |
| CAS                         | `{{refs.boundaries.cas}}`  | Objective                                | CIS, CSS, STS      | `{{ctc.cas_status}}`  |
| CIS                         | `{{refs.boundaries.cis}}`  | SDS, CAS                                 | CSS, STS           | `{{ctc.cis_status}}`  |
| CSS                         | `{{refs.boundaries.css}}`  | CAS, CIS                                 | STS                | `{{ctc.css_status}}`  |
| STS                         | `{{refs.boundaries.sts}}`  | SRS, SDS, CAS, CIS, CSS                  | None               | `{{ctc.sts_status}}`  |

### 4.2 Tracking Chain

| Chain ID | Objective Trace | Baseline Route | SRS / FR / NFR / BA Trace | SDS Trace | CAS Trace | CIS Trace | CSS Trace | STS Trace | Status |
| -------- | --------------- | -------------- | ------------------------- | --------- | --------- | --------- | --------- | --------- | ------ |
{{tracking_chain.table}}

Allowed status values:

- `COMPLETE`
- `PARTIAL`
- `PENDING`
- `BROKEN`

### 4.3 Chain Gap Analysis

{{tracking_chain.gaps}}

### 4.4 Required Follow-up

{{required_follow_up}}
