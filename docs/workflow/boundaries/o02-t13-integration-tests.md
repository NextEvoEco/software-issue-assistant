---
meta:
  type: boundary
  id: "o02-t13-integration-tests"
  title: "Execution Task Boundary: Integration Tests (T13)"
  target: "task"
  phase: "implementation"
  status: "draft"
  creation_method: "plan"
  owner_role: "qa-engineer"
refs:
  objective: "docs/formulation/objectives/o02-saas-organization-onboarding.md"
  plan: "docs/workflow/tasks/o02/plan.md"
  task: "docs/workflow/tasks/o02/t13-integration-tests.md"
  upstream: ["docs/specs/sts.md"]
relations:
  depends_on: ["docs/workflow/boundaries/o02-t01-authentication-middleware.md", "docs/workflow/boundaries/o02-t02-organization-application.md", "docs/workflow/boundaries/o02-t03-email-service.md", "docs/workflow/boundaries/o02-t04-member-invitation.md", "docs/workflow/boundaries/o02-t05-password-setup.md", "docs/workflow/boundaries/o02-t06-member-operations.md", "docs/workflow/boundaries/o02-t07-frontend-components.md", "docs/workflow/boundaries/o02-t08-authorization.md", "docs/workflow/boundaries/o02-t09-scope-enforcement.md", "docs/workflow/boundaries/o02-t10-email-uniqueness.md", "docs/workflow/boundaries/o02-t11-product-service.md"]
  blocks: ["docs/workflow/tasks/o02/t15-optimization.md"]
trace_ids:
  expected: ["STS-TC-INT-001", "STS-TC-INT-002", "STS-TC-INT-003", "STS-TC-INT-004", "STS-TC-INT-005"]
---

# Execution Task Boundary: T13 — Integration Tests

## Purpose

Control execution of integration tests with real database.

## Scope

**In Scope**:
- 5 integration tests (org app, invitation, password setup, deactivation, product)
- Real SQLite database with full schema
- Transaction testing
- Database constraint testing

**Out of Scope**:
- Browser automation (E2E tests)
- Performance load testing

## Acceptance Criteria

| # | Criterion | Status |
| - | --------- | ------ |
| 1 | 5 integration tests pass (all STS-TC-INT-* implemented) | ☐ |
| 2 | Real SQLite database with full schema initialized | ☐ |
| 3 | Database transactions validated (atomicity) | ☐ |
| 4 | All database constraints enforced | ☐ |
| 5 | Isolated database snapshots (no cross-test pollution) | ☐ |
| 6 | All STS-TC-INT-* tests passing | ☐ |

## Expected Outputs

| Type | Path | Description |
| ---- | ---- | ----------- |
| Test | `tests/integration_test_org_application.py` | Org creation flow test |
| Test | `tests/integration_test_member_invitation.py` | Member invitation + quota test |
| Test | `tests/integration_test_password_setup.py` | Password setup flow test |
| Test | `tests/integration_test_member_deactivation.py` | Deactivation + quota test |
| Test | `tests/integration_test_product_creation.py` | Product creation + auth test |
| Evidence | `docs/workflow/evidence/o02-t13-integration-tests.md` | Test results |

## Constraints

**Musts**:
- Use real SQLite database (not mock)
- Transaction atomicity verified
- Database constraints enforced
- Each test isolated (fresh database state)

**Must Nots**:
- Never share test data between tests
- Never rely on test execution order

## Confirmation Status

**Status**: Draft (awaiting human confirmation)

Before execution:
- ✅ All backend tasks (T01-T11) complete
- ✅ Database migration tools available

---

**Boundary Created**: 2026-08-14
