---
meta:
  type: task
  id: "o01-t02-token-repository"
  title: "Token Repository Foundation — CSS Custom Property token 系統"
  track: "requirement"
  status: "completed"
  complexity: "M"
  estimated_duration: "1–2 days"
  source: "o01-task-plan"
  author: human user
  generate: AI Model
  created: "2026-09-10"
  updated: "2026-09-10"
  owner_role: "software-engineer"
refs:
  goal: "docs/formulation/goals/g01-frontend-style-conformance.md"
  objective: "docs/formulation/objectives/o01-frontend-style-conformance.md"
  requirements_baseline: "srs"
  specifications:
    - "docs/specs/srs.md"
    - "docs/specs/sds.md"
    - "docs/specs/cas.md"
    - "docs/specs/cis.md"
    - "docs/specs/css.md"
    - "docs/specs/sts.md"
  execution_boundary: "docs/workflow/boundaries/o01-t02-token-repository.md"
  evidence: "docs/workflow/evidence/o01-t02-token-repository.md"
  primary: "docs/design/components.html"
  related:
    - "docs/design/dark/_dark.css"
    - "docs/workflow/tasks/o01/t01-gap-analysis.md"
    - "docs/reports/gap/o01-gap-analysis.md"
relations:
  depends_on:
    - "docs/workflow/tasks/o01/t01-gap-analysis.md"
  supersedes: []
  superseded_by: null
---

# Task: Token Repository Foundation — CSS Custom Property token 系統

> This is an Implementation Task. Its Execution Task Boundary is at
> `docs/workflow/boundaries/o01-t02-token-repository.md`.

---

## 1. Purpose

在 `src/frontend/src/shared/styles/`（FL-FE-STYLE-001）建立 Token Repository CSS 檔案，定義所有 UI 設計語言的 CSS Custom Property，以 `docs/design/components.html` `:root` 為 light token 權威來源，以 `docs/design/dark/_dark.css` 為 dark token 權威來源（Nocturne DS）。本任務同時建立 DM Sans `@font-face`（same-origin Vite build output URL）並設置 PR-blocking grep 掃描（zero hex、zero logical property）以確保後續任務的合規性。完成後所有 token 已可透過 `var(--color-*)` 等全域 token 引用，其他模組（ThemeManager、元件 CSS）可開始使用。

---

## 2. Boundary

### In Scope

* 建立 `src/frontend/src/shared/styles/` 目錄與 token CSS 檔案（具體檔名依 t01 CSS 架構決策）
* `:root` light token 定義：19 個 `--color-*`、8 個 `--space-*`（0.7× density）、3 個 `--radius-*`、`--font-sans`，值與 `docs/design/components.html` `:root` 一致
* `:root[data-theme="dark"]` dark token 覆寫：19 個 `--color-*`，值與 `docs/design/dark/_dark.css` 一致
* `@media (prefers-color-scheme: dark)` + `:root:not([data-theme="light"])` system mode CSS 規則
* DM Sans `@font-face` 宣告（`src:` 指向 same-origin Vite build output URL `/assets/DM-Sans-*.woff2`）
* DM Sans woff2 檔案納入 Vite build（若尚未存在）
* 建立 CI/PR grep 掃描腳本或 npm script，執行 zero hex 與 zero logical property 掃描
* 更新全域 CSS import 使 token CSS 在應用入口可用

### Out of Scope

* ThemeManager（useTheme / initTheme）— 屬 t03
* LocaleManager / FontLoader — 屬 t04
* Bootstrap 初始化序列 — 屬 t05
* 元件 CSS 的 token 引用遷移 — 屬 t06～t09
* 畫面視覺合規 — 屬 t06～t09

---

## 3. Must / Must Not

### Must

* Token 值嚴格對齊 `docs/design/components.html` `:root`（light）與 `docs/design/dark/_dark.css`（dark）
* `:root` 定義 19 個 `--color-*` token（含 `--color-bg: #f4f1ec`、`--color-primary: #4a6fa5` 等）
* `:root[data-theme="dark"]` 覆寫同 19 個 `--color-*` token（含 `--color-bg: #161826`、`--color-primary: #9184d9` 等）
* DM Sans `@font-face` src 指向 same-origin URL，不得使用 Google Fonts CDN（CAS-FE-CON-005）
* PR-blocking grep 腳本可用且零 match：`grep -rE "#[0-9a-fA-F]{3,8}|rgba?\(|hsla?\(" frontend/src/`
* PR-blocking grep 腳本可用且零 match：`grep -rE "\b(padding|margin|border)-(left|right)\s*:" frontend/src/`

### Must Not

* Token CSS 中出現硬編碼 hex 值以外的設計 token（token 值本身是 hex，這是正確的）
* 在元件 CSS 中寫入任何 hex/rgb/hsl 色彩值（元件遷移屬後續任務）
* 修改或刪除現有元件的 CSS（僅新增 token 層）
* 元件 CSS 中出現 `padding-left/right`、`margin-left/right`、`border-left/right`

---

## 4. Inputs

| Artifact                                   | Source                                             |
| ------------------------------------------ | -------------------------------------------------- |
| Light token 參考值（`:root` 定義）         | `docs/design/components.html`                      |
| Dark token 參考值（Nocturne DS）           | `docs/design/dark/_dark.css`                       |
| CSS 架構選型決策                           | `docs/reports/gap/o01-gap-analysis.md`（t01 輸出） |
| DM Sans woff2 字型檔案（若未存在則需下載） | Vite build assets                                  |
| Vite 設定                                  | `src/frontend/vite.config.*`                       |

---

## 5. Outputs

| Artifact                    | Path                                                                     |
| --------------------------- | ------------------------------------------------------------------------ |
| Token Repository CSS        | `src/frontend/src/shared/styles/`（具體檔案依架構決策）                  |
| DM Sans woff2 bundle        | `src/frontend/src/assets/fonts/` 或 Vite asset 目錄                      |
| PR-blocking grep npm script | `src/frontend/package.json`（`scripts.lint:colors`、`scripts.lint:rtl`） |
| Token Repository 單元測試   | `src/frontend/src/shared/styles/__tests__/`                              |
| Execution Task Boundary     | `docs/workflow/boundaries/o01-t02-token-repository.md`                   |
| Evidence                    | `docs/workflow/evidence/o01-t02-token-repository.md`                     |

---

## 6. Acceptance Criteria

* [x] `src/frontend/src/shared/styles/` 存在且包含 token CSS 檔案
* [x] `:root` 包含全部 19 個 `--color-*` token，值與 `docs/design/components.html` 一致（STS-TC-UNIT-011）
* [x] `:root[data-theme="dark"]` 包含全部 19 個 `--color-*` dark 覆寫，`--color-bg: #161826`、`--color-primary: #9184d9`（STS-TC-UNIT-011）
* [x] 無 `data-theme` + `prefers-color-scheme: dark` → dark token 生效；`data-theme="light"` 時 light token 優先（STS-TC-UNIT-012）
* [x] DM Sans `@font-face` 定義存在，`src:` 為 same-origin URL（非 Google Fonts CDN）
* [x] `npm run lint:colors`（或等效）在當前 `frontend/src/` 零 match（STS-TC-INT-014）
* [x] `npm run lint:rtl`（或等效）在當前 `frontend/src/` 零 match（STS-TC-INT-015）
* [x] token CSS 正確 import，在 SPA 啟動後可透過瀏覽器 DevTools 驗證 `getComputedStyle` 取得 token 值

---

## 7. Test Plan

```bash
# STS-TC-UNIT-011：token 完整性驗證
npm run test:unit -- --grep "token completeness"

# STS-TC-UNIT-012：system mode dark token
npm run test:unit -- --grep "system mode"

# STS-TC-INT-014：hex 色彩 grep 掃描（PR-blocking）
npm run lint:colors
# 預期：零輸出

# STS-TC-INT-015：邏輯屬性 grep 掃描（PR-blocking）
npm run lint:rtl
# 預期：零輸出

# 手動驗證（DevTools）：
# 1. 開啟 SPA，DevTools Console 執行：
#    getComputedStyle(document.documentElement).getPropertyValue('--color-bg')
#    → 應回傳 light token 值
# 2. document.documentElement.setAttribute('data-theme', 'dark')
#    getComputedStyle(document.documentElement).getPropertyValue('--color-bg')
#    → 應回傳 '#161826'
```

---

## 8. Notes

- Token 值不得手動輸入；從 `docs/design/components.html` `:root` 和 `docs/design/dark/_dark.css` `:root` 直接提取，確保零錯字。
- CSS 架構選型（t01 決定）影響 token CSS 是否為單一全域 CSS 檔案或分層 import 根檔案；選型決定前請勿開始此任務。
- `--font-sans`、`--focus-ring` 等非色彩 token 只在 `:root` 定義，不在 dark 選擇器重複。
- `:root:not([data-theme="light"]) { @media (prefers-color-scheme: dark) { ... } }` 的 CSS 選擇器巢狀寫法需確認目標瀏覽器支援（若不支援需展開）。
- CAS-FE-ASSURE-001 的 grep 掃描在 t02 完成後即成為 PR gate；後續 t03～t09 的任何 PR 必須先通過此掃描。
