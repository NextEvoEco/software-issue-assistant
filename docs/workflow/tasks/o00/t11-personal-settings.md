---
meta:
  type: task
  id: "o00-t11-personal-settings"
  title: "Personal settings"
  track: "requirement"
  status: "completed"
  complexity: "M"
  estimated_duration: "2-3 days"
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
  execution_boundary: "docs/workflow/boundaries/o00-t11-personal-settings.md"
  evidence: "docs/workflow/evidence/o00-t11-personal-settings.md"
  primary: "docs/workflow/tasks/o00/plan.md"
  related:
    - "docs/design/personal_settings.html"
relations:
  depends_on:
    - "docs/workflow/tasks/o00/t03-frontend-app-shell.md"
    - "docs/workflow/tasks/o00/t04-user-login-session.md"
  supersedes: []
  superseded_by: null
---

# Task: Personal settings

> Implementation Task. Its Execution Task Boundary is separate from all specification Boundaries.

---

## 1. Purpose

After this task, authenticated users manage their own profile and preferences — display name,
avatar, interface language, appearance theme — with unsaved-change handling and strict
current-user privacy (SDS-CMP-004), persisted and applied via the shell (t03).

---

## 2. Boundary

### In Scope

* Personal settings page showing current user's profile/preferences (FR-SETTINGS-001).
* Display name edit/save; avatar upload with format/size validation (FR-SETTINGS-002/003).
* Language + theme preference persistence (FR-SETTINGS-004/005).
* Unsaved/saving/success/failure/cancel states (FR-SETTINGS-006).
* Current-user-only read/write enforcement (FR-SETTINGS-007).

### Out of Scope

* Runtime language/theme application (t03) and authorization primitive (t05) — consumed here.

---

## 3. Must / Must Not

### Must

* Enforce current-user ownership on backend (FR-SETTINGS-007, NFR-SEC-001).
* Match `personal_settings.html`.

### Must Not

* Allow reading/editing another user's settings.

## 4. Inputs

| Artifact | Source |
| -------- | ------ |
| Settings component | docs/specs/sds.md (SDS-CMP-004) |
| Settings requirements | docs/specs/srs.md (FR-SETTINGS-001..007) |
| Personal settings screen | docs/design/personal_settings.html |

## 5. Outputs

| Artifact | Path |
| -------- | ---- |
| Settings backend | src/backend/settings/ |
| Settings UI | src/frontend/src/features/settings/ |
| Test code | src/backend/tests/test_personal_settings.py |
| Execution Task Boundary | docs/workflow/boundaries/o00-t11-personal-settings.md |
| Evidence | docs/workflow/evidence/o00-t11-personal-settings.md |

## 6. Acceptance Criteria

* [x] Users open settings showing only their own data.
* [x] Display name edits save with success/failure feedback; avatar validates format/size.
* [x] Language (9 locales, Arabic RTL) and theme persist across sessions.
* [x] Unsaved-change/saving/success/failure/cancel states behave per design.
* [x] Users cannot view/edit others' settings; screen matches `personal_settings.html`.

## 7. Test Plan

```
cd src/backend && pytest tests/test_personal_settings.py
cd src/frontend && npm test -- features/settings
```

## 8. Notes

Consumes shell i18n/theme providers (t03) and ownership enforcement (t05).
