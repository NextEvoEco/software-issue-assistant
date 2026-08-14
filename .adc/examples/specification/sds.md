---
id: SDS-AUTH
document: Authentication Baseline Design
version: V1
status: draft
requirements_baseline: srs
author: human user
generate: AI Model
owner_role: system-designer
refs:
  objective: docs/formulation/objectives/o01-authentication-baseline.md
  boundary: docs/workflow/boundaries/sds-b01-authentication-baseline.md
  interview: docs/workflow/interviews/sds-i01-authentication-baseline.md
  impact_report: docs/reports/impact/impact-o01-authentication-baseline.md
  upstream:
    - docs/specs/srs.md
  primary: docs/specs/srs.md
  related:
    - docs/design/Login.html
trace_ids:
  - SDS-AUTH-001
  - SDS-AUTH-002
  - SDS-AUTH-003
created: 2026-08-01
updated: 2026-08-06
---

# Software Design Specification (SDS)

> Generation Boundary: `docs/workflow/boundaries/sds-b01-authentication-baseline.md`
> This example maps SRS requirements into abstract design only.

---

## Change History

| Version | Date       | Author          | Description                   |
| ------- | ---------- | --------------- | ----------------------------- |
| V1      | 2026-08-01 | system-designer | Initial authentication design |

---

## 1. Purpose & Scope

### 1.1 Purpose

Describe the abstract design for MVP authentication.

### 1.2 Scope

Includes authentication flow, protected route behavior, and protected API boundary.

---

## 2. Design Overview

#### SDS-AUTH-001

**Title**  
Authentication boundary

**Description**  
The application separates unauthenticated login access from protected authenticated features.

**Trace**

- SRS: `FR-AUTH-001`, `FR-AUTH-003`

---

## 3. Design Components

### 3.1 Login Interface

**Responsibilities**

- Collect username and password input.
- Submit authentication requests.
- Display safe failure feedback.

**Trace**

- SRS: `FR-AUTH-001`, `NFR-AUTH-001`

### 3.2 Session Guard

**Responsibilities**

- Determine whether the user has an authenticated context.
- Redirect unauthenticated frontend access to `/login`.
- Preserve the target feature boundary without defining session storage mechanics.

**Trace**

- SRS: `FR-AUTH-002`, `FR-AUTH-003`

### 3.3 Protected API Boundary

**Responsibilities**

- Reject unauthenticated API requests.
- Allow downstream feature APIs to assume an authenticated user context after the guard passes.

**Trace**

- SRS: `FR-AUTH-003`

---

## 4. Interaction & Data Flow

```text
User -> Login Interface -> Authentication API -> Authenticated Context -> Protected Feature
```

---

## 5. Interfaces & Adapters

#### SDS-INT-AUTH-001

**DESCRIPTION**
The Login Interface adapter translates user credentials into an authentication request and translates the service result into authenticated context or safe failure feedback.

**TRACE**

- SRS: `FR-AUTH-001`, `NFR-AUTH-001`
- BA: `BA-AUTH-001`

---

## 6. Cross-Cutting Concerns

#### SDS-XCUT-AUTH-001

**DESCRIPTION**
Authentication state is treated as a cross-cutting guard for protected navigation and protected API requests.

**TRACE**

- SRS: `FR-AUTH-003`
- NFR: `NFR-AUTH-001`

---

## 7. Error Handling Strategy

#### SDS-ERR-AUTH-001

**DESCRIPTION**
Authentication failures use a generic user-facing result and do not disclose whether an account identifier or password was valid.

**TRACE**

- SRS: `NFR-AUTH-001`
- BA: `BA-AUTH-001`

---

## 8. Deployment & Operational Design

#### SDS-OPS-AUTH-001

**DESCRIPTION**
The authentication boundary is deployed across the React SPA and FastAPI service; protected API enforcement remains server-side.

**TRACE**

- SRS: `FR-AUTH-003`
- NFR: `NFR-AUTH-001`

---

## Appendix A. Traceability Policy (Informative)

All design items preserve links to the SRS and relevant role-split requirement traces when those artifacts are used.

---

## Appendix B. Authoring and Structural Constraints (Informative)

- Design items retain stable IDs.
- Concrete language and file layout decisions belong to CAS, CIS, and CSS.

---

## Appendix C. Notes

Persistent login behavior is outside the current Boundary.
