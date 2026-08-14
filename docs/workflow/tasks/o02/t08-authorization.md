---
meta:
  id: "o02-t08-authorization"
  type: task
  objective: "o02-saas-organization-onboarding"
  title: "Authorization Service & RBAC"
  status: "draft"
  owner_role: "software-engineer"
  created: "2026-08-14"
refs:
  objective: "docs/formulation/objectives/o02-saas-organization-onboarding.md"
  plan: "docs/workflow/tasks/o02/plan.md"
  boundary: "docs/workflow/boundaries/o02-t08-authorization.md"
  specifications:
    srs: ["docs/specs/srs.md"]
    cas: ["docs/specs/cas.md"]
    cis: ["docs/specs/cis.md"]
    css: ["docs/specs/css.md"]
  trace_ids:
    requirements: ["FR-SEC-001", "BA-ROLE-001"]
    test: ["STS-TC-INT-005", "STS-TC-E2E-004"]
---

# Task: Authorization Service & RBAC (T08)

**Purpose**: Implement role-based access control (admin vs member)  
**Effort**: 2-3 days | **Depends on**: T06 | **Blocks**: T09, T11

## Functional Scope

**In Scope**:
- AuthorizationService class with RBAC checks
- Admin-only operations (invite, deactivate, create product)
- Member-only operations (list own organization)
- Permission enforcement at service layer
- 403 Forbidden responses for unauthorized requests

**Out of Scope**:
- Fine-grained permission system (MVP has only admin/member)
- Permission UI display

## Acceptance Criteria

1. ✅ AuthorizationService created with check_admin() and check_member() methods
2. ✅ Non-admin attempting invite returns 403 Forbidden
3. ✅ Admin-only endpoints block members with 403
4. ✅ Permission checks happen before business logic
5. ✅ User context passed through middleware to service layer
6. ✅ Integration test STS-TC-INT-005 and E2E test STS-TC-E2E-004 pass

## Outputs

| Type | Path | Acceptance |
| ---- | ---- | ---------- |
| Source | `app/services/authorization_service.py` | AuthorizationService class with RBAC checks |
| Source | `app/middleware/auth_middleware.py` | Updated to pass user context to handlers |
| Test | `tests/integration_test_authorization.py` | Integration test for authorization enforcement |
| Evidence | `docs/workflow/evidence/o02-t08-authorization.md` | Test results |

## Dependencies

- T06 must be complete (User model has role field)
- Auth middleware from T01 available

**Blocks**: T09 (scope enforcement depends on auth context), T11 (product creation has admin checks)

---

**Created**: 2026-08-14 | **Boundary**: docs/workflow/boundaries/o02-t08-authorization.md
