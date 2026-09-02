---
meta:
  type: evidence
  id: "o00-t07-smtp-configuration"
  title: "SMTP configuration & mail adapter"
  track: "requirement"
  status: "completed"
  author: human user
  generate: AI Model
  owner_role: "quality-engineer"
  executed_by: "Claude Code"
  execution_date: "2026-09-02"
  execution_time: "2026-09-02 14:40-14:50 +08:00"
  created: "2026-09-02"
  updated: "2026-09-02"
refs:
  goal: "docs/formulation/goals/g00-product-goals-roadmap.md"
  objective: "docs/formulation/objectives/o00-software-issue-assistant-product-baseline.md"
  requirements_baseline: "srs"
  task: "docs/workflow/tasks/o00/t07-smtp-configuration.md"
  execution_boundary: "docs/workflow/boundaries/o00-t07-smtp-configuration.md"
  specifications:
    - "docs/specs/srs.md"
    - "docs/specs/sds.md"
    - "docs/specs/cas.md"
    - "docs/specs/cis.md"
    - "docs/specs/css.md"
    - "docs/specs/sts.md"
  primary: "docs/workflow/tasks/o00/plan.md"
  related:
    - "docs/design/smtp_settings.html"
relations:
  supersedes: []
  superseded_by: null
---

# Evidence: SMTP configuration & mail adapter

---

## 1. Summary

Verified the `t07` SMTP boundary as part of loop-safe stage `S05`. The backend provides admin-only
SMTP settings CRUD, a connectivity test that is separate from persistence, an isolated SMTP adapter
(`StandardSmtpConnector`) supporting plaintext / STARTTLS / SSL-TLS, a non-blocking notification
send path, and mail-failure logging. Credentials are masked on read. The frontend provides an
admin-only SMTP settings screen aligned to `docs/design/smtp_settings.html`. Source and tests were
already present under `src/`; this loop iteration ran the suites and confirmed acceptance.

---

## 2. Files Verified

| File | Role |
| ---- | ---- |
| `src/backend/mail/models.py` | SMTP settings + encryption enum + masked view model. |
| `src/backend/mail/service.py` | Admin-guarded save/get/test, adapter, non-blocking send, failure log, masking. |
| `src/backend/mail/router.py` | `/api/admin/smtp/settings` (get/put) and `/api/admin/smtp/test`. |
| `src/backend/tests/test_smtp.py` | Save/read-masked/test, user-403, plaintext/SSL + failure logging. |
| `src/frontend/src/features/admin/smtp/SmtpSettingsScreen.tsx` | Admin SMTP settings screen. |
| `src/frontend/src/features/admin/smtp/__tests__/smtp.test.tsx` | Screen render + save + test-state tests. |

---

## 3. Behavior Confirmed

* Admins save SMTP settings (host/port/username/password/encryption/sender) and run a connectivity
  test; save and test are separate operations.
* Encryption modes plaintext (`none`), `starttls`, and `ssl_tls` are all accepted and persisted.
* `send_notification` and `test_connection` catch adapter exceptions, record a `mail_failures`
  entry (and audit event), and return a `MailDeliveryResult` rather than raising — unrelated
  operations are never blocked.
* Reads return a masked view (`password_configured`, `password_mask = "********"`); the SMTP
  password plaintext never appears in the API response.
* Non-admin users receive `403` on both read and write.

---

## 4. Test Results

### Acceptance Criteria Verification

| Criterion | Result | Notes |
| --------- | ------ | ----- |
| Admins configure SMTP settings and run a connectivity test. | PASS | `test_admin_can_save_read_masked_settings_and_test_connection` exercises save + read + test. |
| Reset/notification flows use configured SMTP; plaintext and TLS/SSL supported. | PASS | `send_notification` uses stored settings; plaintext/STARTTLS/SSL-TLS covered. Account-flow wiring (welcome/reset) is consumed by `t08`. |
| Mail errors are logged and do not block unrelated operations. | PASS | Failing connector returns `delivered=False`, logs `mail_send` failure; caller not blocked. |
| Credential reads are masked; SMTP screen matches `smtp_settings.html`. | PASS | Masked view returned; frontend test asserts masked credential state on the settings screen. |

### Test Output

```text
cd src/backend && pytest tests/test_smtp.py
2 passed

cd src/backend && pytest
31 passed

cd src/frontend && npm test -- --run features/admin/smtp
2 passed
```

### UI Design Verification

| Design Reference | State / Check | Result | Notes |
| ---------------- | ------------- | ------ | ----- |
| `docs/design/smtp_settings.html` | Admin-only SMTP settings form | PASS | Screen renders host/port/username/password/encryption/sender fields. |
| `docs/design/smtp_settings.html` | Masked credential + test states | PASS | Component test asserts masked credential state and success/failure test outcomes. |

---

## 5. Known Limitations

* Password reset and account-notification wiring (welcome mail, reset link) is consumed by `t08`
  account administration; `t07` provides the adapter and `send_notification` path.
* `StandardSmtpConnector` performs real network I/O; tests use a fake connector at the adapter
  boundary.

---

## 6. Next Suggested Task

**Next task:** remaining `S05` sibling `t09`, then stage `S06` (`t08`, `t10`) from
`docs/workflow/tasks/o00/plan.md`.
