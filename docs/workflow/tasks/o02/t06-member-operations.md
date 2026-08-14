---
meta:
  id: "o02-t06-member-operations"
  type: task
  objective: "o02-saas-organization-onboarding"
  title: "Member List & Admin Operations"
  status: "draft"
  owner_role: "software-engineer"
  created: "2026-08-14"
refs:
  objective: "docs/formulation/objectives/o02-saas-organization-onboarding.md"
  plan: "docs/workflow/tasks/o02/plan.md"
  boundary: "docs/workflow/boundaries/o02-t06-member-operations.md"
  specifications:
    srs: ["docs/specs/srs.md"]
    cas: ["docs/specs/cas.md"]
    cis: ["docs/specs/cis.md"]
    css: ["docs/specs/css.md"]
  trace_ids:
    requirements: ["FR-USR-003", "FR-USR-004", "FR-USR-005"]
    test: ["STS-TC-INT-004", "STS-TC-INT-005"]
---

# Task: Member List & Admin Operations (T06)

**Purpose**: Implement member listing, editing, deletion, and deactivation  
**Effort**: 3 days | **Depends on**: T04, T05 | **Blocks**: T07, T08

## Functional Scope

**In Scope**:
- GET /organizations/{org_id}/users (list members with filters)
- PATCH /organizations/{org_id}/users/{user_id} (edit email for invited users)
- DELETE /organizations/{org_id}/users/{user_id} (delete invitation)
- PATCH /organizations/{org_id}/users/{user_id}/deactivate (deactivate member - soft delete)
- Quota release on deactivation

**Out of Scope**:
- Authorization checks (defer to T08)
- Admin role enforcement (defer to T08)

## Acceptance Criteria

1. ✅ Member list returned with status, role, email, created_at
2. ✅ Edit email updates invited user and triggers resend
3. ✅ Delete removes invitation record entirely
4. ✅ Deactivate marks active user as deactivated (soft delete, status=deactivated)
5. ✅ Deactivated user frees quota slot (count decreases)
6. ✅ Integration tests STS-TC-INT-004/005 pass

## Outputs

| Type | Path | Acceptance |
| ---- | ---- | ---------- |
| Source | `app/routes/users.py` | All member endpoints (list, edit, delete, deactivate) |
| Source | `app/services/user_management_service.py` | Extended with edit/delete/deactivate logic |
| Source | `app/schemas/user.py` | Updated with deactivation schema |
| Test | `tests/integration_test_member_operations.py` | Integration test for all member operations |
| Evidence | `docs/workflow/evidence/o02-t06-member-operations.md` | Test results |

## Dependencies

- T04 must be complete (UserRepository, invitation logic)
- T05 must be complete (RegistrationToken for resend)

**Blocks**: T07 (React components need these endpoints), T08 (authorization checks on these operations)

---

**Created**: 2026-08-14 | **Boundary**: docs/workflow/boundaries/o02-t06-member-operations.md
