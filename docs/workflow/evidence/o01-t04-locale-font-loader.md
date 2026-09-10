---
meta:
  type: evidence
  id: "o01-t04-locale-font-loader"
  title: "LocaleManager + FontLoader — dir 控制 + CJK CDN inject"
  track: "requirement"
  status: "completed"
  author: human user
  generate: AI Model
  owner_role: "quality-engineer"
  executed_by: "Cursor Grok 4.6"
  execution_date: "2026-09-10"
  execution_time: "2026-09-10 ~14:41-14:48 +08:00"
  created: "2026-09-10"
  updated: "2026-09-10"
refs:
  goal: "docs/formulation/goals/g01-frontend-style-conformance.md"
  objective: "docs/formulation/objectives/o01-frontend-style-conformance.md"
  requirements_baseline: "srs"
  task: "docs/workflow/tasks/o01/t04-locale-font-loader.md"
  execution_boundary: "docs/workflow/boundaries/o01-t04-locale-font-loader.md"
  specifications:
    - "docs/specs/srs.md"
    - "docs/specs/sds.md"
    - "docs/specs/sts.md"
    - "docs/specs/cas.md"
    - "docs/specs/cis.md"
    - "docs/specs/css.md"
  primary: "docs/design/ar/login.html"
  related:
    - "docs/workflow/evidence/o01-t03-theme-manager.md"
    - "docs/workflow/evidence/o01-t02-token-repository.md"
    - "src/frontend/src/shared/locale/LocaleManager.ts"
    - "src/frontend/src/shared/fonts/FontLoader.ts"
relations:
  supersedes: []
  superseded_by: null
---

# Evidence: LocaleManager + FontLoader — dir 控制 + CJK CDN inject

---

## 1. Summary

Implemented LocaleManager at `src/frontend/src/shared/locale/` and FontLoader at `src/frontend/src/shared/fonts/`. LocaleManager is a module singleton (`LocaleManager.init`) with a nine-locale `{ dir, needsCJK, cjkScript? }` map. `ar` sets `dir="rtl"`; the other eight locales set `dir="ltr"`. CJK locales (`zh-TW` / `zh-CN` / `ja` / `ko`) notify `loadCJKFont()`, which injects one Google Fonts stylesheet per script (`Noto+Sans+{TC|SC|JP|KR}:wght@400;500;700&display=swap`) and is idempotent on repeat. Inline `dir` assignment was removed from `providers.tsx`; `lang` and `sia.locale` stay there. Existing app BCP-47 ids (`en-US`, `ja-JP`, …) resolve through aliases. The t04 Boundary remains `draft`; execution used `/adc-execution task o01/t04`.

---

## 2. Files Changed

| File                                                            | Change Type | Description                                                                 |
| --------------------------------------------------------------- | ----------- | --------------------------------------------------------------------------- |
| `src/frontend/src/shared/locale/LocaleManager.ts`               | created     | Nine-locale map, aliases, `LocaleManager.init` / `initLocale`               |
| `src/frontend/src/shared/fonts/FontLoader.ts`                   | created     | Nine-locale CDN map, idempotent `loadCJKFont`                               |
| `src/frontend/src/shared/locale/__tests__/LocaleManager.test.ts` | created    | STS-TC-UNIT-013                                                             |
| `src/frontend/src/shared/fonts/__tests__/loadCJKFont.test.ts`   | created     | STS-TC-UNIT-014                                                             |
| `src/frontend/src/app/providers.tsx`                            | modified    | `dir` via `LocaleManager.init`; `lang` / `sia.locale` unchanged             |
| `src/frontend/src/app/__tests__/shell.test.tsx`                 | modified    | CJK link assertions; reset `dir` and injected stylesheets                   |
| `docs/workflow/tasks/o01/t04-locale-font-loader.md`             | modified    | status completed; AC checked                                                |
| `.adc/status.md`                                                | modified    | Runtime state                                                               |
| `.adc/memory.md`                                                | modified    | Locale / CJK inject contract                                                |
| `docs/workflow/evidence/o01-t04-locale-font-loader.md`          | created     | This evidence                                                               |

---

## 3. Behavior Added

* `<html dir>` is owned by LocaleManager, not an inline `ar` ternary in `providers.tsx`.
* Switching to `zh-TW` / `zh-CN` / `ja` / `ko` injects the matching Noto Sans CDN `<link>`.
* Repeating the same CJK locale does not add a second `<link>`.
* `en` / `es` / `fr` / `ru` / `ar` do not inject Noto Sans.
* App locale ids such as `en-US` and `ja-JP` still work for dir / CJK inject via aliases.

---

## 4. Test Results

### Acceptance Criteria Verification

| Criterion                                                         | Result | Notes                                              |
| ----------------------------------------------------------------- | ------ | -------------------------------------------------- |
| UNIT-013 `ar` → `dir="rtl"`, no CJK notify                        | PASS   | `LocaleManager.test.ts`                            |
| UNIT-013 zh-TW/zh-CN/ja/ko → `dir="ltr"` + FontLoader notified    | PASS   | `loadCJKFont` mock called with style locale id     |
| UNIT-013 en/es/fr/ru → `dir="ltr"`, no CJK notify                 | PASS   |                                                    |
| UNIT-014 `loadCJKFont("zh-TW")` twice → one Noto Sans TC link     | PASS   | `loadCJKFont.test.ts`                              |
| UNIT-014 `loadCJKFont("ja")` → Noto Sans JP link                  | PASS   |                                                    |
| UNIT-014 non-CJK call injects no `<link>`                         | PASS   | en/es/fr/ru/ar                                     |
| UNIT-014 injected href contains `fonts.googleapis.com`            | PASS   | also `display=swap` and `Noto+Sans+{TC\|SC\|JP\|KR}` |
| CAS-FE-ASSURE-001 grep stray zero                                 | PASS   | `lint:colors` / `lint:rtl` same t02 exceptions     |

### Test Output

```
> vitest run -t LocaleManager
 Test Files  1 passed | 21 skipped (22)
      Tests  6 passed | 65 skipped (71)

> vitest run -t loadCJKFont
 Test Files  1 passed | 21 skipped (22)
      Tests  5 passed | 66 skipped (71)

> vitest run
 Test Files  22 passed (22)
      Tests  71 passed (71)

> npm run lint:colors
token-definition literals (allowed): 60
legacy app/styles.css literals (allowed until t06): 97
stray literals: 0

> npm run lint:rtl
legacy app/styles.css physical properties (allowed until t06/t08): 2
stray physical properties: 0
```

### UI Design Verification

| Design Reference            | State / Check                                      | Result | Evidence / Notes                                                                 |
| --------------------------- | -------------------------------------------------- | ------ | -------------------------------------------------------------------------------- |
| `docs/design/ar/login.html` | `<html lang="ar" dir="rtl">` contract              | PASS   | LocaleManager sets `dir="rtl"` for `ar`; shell test covers language select → RTL |
| `docs/design/ar/login.html` | Visual RTL of login chrome / logical CSS           | SKIP   | Out of scope (t08); t04 only sets `dir`                                          |
| Live SPA CJK `<link>`       | DevTools after zh-TW switch                        | SKIP   | Covered by shell + unit tests; live browser pass not run this session            |

---

## 5. Known Limitations

* LocaleManager is a module singleton (`LocaleManager.init`), not a class. Open Boundary Q1 closed in implementation, not in the Boundary file.
* Style locale ids are `en` / `ja` / `ko` / `es` / `fr` (plus `zh-TW`, `zh-CN`, `ar`, `ru`). Stored i18n ids remain `en-US` / `ja-JP` / `ko-KR` / `es-ES` / `fr-FR` via aliases.
* CIS mentions `de`; this task follows SRS/o01 and uses `ru`.
* `LocaleManager.init` is not called from `main.tsx`. First `dir` / CJK inject still happens in the existing React `useEffect` after mount. t05 owns bootstrap order and CSP `font-src`.
* CJK `<link>` elements are not removed when leaving a CJK locale.
* Arabic / Cyrillic system font-family extras are deferred to t09 (Boundary Q2).
* Execution Task Boundary still `draft`.
* RTL component CSS still uses two physical properties in `app/styles.css` (t06/t08).

---

## 6. Next Suggested Task

**Next task:** `o01-t05-bootstrap-csp` — Bootstrap 統合 + CSP
**Context:** Token CSS, `initTheme()`, LocaleManager, and FontLoader exist. Do not reintroduce `dir` or theme logic in `providers.tsx`. t05 should order `initTheme` before React mount, LocaleManager after mount, and add CSP `font-src` for `fonts.googleapis.com` / `fonts.gstatic.com`. Do not migrate `app/styles.css` hex or physical properties.
