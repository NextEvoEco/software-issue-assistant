---
meta:
  type: boundary
  id: "o02-t14-e2e-tests"
  title: "Execution Task Boundary: End-to-End Tests (T14)"
  target: "task"
  phase: "implementation"
  status: "draft"
  creation_method: "plan"
  owner_role: "qa-engineer"
refs:
  objective: "docs/formulation/objectives/o02-saas-organization-onboarding.md"
  plan: "docs/workflow/tasks/o02/plan.md"
  task: "docs/workflow/tasks/o02/t14-e2e-tests.md"
  upstream: ["docs/specs/sts.md"]
relations:
  depends_on: ["docs/workflow/boundaries/o02-t01-authentication-middleware.md", "docs/workflow/boundaries/o02-t02-organization-application.md", "docs/workflow/boundaries/o02-t03-email-service.md", "docs/workflow/boundaries/o02-t04-member-invitation.md", "docs/workflow/boundaries/o02-t05-password-setup.md", "docs/workflow/boundaries/o02-t06-member-operations.md", "docs/workflow/boundaries/o02-t07-frontend-components.md", "docs/workflow/boundaries/o02-t08-authorization.md", "docs/workflow/boundaries/o02-t09-scope-enforcement.md", "docs/workflow/boundaries/o02-t10-email-uniqueness.md", "docs/workflow/boundaries/o02-t11-product-service.md"]
  blocks: ["docs/workflow/tasks/o02/t15-optimization.md"]
trace_ids:
  expected: ["STS-TC-E2E-001", "STS-TC-E2E-002", "STS-TC-E2E-003", "STS-TC-E2E-004", "STS-TC-E2E-005"]
---

# Execution Task Boundary: T14 — End-to-End Tests

## Purpose

Control execution of E2E tests with browser automation.

## Scope

**In Scope**:
- 5 E2E tests (org app flow, invitation, password setup, deactivation, multi-tenant isolation)
- Browser automation (Playwright or Cypress)
- Full user journeys end-to-end

**Out of Scope**:
- Performance load testing
- Mobile-specific testing

## Acceptance Criteria

| # | Criterion | Status |
| - | --------- | ------ |
| 1 | 5 E2E tests pass (all STS-TC-E2E-* implemented) | ☐ |
| 2 | Browser automation framework set up | ☐ |
| 3 | Full user journeys tested end-to-end | ☐ |
| 4 | Multi-tenant isolation verified at browser | ☐ |
| 5 | Email uniqueness error displayed correctly | ☐ |
| 6 | All STS-TC-E2E-* tests passing | ☐ |

## Expected Outputs

| Type | Path | Description |
| ---- | ---- | ----------- |
| Test | `tests/e2e_test_org_application_flow.py` | Org application E2E test |
| Test | `tests/e2e_test_member_invitation_flow.py` | Member invitation E2E test |
| Test | `tests/e2e_test_password_setup_flow.py` | Password setup E2E test |
| Test | `tests/e2e_test_member_deactivation_flow.py` | Member deactivation E2E test |
| Test | `tests/e2e_test_multi_tenant_isolation.py` | Multi-tenant isolation E2E test |
| Evidence | `docs/workflow/evidence/o02-t14-e2e-tests.md` | Test results, screenshots |

## Constraints

**Musts**:
- Real browser automation (Playwright/Cypress)
- Full end-to-end user journeys
- Dev server running for tests
- Multi-tenant isolation verified at browser level

**Must Nots**:
- Never mock user interactions
- Never skip actual browser navigation

## Confirmation Status

**Status**: Draft (awaiting human confirmation)

Before execution:
- ✅ All frontend tasks (T07) complete
- ✅ All backend tasks (T01-T11) complete
- ✅ Browser automation framework configured

---

**Boundary Created**: 2026-08-14
