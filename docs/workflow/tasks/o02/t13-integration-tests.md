---
meta:
  id: "o02-t13-integration-tests"
  type: task
  objective: "o02-saas-organization-onboarding"
  title: "Integration Tests"
  status: "draft"
  owner_role: "qa-engineer"
  created: "2026-08-14"
refs:
  objective: "docs/formulation/objectives/o02-saas-organization-onboarding.md"
  plan: "docs/workflow/tasks/o02/plan.md"
  boundary: "docs/workflow/boundaries/o02-t13-integration-tests.md"
  specifications:
    sts: ["docs/specs/sts.md"]
  trace_ids:
    test: ["STS-TC-INT-001", "STS-TC-INT-002", "STS-TC-INT-003", "STS-TC-INT-004", "STS-TC-INT-005"]
---

# Task: Integration Tests (T13)

**Purpose**: Write integration tests with real database  
**Effort**: 3 days | **Depends on**: All backend tasks (T01-T11) | **Blocks**: T15

## Functional Scope

**In Scope**:
- 5 integration tests covering:
  - Organization application flow (create org + first admin)
  - Member invitation with quota enforcement
  - Password setup from registration token
  - Member deactivation and quota release
  - Product creation with authorization
- Real SQLite database with full schema
- Transaction testing
- Database constraint testing

**Out of Scope**:
- Browser automation (defer to E2E tests)
- Performance load testing

## Acceptance Criteria

1. ✅ 5 integration tests pass (org app, invitation, password setup, deactivation, product)
2. ✅ Real SQLite database with full schema initialized
3. ✅ Database transactions validated (atomicity)
4. ✅ All database constraints enforced
5. ✅ All STS-TC-INT-* tests implemented
6. ✅ Tests use isolated database snapshots (no cross-test pollution)

## Outputs

| Type | Path | Acceptance |
| ---- | ---- | ---------- |
| Test | `tests/integration_test_org_application.py` | Organization creation flow test |
| Test | `tests/integration_test_member_invitation.py` | Member invitation + quota test |
| Test | `tests/integration_test_password_setup.py` | Password setup flow test |
| Test | `tests/integration_test_member_deactivation.py` | Deactivation + quota release test |
| Test | `tests/integration_test_product_creation.py` | Product creation + authorization test |
| Evidence | `docs/workflow/evidence/o02-t13-integration-tests.md` | Test results, database logs |

## Dependencies

- All backend tasks complete (T01-T11)
- Database migration tools available
- SQLite database configured

**Blocks**: T15 (optimization depends on test results)

---

**Created**: 2026-08-14 | **Boundary**: docs/workflow/boundaries/o02-t13-integration-tests.md
