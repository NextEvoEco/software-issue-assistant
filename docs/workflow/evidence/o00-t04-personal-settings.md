---
meta:
  type: evidence
  id: 'o00-t04-personal-settings'
  title: 'Personal Settings and Preferences'
  track: 'requirement'
  status: 'completed'
  author: human user
  generate: AI Model
  owner_role: 'quality-engineer'
  executed_by: 'Cursor (Grok 4.6)'
  execution_date: '2026-08-28'
  execution_time: '16:26-16:38 (UTC+8), approx. 12m'
  created: '2026-08-28'
  updated: '2026-08-28'
refs:
  goal: 'docs/formulation/goals/g00-product-goals-roadmap.md'
  objective: 'docs/formulation/objectives/o00-software-issue-assistant-product-baseline.md'
  requirements_baseline: 'srs'
  task: 'docs/workflow/tasks/o00/t04-personal-settings.md'
  execution_boundary: 'docs/workflow/boundaries/o00-t04-personal-settings.md'
  specifications:
    - 'docs/specs/srs.md'
    - 'docs/specs/sds.md'
    - 'docs/specs/sts.md'
    - 'docs/specs/cas.md'
    - 'docs/specs/cis.md'
    - 'docs/specs/css.md'
  primary: 'docs/workflow/tasks/o00/t04-personal-settings.md'
  related:
    - 'docs/workflow/tasks/o00/plan.md'
    - 'docs/design/personal_settings.html'
    - 'docs/workflow/evidence/o00-t03-admin-accounts-smtp.md'
relations:
  supersedes: []
  superseded_by: null
---

# Evidence: Personal Settings and Preferences

---

## 1. Summary

T04 added a current-user-only personal settings page on the T01 theme/language scaffold:
display name, avatar upload (JPEG/PNG/WebP, 5 MB), nine locales including Arabic RTL, and
light/dark/system theme. Preferences persist on the server and in the existing localStorage
providers; after sign-in, `PreferenceHydrator` applies the server copy. The settings API has
no user-id path — ownership is the session identity, and the service still denies a foreign
`subject_id`. Dirty edits show an Unsaved changes pill; leaving via the rail opens Save /
Discard / Stay. Verification is 145 passing backend tests (16 skipped by design), 55 passing
frontend tests, and 8 passing Playwright specs covering `STS-TC-E2E-003`, with ruff, mypy
`strict`, ESLint, TypeScript `strict`, Prettier, and a production Vite build all clean.

---

## 2. Files Changed

### Backend

| File                                                   | Change Type | Description                                                  |
| ------------------------------------------------------ | ----------- | ------------------------------------------------------------ |
| `src/backend/app/domain/settings.py`                   | created     | Locales, themes, avatar validation (magic bytes + 5 MB).     |
| `src/backend/app/persistence/schema.py`                | modified    | `user_preferences` table.                                    |
| `src/backend/app/persistence/preference_repository.py` | created     | Upsert of locale, theme, avatar key.                         |
| `src/backend/app/services/personal_settings.py`        | created     | Read/save/avatar with ownership denial.                      |
| `src/backend/app/api/routes/settings.py`               | created     | `GET/PUT /api/settings`, `POST/GET /api/settings/avatar`.    |
| `src/backend/app/api/router.py`                        | modified    | Mounted settings router.                                     |
| `src/backend/app/api/dependencies.py`                  | modified    | Composition root for settings + file storage.                |
| `src/backend/tests/e2e_seed.py`                        | modified    | Clears preferences and audit events between Playwright runs. |

### Frontend

| File                                                      | Change Type | Description                                             |
| --------------------------------------------------------- | ----------- | ------------------------------------------------------- |
| `src/frontend/features/settings/PersonalSettingsPage.tsx` | created     | Screen per `personal_settings.html`.                    |
| `src/frontend/features/settings/settingsApi.ts`           | created     | Typed settings client.                                  |
| `src/frontend/features/settings/PreferenceHydrator.tsx`   | created     | Applies server locale/theme after sign-in.              |
| `src/frontend/shared/i18n/languageContext.ts`             | created     | Moved out of `app/` so features can call `useLanguage`. |
| `src/frontend/shared/theme/themeContext.ts`               | created     | Moved out of `app/` so features can call `useTheme`.    |
| `src/frontend/app/routes.tsx`                             | modified    | `/settings`.                                            |
| `src/frontend/app/layouts/navigationDestinations.ts`      | modified    | Settings rail entry.                                    |
| `src/frontend/app/layouts/AuthenticatedLayout.tsx`        | modified    | Mounts `PreferenceHydrator`.                            |
| `src/frontend/shared/api/client.ts`                       | modified    | `upload()` for multipart avatar.                        |
| `src/frontend/e2e/settings.spec.ts`                       | created     | `STS-TC-E2E-003`.                                       |

### Tests

| File                                                           | Change Type | Description                                         |
| -------------------------------------------------------------- | ----------- | --------------------------------------------------- |
| `src/backend/tests/test_personal_settings.py`                  | created     | `STS-TC-UNIT-003`.                                  |
| `src/backend/tests/test_settings_api.py`                       | created     | Current-user API and avatar upload.                 |
| `src/frontend/features/settings/PersonalSettingsPage.test.tsx` | created     | Dirty leave, RTL, theme, avatar size, save failure. |

---

## 3. Behavior Added

* An authenticated user opens Personal Settings and sees only their email, name, locale, and theme.
* Display name save shows success or an accessible failure callout.
* Avatar can be chosen or dropped; unsupported types and files over 5 MB are rejected with a stated error; upload progress is announced.
* All nine locales are selectable; Arabic sets `dir="rtl"` on the document; preference is stored server-side and in localStorage.
* Light / Dark / System apply immediately; System follows the OS; preference is stored the same way.
* Unsaved changes are visible; navigating away offers Save, Discard, and Stay.
* `GET`/`PUT /api/settings` never accept another user’s id. The service denies a mismatched subject with `ownership_denied`.

---

## 4. Test Results

### Acceptance Criteria Verification

| Criterion                                                                   | Result | Notes                                                              |
| --------------------------------------------------------------------------- | ------ | ------------------------------------------------------------------ |
| Authenticated user opens personal settings and sees only their data         | PASS   | API + page + Playwright email field.                               |
| Display name save has success/failure feedback                              | PASS   | Vitest success and failure callouts.                               |
| Avatar drag/select; reject type/size; show progress and result              | PASS   | Client size check; API rejects unsupported; progressbar on upload. |
| Nine languages; Arabic RTL; persist across sessions                         | PASS   | Language grid, `dir=rtl`, Playwright reload.                       |
| Light/dark/system; system follows OS; apply and persist                     | PASS   | Existing ThemeProvider tests + settings save/reload.               |
| Dirty state visible; leave offers save/discard/stay; save states accessible | PASS   | Unsaved pill, dialog, `role="alert"` on failure.                   |
| Cannot view/edit another user’s settings via UI or API                      | PASS   | No user-id in the API; service ownership tests.                    |

### STS Coverage

| Trace ID          | Implementing file                                            | Result |
| ----------------- | ------------------------------------------------------------ | ------ |
| `STS-TC-UNIT-003` | `test_personal_settings.py`, `PersonalSettingsPage.test.tsx` | PASS   |
| `STS-TC-E2E-003`  | `src/frontend/e2e/settings.spec.ts`                          | PASS   |

### Test Output

```
$ .venv/Scripts/python -m pytest
145 passed, 16 skipped in 15.70s

$ .venv/Scripts/python -m ruff check src
All checks passed!
$ .venv/Scripts/python -m mypy
Success: no issues found in 45 source files

$ npm test
 Test Files  13 passed (13)
      Tests  55 passed (55)

$ npx playwright test
  8 passed (16.8s)

$ npm run lint && npm run typecheck && npm run format:check && npm run build
(no errors; Vite production build succeeded)
```

### UI Design Verification

| Design Reference                     | State / Check                                                                                              | Result | Evidence / Notes                              |
| ------------------------------------ | ---------------------------------------------------------------------------------------------------------- | ------ | --------------------------------------------- |
| `docs/design/personal_settings.html` | Profile, email read-only, avatar dropzone 5 MB, theme segmented, nine languages, unsaved pill, save/cancel | PASS   | `PersonalSettingsPage.test.tsx`               |
| `docs/design/personal_settings.html` | Leave dialog: Save, Discard, Stay                                                                          | PASS   | Vitest + Playwright                           |
| `docs/design/ui-components.md`       | RTL via document `dir`, theme via `data-theme`                                                             | PASS   | Language/Theme providers + settings selectors |

No intentional design deviation was recorded.

---

## 5. Known Limitations

* **Avatar is not shown on other screens yet.** Only Personal Settings reads `/api/settings/avatar`. Files/Search can reuse the stored key later.
* **Leave interception covers in-app `<a>` clicks and `beforeunload`.** It is not a data-router `useBlocker`.
* **Playwright seed now deletes `user_preferences` and `audit_events`** so leftover audit rows do not trip strict-mode locators.

---

## 6. Next Suggested Task

**Next task:** `T05 file-upload-management` — File upload, Problem Trace extraction, and file management
(`docs/workflow/tasks/o00/t05-file-upload-management.md`).

**Context:** Settings APIs must stay current-user scoped (no user-id in the path). Theme and
language contexts live under `src/frontend/shared/` so feature modules can use them without
importing `@app`. Keep using `.venv\Scripts\python.exe`.
