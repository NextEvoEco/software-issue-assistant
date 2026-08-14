---
meta:
  id: "o02-t09-scope-enforcement"
  type: task
  objective: "o02-saas-organization-onboarding"
  title: "Organization Scope Enforcement"
  status: "draft"
  owner_role: "software-engineer"
  created: "2026-08-14"
refs:
  objective: "docs/formulation/objectives/o02-saas-organization-onboarding.md"
  plan: "docs/workflow/tasks/o02/plan.md"
  boundary: "docs/workflow/boundaries/o02-t09-scope-enforcement.md"
  specifications:
    srs: ["docs/specs/srs.md"]
    cas: ["docs/specs/cas.md"]
    cis: ["docs/specs/cis.md"]
    css: ["docs/specs/css.md"]
  trace_ids:
    requirements: ["NFR-ISO-001", "NFR-ISO-002"]
    test: ["STS-TC-E2E-005"]
---

# Task: Organization Scope Enforcement (T09)

**Purpose**: Enforce multi-tenant isolation at database level  
**Effort**: 2 days | **Depends on**: T08 | **Blocks**: T10

## Functional Scope

**In Scope**:
- ALL Repository queries filter by organization_id
- Middleware passes scope context to all handlers
- Verify cross-organization data access prevented
- Audit that no data leak possible

**Out of Scope**:
- Application-level scope display (UI)
- Audit logging (defer to future)

## Acceptance Criteria

1. ✅ Query from org_id=1 cannot see data from org_id=2
2. ✅ All Repository methods include organization_id parameter
3. ✅ Middleware sets organization_id in request context
4. ✅ No data access bypasses organization filter
5. ✅ Scope enforced at query time (not post-fetch filtering)
6. ✅ E2E test STS-TC-E2E-005 multi-tenant isolation passing

## Outputs

| Type | Path | Acceptance |
| ---- | ---- | ---------- |
| Source | `app/repositories/user_repository.py` | Updated with org_id filtering |
| Source | `app/repositories/product_repository.py` | Updated with org_id filtering |
| Source | `app/repositories/organization_repository.py` | Updated with org_id filtering |
| Source | `app/middleware/auth_middleware.py` | Updated to set org_id in context |
| Test | `tests/integration_test_scope_enforcement.py` | Integration test for scope isolation |
| Evidence | `docs/workflow/evidence/o02-t09-scope-enforcement.md` | Test results |

## Dependencies

- T08 must be complete (authorization context available)
- All repositories created (T04, T06, T11)

**Blocks**: T10 (email uniqueness global scope depends on this)

---

**Created**: 2026-08-14 | **Boundary**: docs/workflow/boundaries/o02-t09-scope-enforcement.md
