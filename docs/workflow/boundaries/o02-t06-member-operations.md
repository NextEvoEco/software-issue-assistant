---
meta:
  type: boundary
  id: "o02-t06-member-operations"
  title: "Execution Task Boundary: Member List & Admin Operations (T06)"
  target: "task"
  phase: "implementation"
  status: "draft"
  creation_method: "plan"
  owner_role: "software-engineer"
refs:
  objective: "docs/formulation/objectives/o02-saas-organization-onboarding.md"
  plan: "docs/workflow/tasks/o02/plan.md"
  task: "docs/workflow/tasks/o02/t06-member-operations.md"
  upstream: ["docs/specs/srs.md", "docs/specs/cas.md", "docs/specs/cis.md", "docs/specs/css.md"]
relations:
  depends_on: ["docs/workflow/boundaries/o02-t04-member-invitation.md", "docs/workflow/boundaries/o02-t05-password-setup.md"]
  blocks: ["docs/workflow/tasks/o02/t07-frontend-components.md", "docs/workflow/tasks/o02/t08-authorization.md"]
trace_ids:
  expected: ["FR-USR-003", "FR-USR-004", "FR-USR-005", "STS-TC-INT-004", "STS-TC-INT-005"]
---

# Execution Task Boundary: T06 — Member List & Admin Operations

## Purpose

Control execution of member listing, editing, deletion, and deactivation operations.

## Scope

**In Scope**:
- GET /organizations/{org_id}/users (list members)
- PATCH edit email for invited users
- DELETE delete invitation
- PATCH deactivate member (soft delete)
- Quota release on deactivation

**Out of Scope**:
- Authorization checks (T08)
- Admin role enforcement (T08)

## Acceptance Criteria

| # | Criterion | Status |
| - | --------- | ------ |
| 1 | Member list returned with status, role, email | ☐ |
| 2 | Edit email updates and resends invitation | ☐ |
| 3 | Delete removes invitation entirely | ☐ |
| 4 | Deactivate marks as deactivated (soft delete) | ☐ |
| 5 | Deactivated user frees quota slot | ☐ |
| 6 | Integration tests STS-TC-INT-004/005 pass | ☐ |

## Expected Outputs

| Type | Path | Description |
| ---- | ---- | ----------- |
| Source | `app/routes/users.py` | All member endpoints |
| Source | `app/services/user_management_service.py` | Edit/delete/deactivate logic |
| Source | `app/schemas/user.py` | Updated schemas |
| Test | `tests/integration_test_member_operations.py` | Integration test |
| Evidence | `docs/workflow/evidence/o02-t06-member-operations.md` | Test results |

## Constraints

**Musts**:
- Deactivation must be soft delete (status change, not removal)
- Quota count must decrease on deactivation
- All operations must be organization-scoped

**Must Nots**:
- Never hard-delete user data
- Never bypass quota recalculation on deactivation

## Confirmation Status

**Status**: Draft (awaiting human confirmation)

Before execution:
- ✅ T04, T05 complete
- ✅ Task description clear

---

**Boundary Created**: 2026-08-14
