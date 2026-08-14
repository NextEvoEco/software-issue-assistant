---
meta:
  type: boundary
  id: "o02-t08-authorization"
  title: "Execution Task Boundary: Authorization Service & RBAC (T08)"
  target: "task"
  phase: "implementation"
  status: "draft"
  creation_method: "plan"
  owner_role: "software-engineer"
refs:
  objective: "docs/formulation/objectives/o02-saas-organization-onboarding.md"
  plan: "docs/workflow/tasks/o02/plan.md"
  task: "docs/workflow/tasks/o02/t08-authorization.md"
  upstream: ["docs/specs/srs.md", "docs/specs/cas.md", "docs/specs/cis.md", "docs/specs/css.md"]
relations:
  depends_on: ["docs/workflow/boundaries/o02-t06-member-operations.md"]
  blocks: ["docs/workflow/tasks/o02/t09-scope-enforcement.md", "docs/workflow/tasks/o02/t11-product-service.md"]
trace_ids:
  expected: ["FR-SEC-001", "BA-ROLE-001", "STS-TC-INT-005", "STS-TC-E2E-004"]
---

# Execution Task Boundary: T08 — Authorization Service & RBAC

## Purpose

Control execution of role-based access control implementation.

## Scope

**In Scope**:
- AuthorizationService class with RBAC checks
- Admin-only operations (invite, deactivate, create product)
- Member-only operations (list own organization)
- Permission enforcement at service layer
- 403 Forbidden responses

**Out of Scope**:
- Fine-grained permission system
- Permission UI display

## Acceptance Criteria

| # | Criterion | Status |
| - | --------- | ------ |
| 1 | AuthorizationService created with check methods | ☐ |
| 2 | Non-admin attempting invite returns 403 | ☐ |
| 3 | Admin-only endpoints block members with 403 | ☐ |
| 4 | Permission checks before business logic | ☐ |
| 5 | User context passed through middleware | ☐ |
| 6 | Tests STS-TC-INT-005 and STS-TC-E2E-004 pass | ☐ |

## Expected Outputs

| Type | Path | Description |
| ---- | ---- | ----------- |
| Source | `app/services/authorization_service.py` | AuthorizationService class |
| Source | `app/middleware/auth_middleware.py` | Updated middleware |
| Test | `tests/integration_test_authorization.py` | Integration test |
| Evidence | `docs/workflow/evidence/o02-t08-authorization.md` | Test results |

## Constraints

**Musts**:
- Role check before business logic executes
- Default to deny (secure by default)
- User context available in all service methods

**Must Nots**:
- Never bypass authorization checks
- Never implement at route layer (use service layer)

## Confirmation Status

**Status**: Draft (awaiting human confirmation)

Before execution:
- ✅ T06 complete (User model has role field)
- ✅ Task description clear

---

**Boundary Created**: 2026-08-14
