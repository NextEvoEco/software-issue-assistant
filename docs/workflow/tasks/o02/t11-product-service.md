---
meta:
  id: "o02-t11-product-service"
  type: task
  objective: "o02-saas-organization-onboarding"
  title: "Product Service & Creation"
  status: "draft"
  owner_role: "software-engineer"
  created: "2026-08-14"
refs:
  objective: "docs/formulation/objectives/o02-saas-organization-onboarding.md"
  plan: "docs/workflow/tasks/o02/plan.md"
  boundary: "docs/workflow/boundaries/o02-t11-product-service.md"
  specifications:
    srs: ["docs/specs/srs.md"]
    cas: ["docs/specs/cas.md"]
    cis: ["docs/specs/cis.md"]
    css: ["docs/specs/css.md"]
  trace_ids:
    requirements: ["FR-PROD-001"]
    test: ["STS-TC-INT-005"]
---

# Task: Product Service & Creation (T11)

**Purpose**: Implement product creation with admin-only enforcement  
**Effort**: 2 days | **Depends on**: T08, T09 | **Blocks**: None

## Functional Scope

**In Scope**:
- POST /organizations/{org_id}/products endpoint
- Product model (name, description)
- ProductRepository CRUD
- Admin-only authorization check
- Organization scope enforcement

**Out of Scope**:
- Product update/delete (MVP)
- Product versioning

## Acceptance Criteria

1. ✅ Product created with org_id, name, description
2. ✅ Admin-only enforcement (members get 403)
3. ✅ Products are organization-scoped (cannot see cross-org products)
4. ✅ POST returns 201 Created with product details
5. ✅ Integration test STS-TC-INT-005 passing
6. ✅ E2E test from T07 (product creation page) passing

## Outputs

| Type | Path | Acceptance |
| ---- | ---- | ---------- |
| Source | `app/models/product.py` | Product SQLAlchemy model |
| Source | `app/repositories/product_repository.py` | ProductRepository CRUD |
| Source | `app/services/product_service.py` | Product business logic service |
| Source | `app/routes/products.py` | POST /organizations/{org_id}/products endpoint |
| Source | `app/schemas/product.py` | Product request/response schemas |
| Test | `tests/integration_test_product_creation.py` | Integration test for product creation |
| Evidence | `docs/workflow/evidence/o02-t11-product-service.md` | Test results |

## Dependencies

- T08 must be complete (AuthorizationService for admin checks)
- T09 must be complete (organization scope enforcement)

**Blocks**: None (testing tasks follow)

---

**Created**: 2026-08-14 | **Boundary**: docs/workflow/boundaries/o02-t11-product-service.md
