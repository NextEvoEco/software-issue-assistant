---
meta:
  type: boundary
  id: "o02-t04-member-invitation"
  title: "Execution Task Boundary: Member Invitation & Repository Layer (T04)"
  target: "task"
  phase: "implementation"
  status: "draft"
  creation_method: "plan"
  owner_role: "software-engineer"
refs:
  objective: "docs/formulation/objectives/o02-saas-organization-onboarding.md"
  plan: "docs/workflow/tasks/o02/plan.md"
  task: "docs/workflow/tasks/o02/t04-member-invitation.md"
  upstream: ["docs/specs/srs.md", "docs/specs/cas.md", "docs/specs/cis.md", "docs/specs/css.md"]
relations:
  depends_on: ["docs/workflow/boundaries/o02-t02-organization-application.md"]
  blocks: ["docs/workflow/tasks/o02/t05-password-setup.md", "docs/workflow/tasks/o02/t06-member-operations.md"]
trace_ids:
  expected: ["FR-USR-001", "BA-QUOTA-001", "STS-TC-INT-002"]
---

# Execution Task Boundary: T04 — Member Invitation & Repository Layer

## Purpose

Control execution of member invitation with quota enforcement and Repository pattern implementation.

## Scope

**In Scope**:
- POST /organizations/{org_id}/users endpoint
- Quota check (3 active members max)
- Repository pattern for User data access
- UserRepository with organization scope filtering
- User invitation business logic

**Out of Scope**:
- Email sending (defer to T03)
- Password setup (defer to T05)
- Admin operations beyond invitation (defer to T06)

## Acceptance Criteria

| # | Criterion | Status |
| - | --------- | ------ |
| 1 | Member invited successfully via POST endpoint | ☐ |
| 2 | Quota enforced (3 active members limit per org) | ☐ |
| 3 | 409 Conflict returned if quota exceeded | ☐ |
| 4 | UserRepository queries include organization_id filter | ☐ |
| 5 | User status set to 'invited' on creation | ☐ |
| 6 | Integration test STS-TC-INT-002 passes | ☐ |

## Expected Outputs

| Type | Path | Description |
| ---- | ---- | ----------- |
| Source | `app/repositories/user_repository.py` | UserRepository with scope filtering |
| Source | `app/services/user_management_service.py` | User business logic service |
| Source | `app/routes/users.py` | POST /organizations/{org_id}/users endpoint |
| Source | `app/schemas/user.py` | User request/response schemas |
| Test | `tests/integration_test_member_invitation.py` | Integration test |
| Evidence | `docs/workflow/evidence/o02-t04-member-invitation.md` | Test results |

## Constraints

**Musts**:
- Repository queries must include organization_id filter
- Quota check must count only active members (exclude deactivated)
- User status must be 'invited', not 'active'

**Must Nots**:
- Never allow quota bypass
- Never create member without organization_id

## Confirmation Status

**Status**: Draft (awaiting human confirmation)

Before execution:
- ✅ T02 complete (Organization and User models)
- ✅ Task description clear

---

**Boundary Created**: 2026-08-14
