---
meta:
  type: boundary
  id: "o02-t11-product-service"
  title: "Execution Task Boundary: Product Service & Creation (T11)"
  target: "task"
  phase: "implementation"
  status: "draft"
  creation_method: "plan"
  owner_role: "software-engineer"
refs:
  objective: "docs/formulation/objectives/o02-saas-organization-onboarding.md"
  plan: "docs/workflow/tasks/o02/plan.md"
  task: "docs/workflow/tasks/o02/t11-product-service.md"
  upstream: ["docs/specs/srs.md", "docs/specs/cas.md", "docs/specs/cis.md", "docs/specs/css.md"]
relations:
  depends_on: ["docs/workflow/boundaries/o02-t08-authorization.md", "docs/workflow/boundaries/o02-t09-scope-enforcement.md"]
  blocks: []
trace_ids:
  expected: ["FR-PROD-001", "STS-TC-INT-005"]
---

# Execution Task Boundary: T11 — Product Service & Creation

## Purpose

Control execution of product creation with admin-only enforcement.

## Scope

**In Scope**:
- POST /organizations/{org_id}/products endpoint
- Product model (name, description)
- ProductRepository CRUD
- Admin-only authorization check
- Organization scope enforcement

**Out of Scope**:
- Product update/delete (MVP)
- Product versioning
- Product access control per member

## Acceptance Criteria

| # | Criterion | Status |
| - | --------- | ------ |
| 1 | Product created with org_id, name, description | ☐ |
| 2 | Admin-only enforcement (members get 403) | ☐ |
| 3 | Products are organization-scoped | ☐ |
| 4 | POST returns 201 Created with product details | ☐ |
| 5 | Integration test STS-TC-INT-005 passing | ☐ |
| 6 | E2E test (T07 product creation) passing | ☐ |

## Expected Outputs

| Type | Path | Description |
| ---- | ---- | ----------- |
| Source | `app/models/product.py` | Product SQLAlchemy model |
| Source | `app/repositories/product_repository.py` | ProductRepository CRUD |
| Source | `app/services/product_service.py` | Product business logic |
| Source | `app/routes/products.py` | POST /organizations/{org_id}/products endpoint |
| Source | `app/schemas/product.py` | Product request/response schemas |
| Test | `tests/integration_test_product_creation.py` | Integration test |
| Evidence | `docs/workflow/evidence/o02-t11-product-service.md` | Test results |

## Constraints

**Musts**:
- Admin-only authorization enforced
- Organization scope enforced (cannot see cross-org products)
- 201 Created response on successful creation

**Must Nots**:
- Never allow non-admin to create products
- Never expose products across organization boundaries

## Confirmation Status

**Status**: Draft (awaiting human confirmation)

Before execution:
- ✅ T08 complete (AuthorizationService)
- ✅ T09 complete (organization scope enforcement)

---

**Boundary Created**: 2026-08-14
