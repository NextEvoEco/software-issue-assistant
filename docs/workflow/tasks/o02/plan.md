---
meta:
  type: plan
  id: "o02-saas-organization-onboarding-plan"
  objective: "o02-saas-organization-onboarding"
  title: "Implementation Task Plan: SaaS Organization Onboarding"
  owner_role: "delivery-planner"
  created: "2026-08-13"
  updated: "2026-08-13"
  status: "draft"
refs:
  objective: "docs/formulation/objectives/o02-saas-organization-onboarding.md"
  goal: "docs/formulation/goals/g02-saas-organization-onboarding.md"
  requirements:
    - "docs/specs/srs.md"
  design:
    - "docs/specs/sds.md"
  architecture:
    - "docs/specs/cas.md"
  implementation:
    - "docs/specs/cis.md"
  structure:
    - "docs/specs/css.md"
  test:
    - "docs/specs/sts.md"
  ui_design:
    - "docs/design/u02-saas-organization-onboarding.md"
---

# Implementation Task Plan: SaaS Organization Onboarding (o02)

> **Objective**: Build a trial SaaS platform's organization onboarding capability with organization application, admin creation, member management, and product boundaries.
>
> **Target Completion**: Phase-based delivery (4 weeks estimated)

---

## 1. Objective Summary

**Goal**: Enable organizations to apply, create structures with admin governance, invite members, and establish product boundaries for RAG and authorization features.

**Scope**:
- ✅ Organization application with first admin creation
- ✅ Single admin enforcement and member quota (3 active members)
- ✅ Member invitation with registration tokens and email
- ✅ Password setup from email links
- ✅ Member deactivation (soft delete) with quota release
- ✅ Product creation by admin
- ✅ Multi-tenant data isolation
- ✅ RBAC (admin vs member roles)

**Out of Scope**:
- ❌ Sign-up (independent flow)
- ❌ Billing and usage limits
- ❌ Enterprise RBAC
- ❌ Audit logging (MVP)
- ❌ Organization lifecycle management

---

## 2. Specification Baseline

**Requirements**: docs/specs/srs.md
- 16 Functional Requirements (FR-ORG-001 through FR-PROD-001)
- 9 Non-Functional Requirements (NFR-SEC-001 through NFR-USA-002)
- 4 Business Analysis Rules (BA-QUOTA-001 through BA-EMAIL-001)

**Design**: docs/specs/sds.md (10 components, 4 flows)

**Architecture**: docs/specs/cas.md (15 modules, 7 constraints)

**Implementation**: docs/specs/cis.md (8 decisions, 4 flows)

**Structure**: docs/specs/css.md (frontend + backend file structure)

**Test**: docs/specs/sts.md (15 test cases: 5 unit, 5 integration, 5 E2E)

**UI Design**: docs/design/u02-saas-organization-onboarding.md (4 pages)

---

## 3. Complete Task Set

### Phase 1: Authentication Foundation (Tasks T01-T03)

Establish core authentication, token management, and the first organization flow.

#### T01: Authentication Middleware & Token Service

**Scope**: Token generation, validation, middleware implementation  
**Dependencies**: None  
**Acceptance**: Token creation with expiry, verification on each request, authenticated context available

#### T02: Organization Application (End-to-End)

**Scope**: POST /auth/organizations endpoint, user table, first admin creation  
**Dependencies**: T01  
**Acceptance**: Organization + admin created in single transaction, email uniqueness checked globally

#### T03: Email Service & Registration Tokens

**Scope**: RegistrationToken model, 7-day validity, token generation, email sending  
**Dependencies**: T01, T02  
**Acceptance**: Tokens generated, stored, and expired tokens rejected

### Phase 2: Member Management (Tasks T04-T08)

Implement invitation, password setup, member list, and admin operations.

#### T04: Member Invitation & Repository Layer

**Scope**: User invitation, quota check, Repository pattern implementation  
**Dependencies**: T02  
**Acceptance**: Members invited up to quota, quota enforced, Repository methods functional

#### T05: Password Setup Flow

**Scope**: Registration token validation, password hashing, status transition  
**Dependencies**: T03, T04  
**Acceptance**: User sets password via email link, status changes invited → active

#### T06: Member List & Admin Operations

**Scope**: List members API, edit email (invited users), delete invitation, deactivate (active users)  
**Dependencies**: T04, T05  
**Acceptance**: All CRUD operations working, soft delete for deactivation, quota freed

#### T07: Frontend Components (React)

**Scope**: Organization application form, member management dashboard, password setup page, product creation form  
**Dependencies**: T02, T04, T05, T06  
**Acceptance**: All forms functional, validation working, API calls integrated

#### T08: Authorization Service & Role-Based Access Control

**Scope**: RBAC implementation, admin-only operations, member permissions  
**Dependencies**: T06  
**Acceptance**: Admin checks enforced, member operations restricted, unauthorized returns 403

### Phase 3: Isolation & Constraints (Tasks T09-T11)

Implement multi-tenant isolation, scope enforcement, and business rules.

#### T09: Organization Scope Enforcement

**Scope**: Query filtering by organization_id in all repositories, middleware scope context  
**Dependencies**: T08  
**Acceptance**: Cross-organization data access prevented, scope filter on all queries

#### T10: Email Uniqueness (Global Scope)

**Scope**: Database unique constraint, Repository.email_exists() method, conflict handling  
**Dependencies**: T04, T09  
**Acceptance**: Duplicate emails rejected globally, 409 Conflict returned

#### T11: Product Service & Creation

**Scope**: Product model, API endpoint, authorization check (admin only)  
**Dependencies**: T08, T09  
**Acceptance**: Products created per organization, admin-only enforced, scope isolated

### Phase 4: Testing & Verification (Tasks T12-T15)

Write and execute comprehensive test suite.

#### T12: Unit Tests

**Scope**: Email validation, password strength, state transitions, quota calculation, token expiry  
**Dependencies**: All  
**Acceptance**: 5 unit tests passing, ≥95% code coverage on services

#### T13: Integration Tests

**Scope**: Organization application transaction, invitation + quota, password setup, deactivation, product creation  
**Dependencies**: All  
**Acceptance**: 5 integration tests passing with real SQLite database

#### T14: End-to-End Tests

**Scope**: Full organization flow, member invitation + registration, multi-tenant isolation, email uniqueness error  
**Dependencies**: All  
**Acceptance**: 5 E2E tests passing in browser (Playwright or Cypress)

#### T15: Bug Fixes & Performance Optimization

**Scope**: Address any defects found during T12-T14, optimize queries, verify response times  
**Dependencies**: T12, T13, T14  
**Acceptance**: All tests passing, response times <500ms for list operations, no critical bugs

---

## 4. Task Dependency Graph

```
T01 (Middleware)
  ├─ T02 (Org Application)
  │   ├─ T04 (Invitation)
  │   │   ├─ T05 (Password Setup)
  │   │   │   └─ T06 (Member Ops)
  │   │   │       ├─ T08 (RBAC)
  │   │   │       │   ├─ T09 (Scope Filter)
  │   │   │       │   └─ T10 (Email Uniqueness)
  │   │   │       └─ T11 (Product Service)
  │   │   └─ T03 (Email & Tokens)
  │   │       └─ T05
  │
  └─ T07 (Frontend Components)
      └─ T12 (Unit Tests)
          └─ T13 (Integration Tests)
              └─ T14 (E2E Tests)
                  └─ T15 (Optimization)
```

---

## 5. Execution Order

| Phase | Week | Tasks | Deliverable |
| ----- | ---- | ----- | ----------- |
| 1 | W1 | T01, T02, T03 | Auth working, org creation functional |
| 2 | W2-W3 | T04, T05, T06, T07, T08 | Member management complete, frontend ready |
| 3 | W3 | T09, T10, T11 | Multi-tenant isolation enforced, product service live |
| 4 | W4 | T12, T13, T14, T15 | All tests passing, bug fixes complete |

---

## 6. Acceptance Coverage Matrix

| Requirement | Task | Test Case |
| ----------- | ---- | --------- |
| FR-ORG-001 | T02 | STS-TC-INT-001 |
| FR-AUTH-001 | T01 | STS-TC-UNIT-003 |
| FR-AUTH-002 | T05 | STS-TC-INT-003 |
| FR-USER-001 | T04 | STS-TC-INT-002 |
| FR-USER-002 | T06 | STS-TC-E2E-002 |
| FR-USER-003 | T06 | STS-TC-INT-004 |
| FR-USER-004 | T06 | STS-TC-INT-004 |
| FR-USER-005 | T06 | STS-TC-INT-005 |
| FR-PROD-001 | T11 | STS-TC-INT-005 |
| NFR-SEC-001 | T01, T05 | STS-TC-UNIT-001 |
| NFR-SEC-002 | T01 | STS-TC-UNIT-003 |
| NFR-SEC-003 | T08 | STS-TC-E2E-004 |
| NFR-SEC-004 | T09 | STS-TC-E2E-005 |
| BA-QUOTA-001 | T04 | STS-TC-INT-002 |
| BA-EMAIL-001 | T10 | STS-TC-E2E-005 |

---

## 7. Constraints & Handoff Rules

### Execution Constraints

1. **Database Transactions**: T02, T04, T05 must use transactions for atomicity
2. **Email Service**: T03, T06 must handle email failures gracefully
3. **Token Expiry**: T03 tokens expire after 7 days; old tokens invalidated on resend
4. **Soft Delete**: T06 must mark users as deactivated, not delete
5. **Scope Filtering**: All T09 queries must include organization_id in WHERE clause

### Handoff Rules

- **T01 → T02**: Middleware must be testable independently
- **T02 → T04**: Database schema must support users with status column
- **T03 → T05**: Tokens must be cryptographically secure
- **T06 → T08**: Authorization checks must happen before business logic
- **T08 → T09**: Service layer must pass authenticated context to repositories
- **T12 → T13**: Unit tests must mock external dependencies; integration tests use real DB

---

## 8. Unresolved Questions

| # | Question | Owner | Status |
| - | --------- | ----- | ------ |
| 1 | JWT vs opaque token selection? | T01 | open |
| 2 | Which email service (SendGrid, SMTP, mock)? | T03 | open |
| 3 | Session storage (Redis vs database)? | T01 | open |
| 4 | Audit logging implementation? | T15 | deferred to v2 |

---

## 9. Confirmation Status

**Plan Status**: Draft (awaiting human confirmation)

Before execution, confirm:
- ✅ All specifications (SRS, SDS, CAS, CIS, CSS, STS, UI) are approved
- ✅ Task dependencies are realistic and no circular dependencies exist
- ✅ T01-T03 (foundation) unblocked
- ✅ Unresolved questions answered or escalated

---

## 10. Planning Notes

This plan decomposes o02 into 15 independently executable tasks across 4 phases:

1. **Foundation** (T01-T03): Auth, organization, tokens
2. **Capabilities** (T04-T08): Member management, frontend, RBAC
3. **Constraints** (T09-T11): Isolation, business rules, products
4. **Quality** (T12-T15): Tests, fixes, optimization

Each task includes clear acceptance criteria, test plan references, and specification traceability. Tasks can be executed in parallel within phases but must respect cross-phase dependencies.

---

**Plan Created**: 2026-08-13  
**Estimated Duration**: 4 weeks  
**Delivery Planner**: Claude AI  
**Next Action**: Human confirmation + T01-T03 execution
