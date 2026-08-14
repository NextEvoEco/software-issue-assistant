---
meta:
  type: boundary
  id: "o02-t02-organization-application"
  title: "Execution Task Boundary: Organization Application (T02)"
  target: "task"
  phase: "implementation"
  status: "draft"
  creation_method: "plan"
  owner_role: "software-engineer"
refs:
  objective: "docs/formulation/objectives/o02-saas-organization-onboarding.md"
  plan: "docs/workflow/tasks/o02/plan.md"
  task: "docs/workflow/tasks/o02/t02-organization-application.md"
  upstream: ["docs/specs/srs.md", "docs/specs/cas.md", "docs/specs/cis.md", "docs/specs/css.md"]
relations:
  depends_on: ["docs/workflow/boundaries/o02-t01-authentication-middleware.md"]
  blocks: ["docs/workflow/tasks/o02/t04-member-invitation.md"]
trace_ids:
  expected: ["FR-ORG-001", "BA-ROLE-001", "STS-TC-INT-001"]
---

# Execution Task Boundary: T02 — Organization Application

## Purpose

Control execution of organization creation with atomic first admin user creation.

## Scope

**In Scope**:
- POST /auth/organizations endpoint
- Organization model and database table
- First admin user creation in transaction
- Email uniqueness enforcement

**Out of Scope**:
- Organization updates or deletion
- Admin profile management
- Subsequent admin operations

## Acceptance Criteria

| # | Criterion | Status |
| - | --------- | ------ |
| 1 | Organization created with name stored | ☐ |
| 2 | First admin created (role=admin, status=active) | ☐ |
| 3 | Organization + admin creation atomic (both or neither) | ☐ |
| 4 | Email uniqueness checked globally (409 on duplicate) | ☐ |
| 5 | Success response includes org_id, user_id, email | ☐ |
| 6 | Integration test STS-TC-INT-001 passes | ☐ |

## Expected Outputs

| Type | Path | Description |
| ---- | ---- | ----------- |
| Source | `app/models/organization.py` | SQLAlchemy Organization model |
| Source | `app/repositories/organization_repository.py` | OrganizationRepository CRUD |
| Source | `app/services/organization_service.py` | Business logic service |
| Source | `app/routes/auth.py` | POST /auth/organizations endpoint |
| Test | `tests/integration_test_org_application.py` | Integration test |
| Evidence | `docs/workflow/evidence/o02-t02-organization-application.md` | Test results, coverage |

## Constraints

**Musts**:
- Database transaction for org + admin creation
- Email checked against global scope (all organizations)
- First admin always created as status=active

**Must Nots**:
- Never allow two admins per organization
- Never create organization without admin
- Never skip email uniqueness check

## Confirmation Status

**Status**: Draft (awaiting human confirmation)

Before execution:
- ✅ T01 complete (auth framework ready)
- ✅ Task description clear
- ✅ Inputs available (all specifications approved)

---

**Boundary Created**: 2026-08-13
