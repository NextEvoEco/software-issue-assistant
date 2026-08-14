---
meta:
  id: "o02-t02-organization-application"
  type: task
  objective: "o02-saas-organization-onboarding"
  title: "Organization Application (End-to-End)"
  status: "draft"
  owner_role: "software-engineer"
  created: "2026-08-13"
refs:
  objective: "docs/formulation/objectives/o02-saas-organization-onboarding.md"
  plan: "docs/workflow/tasks/o02/plan.md"
  boundary: "docs/workflow/boundaries/o02-t02-organization-application.md"
  specifications:
    srs: ["docs/specs/srs.md"]
    cas: ["docs/specs/cas.md"]
    cis: ["docs/specs/cis.md"]
    css: ["docs/specs/css.md"]
  trace_ids:
    requirements: ["FR-ORG-001", "BA-ROLE-001"]
    test: ["STS-TC-INT-001"]
---

# Task: Organization Application (End-to-End) (T02)

**Purpose**: Implement organization creation with first admin user creation in atomic transaction  
**Effort**: 3-4 days | **Depends on**: T01 | **Blocks**: T04

## Functional Scope

**In Scope**:
- POST /auth/organizations endpoint
- Organization model and repository
- First admin user creation (role=admin, status=active)
- Email uniqueness check (global scope)
- Transaction-based atomicity
- Success response with organization_id and first admin info

**Out of Scope**:
- Subsequent admin operations (defer to T06)
- Organization name validation rules beyond required
- Batch organization creation

## Acceptance Criteria

1. ✅ Organization created with valid name, stored in database
2. ✅ First admin user created with role=admin, status=active, email unique globally
3. ✅ Organization + admin creation is atomic (both succeed or both fail)
4. ✅ Email already exists returns 409 Conflict with duplicate error
5. ✅ Success response includes organization_id, first_user_id, email
6. ✅ Integration test STS-TC-INT-001 passes

## Outputs

| Type | Path | Acceptance |
| ---- | ---- | ---------- |
| Source | `app/routes/auth.py` | POST /auth/organizations endpoint |
| Source | `app/models/organization.py` | Organization SQLAlchemy model |
| Source | `app/repositories/organization_repository.py` | OrganizationRepository CRUD |
| Source | `app/services/organization_service.py` | OrganizationService business logic |
| Test | `tests/integration_test_org_application.py` | Integration test covering happy path + error cases |
| Evidence | `docs/workflow/evidence/o02-t02-organization-application.md` | Test results |

## Dependencies

- T01 must be complete (auth token framework ready)
- AuthService.password_hashing available
- Database schema prepared

**Next Task**: T04 depends on this; T05-T07 can start after completion

---

**Created**: 2026-08-13 | **Boundary**: docs/workflow/boundaries/o02-t02-organization-application.md
