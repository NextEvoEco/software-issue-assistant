---
meta:
  type: impact-report
  id: "impact-o01-authentication-baseline"
  status: "draft"
  author: human user
  generate: AI Model
  owner_role: "system-analyst"
  created: "2026-08-06"
  updated: "2026-08-06"
  requirements_baseline: "srs"
refs:
  objective: "docs/formulation/objectives/o01-authentication-baseline.md"
  boundaries:
    srs: "docs/workflow/boundaries/srs-b01-authentication-baseline.md"
    sfr: null
    snfr: null
    sba: null
    sds: "docs/workflow/boundaries/sds-b01-authentication-baseline.md"
    sts: "docs/workflow/boundaries/sts-b01-authentication-baseline.md"
    cas: "docs/workflow/boundaries/cas-b01-authentication-baseline.md"
    cis: "docs/workflow/boundaries/cis-b01-authentication-baseline.md"
    css: "docs/workflow/boundaries/css-b01-authentication-baseline.md"
  related:
    - "docs/specs/srs.md"
    - "docs/specs/sds.md"
    - "docs/specs/cas.md"
    - "docs/specs/cis.md"
    - "docs/specs/css.md"
    - "docs/specs/sts.md"
relations:
  depends_on:
    - "docs/formulation/objectives/o01-authentication-baseline.md"
  supersedes: []
  superseded_by: null
---

# Impact Analysis Report

## 1. Interpretation

The requested change establishes an authentication baseline for the MVP. The visible request affects login, logout, protected frontend routes, protected backend APIs, and safe authentication failure behavior.

**Change request:** Add an authentication baseline for protected Software Issue Assistant usage.

**Analysis date:** 2026-08-06

**Requirements baseline route:** `srs`

---

## 2. Scope Definition

### 2.1 Visible Scope

- Login form behavior.
- Logout behavior.
- Protected route access.
- Protected API access.
- Safe login failure feedback.

---

### 2.2 Expected Scope

- SRS requirements for authentication behavior.
- SDS design for authentication boundaries.
- CAS architecture constraints for frontend and backend authentication.
- CIS conceptual implementation guidance.
- CSS code structure for authentication modules and tests.
- STS behavior-level test coverage.

### 2.3 Boundary Outputs

| Target                      | Boundary                                                      | Action         | Status           | Reason / Trace IDs                                          |
| --------------------------- | ------------------------------------------------------------- | -------------- | ---------------- | ----------------------------------------------------------- |
| SRS                         | `docs/workflow/boundaries/srs-b01-authentication-baseline.md` | `created`      | `draft`          | `FR-AUTH-001`, `FR-AUTH-002`, `FR-AUTH-003`, `NFR-AUTH-001` |
| Functional Requirements     | not applicable                                                | `not_selected` | `not_applicable` | SRS route retained; role-split output not selected          |
| Non-Functional Requirements | not applicable                                                | `not_selected` | `not_applicable` | SRS route retained; role-split output not selected          |
| Business Analysis           | not applicable                                                | `not_selected` | `not_applicable` | SRS route retained; role-split output not selected          |
| SDS                         | `docs/workflow/boundaries/sds-b01-authentication-baseline.md` | `created`      | `draft`          | downstream from SRS                                         |
| STS                         | `docs/workflow/boundaries/sts-b01-authentication-baseline.md` | `created`      | `draft`          | final verification target                                   |
| CAS                         | `docs/workflow/boundaries/cas-b01-authentication-baseline.md` | `created`      | `draft`          | technical architecture needed for protected API enforcement |
| CIS                         | `docs/workflow/boundaries/cis-b01-authentication-baseline.md` | `created`      | `draft`          | downstream from SDS and CAS                                 |
| CSS                         | `docs/workflow/boundaries/css-b01-authentication-baseline.md` | `created`      | `draft`          | downstream from CAS and CIS                                 |

### 2.4 Propagation Summary

| Target | Classification | Severity | Direct Cause                                                                       | Downstream Effect  |
| ------ | -------------- | -------- | ---------------------------------------------------------------------------------- | ------------------ |
| SRS    | `direct`       | `high`   | Authentication baseline changes user-facing requirements.                          | SDS, CIS, CSS, STS |
| CAS    | `direct`       | `high`   | Backend enforcement and frontend client boundaries require architecture decisions. | CIS, CSS, STS      |
| SDS    | `downstream`   | `medium` | SRS requirements require abstract design.                                          | CIS, CSS, STS      |
| CIS    | `downstream`   | `medium` | SDS and CAS must be bridged into implementation guidance.                          | CSS, STS           |
| CSS    | `downstream`   | `medium` | CAS and CIS determine module structure.                                            | STS                |
| STS    | `downstream`   | `medium` | All specification targets must be testable.                                        | None               |

---

## 3. Anchor Index Chain (AIC)

### 3.1 SRS Anchors

| Anchor ID    | Requirement                          | Trace IDs                     | Boundary                          | Status   |
| ------------ | ------------------------------------ | ----------------------------- | --------------------------------- | -------- |
| FR-AUTH-001  | User login                           | `o01-authentication-baseline` | `srs-b01-authentication-baseline` | impacted |
| FR-AUTH-002  | User logout                          | `o01-authentication-baseline` | `srs-b01-authentication-baseline` | impacted |
| FR-AUTH-003  | Protected access enforcement         | `o01-authentication-baseline` | `srs-b01-authentication-baseline` | impacted |
| NFR-AUTH-001 | Safe authentication failure behavior | `o01-authentication-baseline` | `srs-b01-authentication-baseline` | impacted |

---

### 3.2 Role-Split Requirement Anchors

| Artifact                    | Anchor ID      | Requirement / Rule | Trace IDs             | Boundary       | Owner Role               | Status         |
| --------------------------- | -------------- | ------------------ | --------------------- | -------------- | ------------------------ | -------------- |
| Functional Requirements     | not applicable | SRS route selected | `FR-*` remain in SRS  | not applicable | Requirements Facilitator | not applicable |
| Non-Functional Requirements | not applicable | SRS route selected | `NFR-*` remain in SRS | not applicable | Technical Architect      | not applicable |
| Business Analysis           | not applicable | SRS route selected | `BA-*` remain in SRS  | not applicable | Product Manager          | not applicable |

---

### 3.3 SDS Anchors

| Anchor ID    | Design Item             | Trace To SRS                 | Trace IDs                     | Boundary                          | Status   |
| ------------ | ----------------------- | ---------------------------- | ----------------------------- | --------------------------------- | -------- |
| SDS-AUTH-001 | Authentication boundary | `FR-AUTH-001`, `FR-AUTH-003` | `o01-authentication-baseline` | `sds-b01-authentication-baseline` | impacted |

---

### 3.4 STS Anchors

| Anchor ID   | Test Strategy or Case                        | Trace To SRS   | Trace To SDS   | Trace To CAS/CIS/CSS                           | Boundary                          | Status   |
| ----------- | -------------------------------------------- | -------------- | -------------- | ---------------------------------------------- | --------------------------------- | -------- |
| TC-AUTH-001 | Successful login                             | `FR-AUTH-001`  | `SDS-AUTH-001` | `CIS-AUTH-001`, `CSS-AUTH-001`                 | `sts-b01-authentication-baseline` | impacted |
| TC-AUTH-002 | Safe failed login                            | `NFR-AUTH-001` | `SDS-AUTH-001` | `CSS-AUTH-001`                                 | `sts-b01-authentication-baseline` | impacted |
| TC-AUTH-003 | Protected API rejects unauthenticated access | `FR-AUTH-003`  | `SDS-AUTH-001` | `CAS-AUTH-001`, `CIS-AUTH-002`, `CSS-AUTH-002` | `sts-b01-authentication-baseline` | impacted |

---

### 3.5 CAS Anchors

| Anchor ID    | Architecture or Constraint              | Trace IDs                    | Boundary                          | Status   |
| ------------ | --------------------------------------- | ---------------------------- | --------------------------------- | -------- |
| CAS-AUTH-001 | Backend authentication enforcement      | `FR-AUTH-003`                | `cas-b01-authentication-baseline` | impacted |
| CAS-AUTH-002 | Frontend authentication client boundary | `FR-AUTH-001`, `FR-AUTH-002` | `cas-b01-authentication-baseline` | impacted |

---

### 3.6 CIS Anchors

| Anchor ID    | Implementation Strategy           | Trace To SDS   | Trace To CAS   | Boundary                          | Status   |
| ------------ | --------------------------------- | -------------- | -------------- | --------------------------------- | -------- |
| CIS-AUTH-001 | Login flow implementation concept | `SDS-AUTH-001` | `CAS-AUTH-002` | `cis-b01-authentication-baseline` | impacted |
| CIS-AUTH-002 | Protected request concept         | `SDS-AUTH-001` | `CAS-AUTH-001` | `cis-b01-authentication-baseline` | impacted |
| CIS-AUTH-003 | Logout concept                    | `SDS-AUTH-001` | `CAS-AUTH-002` | `cis-b01-authentication-baseline` | impacted |

---

### 3.7 CSS Anchors

| Anchor ID    | Code Structure Rule            | Trace To CAS                   | Trace To CIS                                   | Boundary                          | Status   |
| ------------ | ------------------------------ | ------------------------------ | ---------------------------------------------- | --------------------------------- | -------- |
| CSS-AUTH-001 | Frontend authentication module | `CAS-AUTH-002`                 | `CIS-AUTH-001`, `CIS-AUTH-003`                 | `css-b01-authentication-baseline` | impacted |
| CSS-AUTH-002 | Backend authentication module  | `CAS-AUTH-001`                 | `CIS-AUTH-001`, `CIS-AUTH-002`                 | `css-b01-authentication-baseline` | impacted |
| CSS-AUTH-003 | Authentication test structure  | `CAS-AUTH-001`, `CAS-AUTH-002` | `CIS-AUTH-001`, `CIS-AUTH-002`, `CIS-AUTH-003` | `css-b01-authentication-baseline` | impacted |

---

### 3.8 Test Code Evidence

| Anchor ID | Test File     | Trace To STS  | Trace To CSS  | Evidence Status        |
| --------- | ------------- | ------------- | ------------- | ---------------------- |
| None      | Not generated | Not available | Not available | pending implementation |

---

### 3.9 Source Code Evidence

| Anchor ID | Source File   | Trace To CSS  | Trace To CAS/CIS | Evidence Status        |
| --------- | ------------- | ------------- | ---------------- | ---------------------- |
| None      | Not generated | Not available | Not available    | pending implementation |

---

## 4. Complete Tracking Chain (CTC)

### 4.1 Specification Dependency Chain

| Target                      | Boundary                                                      | Direct Dependencies                      | Downstream Targets | Impact Status    |
| --------------------------- | ------------------------------------------------------------- | ---------------------------------------- | ------------------ | ---------------- |
| SRS                         | `docs/workflow/boundaries/srs-b01-authentication-baseline.md` | Objective                                | SDS, CIS, CSS, STS | `direct`         |
| Functional Requirements     | not applicable                                                | Objective + `sfr` interview              | SDS, STS           | `not_applicable` |
| Non-Functional Requirements | not applicable                                                | Requirement Objective + `snfr` interview | SDS, CAS, STS      | `not_applicable` |
| Business Analysis           | not applicable                                                | Objective + `sba` interview              | SDS, STS           | `not_applicable` |
| SDS                         | `docs/workflow/boundaries/sds-b01-authentication-baseline.md` | SRS                                      | CIS, CSS, STS      | `downstream`     |
| CAS                         | `docs/workflow/boundaries/cas-b01-authentication-baseline.md` | Objective                                | CIS, CSS, STS      | `direct`         |
| CIS                         | `docs/workflow/boundaries/cis-b01-authentication-baseline.md` | SDS, CAS                                 | CSS, STS           | `downstream`     |
| CSS                         | `docs/workflow/boundaries/css-b01-authentication-baseline.md` | CAS, CIS                                 | STS                | `downstream`     |
| STS                         | `docs/workflow/boundaries/sts-b01-authentication-baseline.md` | SRS, SDS, CAS, CIS, CSS                  | None               | `downstream`     |

### 4.2 Tracking Chain

| Chain ID       | Objective Trace               | Baseline Route | SRS / FR / NFR / BA Trace | SDS Trace      | CAS Trace      | CIS Trace      | CSS Trace      | STS Trace     | Status     |
| -------------- | ----------------------------- | -------------- | ------------------------- | -------------- | -------------- | -------------- | -------------- | ------------- | ---------- |
| AUTH-CHAIN-001 | `o01-authentication-baseline` | `srs`          | `FR-AUTH-001`             | `SDS-AUTH-001` | `CAS-AUTH-002` | `CIS-AUTH-001` | `CSS-AUTH-001` | `TC-AUTH-001` | `COMPLETE` |
| AUTH-CHAIN-002 | `o01-authentication-baseline` | `srs`          | `FR-AUTH-003`             | `SDS-AUTH-001` | `CAS-AUTH-001` | `CIS-AUTH-002` | `CSS-AUTH-002` | `TC-AUTH-003` | `COMPLETE` |

Allowed status values:

- `COMPLETE`
- `PARTIAL`
- `PENDING`
- `BROKEN`

### 4.3 Chain Gap Analysis

- No source code or test code evidence exists yet because implementation has not started.
- Persistent login behavior remains open and is not included in the current Boundary.

### 4.4 Required Follow-up

- Review the six draft Boundaries.
- Generate or revise `docs/specs/srs.md`, `docs/specs/sds.md`, `docs/specs/cas.md`, `docs/specs/cis.md`, `docs/specs/css.md`, and `docs/specs/sts.md`.
- Split implementation tasks after the specification set is reviewed.
