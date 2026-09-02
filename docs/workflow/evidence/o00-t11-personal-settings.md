---
meta:
  type: evidence
  id: "o00-t11-personal-settings"
  title: "Personal settings"
  track: "requirement"
  status: "completed"
  author: human user
  generate: AI Model
  owner_role: "quality-engineer"
  executed_by: "Codex"
  execution_date: "2026-09-02"
  execution_time: "2026-09-02 14:00-14:15 +08:00"
  created: "2026-09-02"
  updated: "2026-09-02"
refs:
  goal: "docs/formulation/goals/g00-product-goals-roadmap.md"
  objective: "docs/formulation/objectives/o00-software-issue-assistant-product-baseline.md"
  requirements_baseline: "srs"
  task: "docs/workflow/tasks/o00/t11-personal-settings.md"
  execution_boundary: "docs/workflow/boundaries/o00-t11-personal-settings.md"
  specifications:
    - "docs/specs/srs.md"
    - "docs/specs/sds.md"
    - "docs/specs/cas.md"
    - "docs/specs/cis.md"
    - "docs/specs/css.md"
    - "docs/specs/sts.md"
  primary: "docs/workflow/tasks/o00/plan.md"
  related:
    - "docs/design/personal_settings.html"
relations:
  supersedes: []
  superseded_by: null
---

# Evidence: Personal settings

---

## 1. Summary

Implemented and verified `t11` personal settings. Backend code now provides current-user-only
settings read/update routes with persisted display name, language, theme, and avatar metadata
validation. Frontend code now renders the personal settings screen with profile editing, avatar
validation, nine language choices, theme selection, local persistence, and visible unsaved, saving,
success, failure, and cancel states aligned to `docs/design/personal_settings.html`.

---

## 2. Files Changed

| File                                                            | Change Type | Description                                                   |
| --------------------------------------------------------------- | ----------- | ------------------------------------------------------------- |
| `src/backend/settings/__init__.py`                              | created     | Settings module exports.                                      |
| `src/backend/settings/models.py`                                | created     | Settings, avatar, locale, theme, and validation constants.    |
| `src/backend/settings/service.py`                               | created     | Current-user-only settings persistence and validation.        |
| `src/backend/settings/router.py`                                | created     | `/api/settings/me` read/update routes.                        |
| `src/backend/app/main.py`                                       | modified    | Mounted personal settings service and router.                 |
| `src/backend/pyproject.toml`                                    | modified    | Included settings package in package discovery.               |
| `src/backend/tests/test_personal_settings.py`                   | created     | Backend settings ownership and validation tests.              |
| `src/frontend/src/features/settings/PersonalSettingsScreen.tsx` | created     | Personal settings UI and state handling.                      |
| `src/frontend/src/features/settings/__tests__/settings.test.tsx` | created     | Frontend personal settings tests.                             |
| `src/frontend/src/app/providers.tsx`                            | modified    | Persisted locale and theme through `localStorage`.            |
| `src/frontend/src/app/AppShell.tsx`                             | modified    | Mounted settings screen for authenticated users.              |
| `src/frontend/src/app/styles.css`                               | modified    | Added settings screen, avatar, language, and segmented styles. |
| `docs/workflow/tasks/o00/t11-personal-settings.md`              | modified    | Marked task and acceptance criteria completed.                |

---

## 3. Behavior Added

* Authenticated users can open settings and see only their own profile data.
* Users can edit display name and save or cancel changes.
* Avatar selection validates PNG, JPG, and WebP formats with a 5 MB maximum size.
* Users can choose one of nine supported languages, including Arabic RTL.
* Users can choose light, dark, or system theme.
* Locale and theme persist across frontend sessions through `localStorage`.
* Backend settings reads and writes enforce current-user ownership.

---

## 4. Test Results

### Acceptance Criteria Verification

| Criterion                                                            | Result | Notes                                                                     |
| -------------------------------------------------------------------- | ------ | ------------------------------------------------------------------------- |
| Users open settings showing only their own data.                     | PASS   | Backend and frontend tests verify current user profile display.           |
| Display name edits save with success/failure feedback; avatar validates format/size. | PASS | Frontend covers save, failure, cancel, and avatar errors; backend validates payloads. |
| Language (9 locales, Arabic RTL) and theme persist across sessions.  | PASS   | Frontend test verifies nine radios, persisted `zh-TW`, and dark theme.    |
| Unsaved-change/saving/success/failure/cancel states behave per design. | PASS | Frontend test verifies unsaved, saving, success, failure, and cancel states. |
| Users cannot view/edit others' settings; screen matches `personal_settings.html`. | PASS | Backend ownership route denies other users; UI follows profile/theme/language layout. |

### Test Output

```text
cd src/backend && pytest tests/test_personal_settings.py
2 passed

cd src/frontend && npm test -- features/settings
3 passed

cd src/backend && pytest
25 passed

cd src/frontend && npm test
13 passed

cd src/frontend && npm run build
passed
```

### UI Design Verification

| Design Reference                       | State / Check                         | Result | Evidence / Notes                                                   |
| -------------------------------------- | ------------------------------------- | ------ | ------------------------------------------------------------------ |
| `docs/design/personal_settings.html`   | Profile, email, avatar upload area    | PASS   | Screen renders profile fields, initials avatar, upload validation. |
| `docs/design/personal_settings.html`   | Theme segmented control               | PASS   | Light, Dark, and System options render and persist after save.     |
| `docs/design/personal_settings.html`   | Language grid with nine locales       | PASS   | Nine radio-style language options render, including Arabic RTL.    |
| `docs/design/personal_settings.html`   | Save, failure, cancel, unsaved states | PASS   | Frontend tests cover state labels and feedback callouts.           |

---

## 5. Known Limitations

* Runtime translation of all UI copy remains outside this task; this task persists the selected
  language and updates document language/direction state.
* Avatar upload currently stores validated metadata only; binary file storage is owned by later file
  handling tasks.

---

## 6. Next Suggested Task

**Next task:** `S05` from `docs/workflow/tasks/o00/plan.md`
**Context:** `t11` consumes the authorization primitive from `t05`; later accessibility and
presentation work can rely on persisted language/theme preferences.
