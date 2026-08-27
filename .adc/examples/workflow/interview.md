---
meta:
  type: interview
  id: "iv01-authentication-baseline-intent"
  title: "Authentication Baseline Intent Interview"
  category: "intent"
  target: "intent"
  requirements_baseline: "not_applicable"
  track: "requirement"
  status: "clarified"
  source: "goal"
  created: "2026-08-01"
  updated: "2026-08-01"
  owner_role: "requirements-facilitator"
refs:
  target: "docs/formulation/intents/i01-authentication-baseline.md"
  boundary: null
  primary: "docs/formulation/goals/g01-software-issue-assistant-mvp.md"
  related:
    - "docs/design/Login.html"
    - "docs/engineering/architecture.md"
relations:
  supersedes: []
  superseded_by: null
---

# Interview: Authentication Baseline Intent Interview

---

## 1. Goal Of This Interview

Clarify whether the authentication baseline is small enough for one intent and identify the boundaries that must be preserved before objective generation.

---

## 2. Context

The MVP goal requires protected access to core issue search and answer features. Login UI is represented by `docs/design/Login.html`. The authentication mechanism and session security details still require technical confirmation.

---

## 3. Questions And Answers

### Q1: Login Method

**Question:** Should MVP authentication assume username/password only?

**Reason:** The selected login method determines whether social login, SSO, password reset, and identity provider work belong in this intent.

**Answer:** Username/password only for MVP.

**Answered by:** user

**Status:** answered

### Q2: Account Management Boundary

**Question:** Should user creation, role assignment, and permission management be included?

**Reason:** These concerns can expand the intent beyond one objective.

**Answer:** No. Account management and RBAC belong to a separate intent.

**Answered by:** user

**Status:** answered

### Q3: Session Security Details

**Question:** Which session lifetime, token format, password policy, and lockout rules should be used?

**Reason:** These are technical and security decisions that can affect implementation.

**Answer:** Defer to technical-track interview.

**Answered by:** user

**Status:** deferred

---

## 4. Confirmed Facts

- Authentication baseline is one requirement-track intent.
- MVP uses username/password login only.
- Protected frontend routes redirect unauthenticated users to `/login`.
- API endpoints must enforce authentication.
- Account management and RBAC are excluded from this intent.
- Session security details require technical-track clarification.

---

## 5. Remaining Unknowns

- Exact session expiry behavior.
- Required login audit fields.
- Whether password reset is required in MVP.

---

## 6. Outcome

**Result:** ready_for_intent

Create `docs/formulation/intents/i01-authentication-baseline.md` using `.adc/skills/generate/intent.md`. Technical session decisions should be handled separately.

---

## 7. Notes

This example shows an intent interview. The same template can also record requirement, non-functional requirement, design, or technical interviews by changing `meta.category`, `meta.track`, and the referenced artifacts.
