---
meta:
  type: task
  id: "o00-t07-smtp-configuration"
  title: "SMTP configuration & mail adapter"
  track: "requirement"
  status: "completed"
  complexity: "M"
  estimated_duration: "2 days"
  source: "o00 task plan"
  author: human user
  generate: AI Model
  created: "2026-09-02"
  updated: "2026-09-02"
  owner_role: "software-engineer"
refs:
  goal: "docs/formulation/goals/g00-product-goals-roadmap.md"
  objective: "docs/formulation/objectives/o00-software-issue-assistant-product-baseline.md"
  requirements_baseline: "srs"
  specifications:
    - "docs/specs/srs.md"
    - "docs/specs/sds.md"
    - "docs/specs/cas.md"
    - "docs/specs/cis.md"
    - "docs/specs/css.md"
    - "docs/specs/sts.md"
  execution_boundary: "docs/workflow/boundaries/o00-t07-smtp-configuration.md"
  evidence: "docs/workflow/evidence/o00-t07-smtp-configuration.md"
  primary: "docs/workflow/tasks/o00/plan.md"
  related:
    - "docs/design/smtp_settings.html"
relations:
  depends_on:
    - "docs/workflow/tasks/o00/t01-backend-app-skeleton.md"
    - "docs/workflow/tasks/o00/t05-authorization-protected-routes.md"
  supersedes: []
  superseded_by: null
---

# Task: SMTP configuration & mail adapter

> Implementation Task. Its Execution Task Boundary is separate from all specification Boundaries.

---

## 1. Purpose

After this task, admins configure SMTP (host, port, username, password, encryption), test
connectivity, and the system sends password-reset and account notifications through an isolated
SMTP adapter that masks secrets and logs failures without blocking unrelated operations
(CAS-INT-003, SDS-INT-004).

---

## 2. Boundary

### In Scope

* SMTP settings CRUD (admin-only), plaintext + TLS/SSL, connectivity test.
* SMTP adapter boundary for reset/notification delivery; mail-failure logging.
* SMTP settings screen per `smtp_settings.html`.

### Out of Scope

* Account creation/reset flows that request mail (t08) — they call this adapter.

---

## 3. Must / Must Not

### Must

* Mask/omit SMTP credentials on read (NFR-SEC-002).
* Log mail failures without blocking unrelated operations (NFR-REL-001).

### Must Not

* Depend on a mandatory third-party mail SaaS (NFR-PORT-001).

## 4. Inputs

| Artifact | Source |
| -------- | ------ |
| SMTP requirement | docs/specs/srs.md (FR-AUTH-008, NFR-SEC-002) |
| SMTP adapter contract | docs/specs/cas.md (CAS-INT-003), sds (SDS-INT-004) |
| SMTP screen | docs/design/smtp_settings.html |

## 5. Outputs

| Artifact | Path |
| -------- | ---- |
| SMTP config + adapter | src/backend/mail/ |
| SMTP settings UI | src/frontend/src/features/admin/smtp/ |
| Test code | src/backend/tests/test_smtp.py |
| Execution Task Boundary | docs/workflow/boundaries/o00-t07-smtp-configuration.md |
| Evidence | docs/workflow/evidence/o00-t07-smtp-configuration.md |

## 6. Acceptance Criteria

* [x] Admins configure SMTP settings and run a connectivity test.
* [x] Reset/notification flows use configured SMTP; plaintext and TLS/SSL supported.
* [x] Mail errors are logged and do not block unrelated operations.
* [x] Credential reads are masked; SMTP screen matches `smtp_settings.html`.

## 7. Test Plan

```
cd src/backend && pytest tests/test_smtp.py
```

## 8. Notes

Account administration (t08) consumes this adapter for welcome/reset/status emails.
