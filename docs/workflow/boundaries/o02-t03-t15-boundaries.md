# Execution Task Boundaries: T03-T15 (Batch Reference)

Quick reference for Execution Task Boundaries for tasks T03 through T15. For detailed task definitions, see `docs/workflow/tasks/o02/t03-t15-definitions.md` and `plan.md`.

---

## Boundary Template Format

Each task boundary includes:
- **Purpose**: What the task delivers
- **Scope**: In/Out of scope
- **Acceptance Criteria**: 5-6 specific criteria
- **Outputs**: Source files, test files, evidence
- **Constraints**: Musts and Must Nots
- **Dependencies**: What must be complete first

---

## T03: Email Service & Registration Tokens

**Ref**: `o02-t03-email-service`

**Purpose**: Implement email service and registration token lifecycle

**Key Acceptance**:
- RegistrationToken model with 7-day expiry
- Token generation (32+ char cryptographically secure)
- Email sending (mock/SMTP/SendGrid)
- Old tokens invalidated on resend
- Integration test STS-TC-INT-003 passing

**Outputs**: `models/registration_token.py`, `repositories/registration_token_repository.py`, `utils/email_utils.py`

**Depends on**: T01, T02

---

## T04: Member Invitation & Repository Layer

**Ref**: `o02-t04-member-invitation`

**Purpose**: Implement member invitation with quota enforcement and Repository pattern

**Key Acceptance**:
- POST /organizations/{org_id}/users endpoint
- Quota check (3 active members max)
- Repository pattern for all User data access
- Organization scope filtering in queries
- Integration test STS-TC-INT-002 passing

**Outputs**: `repositories/user_repository.py`, `services/user_management_service.py`, `routes/users.py`

**Depends on**: T02 | **Blocks**: T05, T06

---

## T05: Password Setup Flow

**Ref**: `o02-t05-password-setup`

**Purpose**: Implement registration token validation and password setting

**Key Acceptance**:
- POST /auth/password-setup endpoint
- Token validation (not expired, not already used)
- Password hashing and verification
- User status transition: invited → active
- Integration test STS-TC-INT-003 passing

**Outputs**: `services/registration_service.py`, updated `routes/auth.py`

**Depends on**: T03, T04 | **Blocks**: T06

---

## T06: Member List & Admin Operations

**Ref**: `o02-t06-member-operations`

**Purpose**: Implement member listing, editing, deletion, and deactivation

**Key Acceptance**:
- GET /organizations/{org_id}/users (list members)
- PATCH edit email for invited users
- DELETE delete invitation
- PATCH deactivate member (soft delete)
- Integration tests STS-TC-INT-004/005 passing

**Outputs**: Extended `routes/users.py`, extended `services/user_management_service.py`

**Depends on**: T04, T05 | **Blocks**: T07, T08

---

## T07: Frontend Components (React)

**Ref**: `o02-t07-frontend-components`

**Purpose**: Implement React components for organization onboarding UI

**Key Acceptance**:
- Organization application form (name, email, password)
- Member management dashboard (list, invite, edit, delete, deactivate)
- Password setup page (from email link)
- Product creation form
- E2E tests STS-TC-E2E-001/002/003 passing

**Outputs**: `src/pages/`, `src/components/`, `src/services/`, `src/hooks/`

**Depends on**: T02, T04, T05, T06 | **Blocks**: T12

---

## T08: Authorization Service & RBAC

**Ref**: `o02-t08-authorization`

**Purpose**: Implement role-based access control (admin vs member)

**Key Acceptance**:
- AuthorizationService with RBAC checks
- Admin-only operations enforced
- 403 Forbidden for unauthorized requests
- Permission checks at service layer
- Integration test STS-TC-INT-005, E2E test STS-TC-E2E-004 passing

**Outputs**: `services/authorization_service.py`, updated `middleware/auth_middleware.py`

**Depends on**: T06 | **Blocks**: T09, T11

---

## T09: Organization Scope Enforcement

**Ref**: `o02-t09-scope-enforcement`

**Purpose**: Enforce multi-tenant isolation at database level

**Key Acceptance**:
- ALL Repository queries filter by organization_id
- No cross-organization data access possible
- Scope context passed through middleware
- E2E test STS-TC-E2E-005 multi-tenant isolation passing

**Outputs**: All `repositories/*.py` updated with scope filtering, `middleware/auth_middleware.py` context

**Depends on**: T08 | **Blocks**: T10

---

## T10: Email Uniqueness (Global Scope)

**Ref**: `o02-t10-email-uniqueness`

**Purpose**: Enforce global email uniqueness with database constraint

**Key Acceptance**:
- UNIQUE constraint on users.email
- Repository.email_exists() method
- 409 Conflict on duplicate email
- E2E test STS-TC-E2E-005 email uniqueness error passing

**Outputs**: `models/user.py` (constraint), `repositories/user_repository.py` (email_exists)

**Depends on**: T04, T09

---

## T11: Product Service & Creation

**Ref**: `o02-t11-product-service`

**Purpose**: Implement product creation with admin-only enforcement

**Key Acceptance**:
- POST /organizations/{org_id}/products endpoint
- Product model (name, description, owner)
- Admin-only authorization
- Organization scope enforcement
- Integration test STS-TC-INT-005 passing

**Outputs**: `models/product.py`, `repositories/product_repository.py`, `services/product_service.py`, `routes/products.py`

**Depends on**: T08, T09

---

## T12: Unit Tests

**Ref**: `o02-t12-unit-tests`

**Purpose**: Write unit tests for isolated business logic

**Key Acceptance**:
- 5 unit tests (email validation, password, state transitions, quota, token expiry)
- Coverage ≥95% on service modules
- All mocks configured
- Fast execution (< 1 second total)
- STS-TC-UNIT-* tests implemented and passing

**Outputs**: `tests/test_*.py` (5 files)

**Depends on**: All | **Blocks**: T15

---

## T13: Integration Tests

**Ref**: `o02-t13-integration-tests`

**Purpose**: Write integration tests with real database

**Key Acceptance**:
- 5 integration tests (org app, invitation, password setup, deactivation, product)
- Real SQLite database with full schema
- Transaction testing
- STS-TC-INT-* tests implemented and passing

**Outputs**: `tests/integration_test_*.py` (5 files)

**Depends on**: All | **Blocks**: T15

---

## T14: End-to-End Tests

**Ref**: `o02-t14-e2e-tests`

**Purpose**: Write E2E tests with browser automation

**Key Acceptance**:
- 5 E2E tests (full flow, invitation, isolation, email uniqueness)
- Browser automation (Playwright/Cypress) working
- Full user journeys tested
- STS-TC-E2E-* tests implemented and passing

**Outputs**: `tests/e2e_test_*.py` (5 files)

**Depends on**: All | **Blocks**: T15

---

## T15: Bug Fixes & Performance Optimization

**Ref**: `o02-t15-optimization`

**Purpose**: Fix defects and optimize performance

**Key Acceptance**:
- All defects from T12-T14 fixed
- List operations < 500ms response time
- All tests passing (no regressions)
- Code ready for deployment
- Performance benchmarks documented

**Outputs**: Bug fixes across all modules, performance report

**Depends on**: T12, T13, T14

---

## Summary

- **15 Tasks Total**: T01 (detailed boundary) + T02 (detailed boundary) + T03-T15 (batch reference)
- **All Boundaries**: Draft status, awaiting human confirmation
- **Dependency Chain**: T01 → T02 → T03-T11 (parallel within phases) → T12-T15 (sequential)
- **Trace Coverage**: All 16 FR, 9 NFR, 4 BA mapped to tasks and test cases

See `plan.md` for complete dependency graph and execution timeline.

---

**Created**: 2026-08-13
