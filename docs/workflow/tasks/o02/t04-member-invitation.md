---
meta:
  id: "o02-t04-member-invitation"
  type: task
  objective: "o02-saas-organization-onboarding"
  title: "Member Invitation & Repository Layer"
  status: "draft"
  owner_role: "software-engineer"
  created: "2026-08-14"
refs:
  objective: "docs/formulation/objectives/o02-saas-organization-onboarding.md"
  plan: "docs/workflow/tasks/o02/plan.md"
  boundary: "docs/workflow/boundaries/o02-t04-member-invitation.md"
  specifications:
    srs: ["docs/specs/srs.md"]
    cas: ["docs/specs/cas.md"]
    cis: ["docs/specs/cis.md"]
    css: ["docs/specs/css.md"]
  trace_ids:
    requirements: ["FR-USR-001", "BA-QUOTA-001"]
    test: ["STS-TC-INT-002"]
---

# Task: Member Invitation & Repository Layer (T04)

**Purpose**: Implement member invitation with quota enforcement and Repository pattern  
**Effort**: 3 days | **Depends on**: T02 | **Blocks**: T05, T06

## Functional Scope

**In Scope**:
- POST /organizations/{org_id}/users endpoint (invite member)
- Quota check (3 active members max)
- Repository pattern for all User data access
- UserRepository with organization scope filtering
- User invitation business logic

**Out of Scope**:
- Email sending (defer to T03)
- Password setup (defer to T05)
- Admin operations like deactivation (defer to T06)

## Acceptance Criteria

1. ✅ Member invited successfully via POST endpoint
2. ✅ Quota enforced (3 active members limit per organization)
3. ✅ 409 Conflict returned if quota exceeded
4. ✅ UserRepository queries include organization_id filter
5. ✅ User status set to 'invited' on creation
6. ✅ Integration test STS-TC-INT-002 passes

## Outputs

| Type | Path | Acceptance |
| ---- | ---- | ---------- |
| Source | `app/repositories/user_repository.py` | UserRepository CRUD with scope filtering |
| Source | `app/services/user_management_service.py` | User business logic service |
| Source | `app/routes/users.py` | POST /organizations/{org_id}/users endpoint |
| Source | `app/schemas/user.py` | User request/response schemas |
| Test | `tests/integration_test_member_invitation.py` | Integration test for quota and invitation |
| Evidence | `docs/workflow/evidence/o02-t04-member-invitation.md` | Test results |

## Dependencies

- T02 must be complete (Organization and User models)
- Database schema prepared

**Blocks**: T05, T06 depend on this

---

**Created**: 2026-08-14 | **Boundary**: docs/workflow/boundaries/o02-t04-member-invitation.md
