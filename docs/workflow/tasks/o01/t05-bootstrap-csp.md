---
meta:
  type: task
  id: "o01-t05-bootstrap-csp"
  title: "Bootstrap 統合 + CSP — 四模組初始化順序 + font-src header"
  track: "requirement"
  status: "completed"
  complexity: "S"
  estimated_duration: "0.5–1 day"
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
  execution_boundary: "docs/workflow/boundaries/o01-t05-bootstrap-csp.md"
  evidence: "docs/workflow/evidence/o01-t05-bootstrap-csp.md"
  primary: "docs/formulation/objectives/o01-frontend-style-conformance.md"
  related:
    - "docs/workflow/tasks/o01/t02-token-repository.md"
    - "docs/workflow/tasks/o01/t03-theme-manager.md"
    - "docs/workflow/tasks/o01/t04-locale-font-loader.md"
relations:
  depends_on:
    - "docs/workflow/tasks/o01/t02-token-repository.md"
    - "docs/workflow/tasks/o01/t03-theme-manager.md"
    - "docs/workflow/tasks/o01/t04-locale-font-loader.md"
  supersedes: []
  superseded_by: null
---

# Task: Bootstrap 統合 + CSP — 四模組初始化順序 + font-src header

> This is an Implementation Task. Its Execution Task Boundary is at
> `docs/workflow/boundaries/o01-t05-bootstrap-csp.md`.

---

## 1. Purpose

將 t02/t03/t04 建立的四個樣式系統模組（Token Repository CSS、ThemeManager/initTheme、LocaleManager、FontLoader）以正確的初始化順序整合至 SPA 的啟動序列，確保首次渲染無主題閃爍（FOCT）、無 RTL layout 跳動，並設定 CSP `font-src` header 以允許 Noto Sans CJK 的 Google Fonts CDN 請求。完成後 STS-TC-INT-012（bootstrap 序列 integration）所描述的可觀察行為全部成立。

---

## 2. Boundary

### In Scope

* 驗證並固定 bootstrap 初始化順序：
  1. Token Repository CSS 在 React mount 前可用（`<head>` 中 CSS bundle）
  2. `initTheme()` 在 React root mount 之前完成（pre-React sync）
  3. React mount 後 `LocaleManager` 設定 dir
  4. FontLoader CJK CDN `<link>` 在 LocaleManager 通知後非同步注入
* 設定 CSP `font-src: 'self' https://fonts.googleapis.com https://fonts.gstatic.com`（HTTP header 或 `<meta http-equiv>`）
* 確認 Token CSS bundle 不因 Vite code splitting 而延遲載入（critical CSS 策略）
* 整合測試：對 STS-TC-INT-012 的完整 bootstrap 序列進行 integration 測試

### Out of Scope

* 個別模組的實作 — 屬 t02/t03/t04（已完成）
* 視覺合規（16 畫面）— 屬 t06/t07/t08
* 元件 CSS 的 RTL 遷移 — 屬 t06/t08

---

## 3. Must / Must Not

### Must

* React 首次渲染前：`data-theme` 已由 `initTheme()` 設定（或 system mode 下為空）
* React 首次渲染前：Token Repository CSS 的 `--color-bg` computed value 可用
* React 掛載後：`<html dir>` 已由 LocaleManager 設定
* FontLoader CJK link inject 發生在 LocaleManager init 之後
* CSP `font-src` 允許 `'self' https://fonts.googleapis.com https://fonts.gstatic.com`
* 整個 bootstrap 過程無例外拋出

### Must Not

* Token Repository CSS 晚於 React 首次 render 才出現（不可接受的 FOCT 風險）
* CSP 使用萬用字元（`font-src *`）— 必須精確列出 CAS-FE-INT-004 的 URL
* `initTheme()` 在 React mount 之後才執行

---

## 4. Inputs

| Artifact                               | Source                                                              |
| -------------------------------------- | ------------------------------------------------------------------- |
| Token Repository CSS（t02 輸出）       | `src/frontend/src/shared/styles/`                                   |
| initTheme + useTheme（t03 輸出）       | `src/frontend/src/shared/theme/`                                    |
| LocaleManager + FontLoader（t04 輸出） | `src/frontend/src/shared/locale/`、`src/frontend/src/shared/fonts/` |
| Vite 設定                              | `src/frontend/vite.config.*`                                        |
| FastAPI server（CSP header 設定位置）  | `src/backend/`                                                      |

---

## 5. Outputs

| Artifact                                       | Path                                                      |
| ---------------------------------------------- | --------------------------------------------------------- |
| Bootstrap 序列設定（Vite entry 或 index.html） | `src/frontend/index.html` 或 `src/frontend/src/main.ts`   |
| CSP font-src 設定                              | FastAPI response header 或 `index.html <meta http-equiv>` |
| Bootstrap integration 測試                     | `src/frontend/src/__tests__/bootstrap.test.ts`            |
| Execution Task Boundary                        | `docs/workflow/boundaries/o01-t05-bootstrap-csp.md`       |
| Evidence                                       | `docs/workflow/evidence/o01-t05-bootstrap-csp.md`         |

---

## 6. Acceptance Criteria

* [x] React 首次渲染前：`data-theme="dark"` 存在於 `<html>`（若 localStorage["theme"] === "dark"）（STS-TC-INT-012）
* [x] React 首次渲染前：`getComputedStyle(document.documentElement).getPropertyValue("--color-bg")` 有值（STS-TC-INT-012）
* [x] React 掛載後：`<html dir="ltr">` 或 `dir="rtl"` 已設定（STS-TC-INT-012）
* [x] FontLoader CJK link inject 發生在 LocaleManager init 之後（STS-TC-INT-012）
* [x] 整個序列無例外拋出（STS-TC-INT-012）
* [x] CSP `font-src` 包含 `'self' https://fonts.googleapis.com https://fonts.gstatic.com`，DevTools console 無字型 CSP 阻擋錯誤（NFR-CSP-001、STS-TC-E2E-013）
* [x] Token CSS bundle 在 `<head>` 中早於 React root `<script>` 出現（無 FOCT）

---

## 7. Test Plan

```bash
# STS-TC-INT-012：bootstrap 序列 integration 測試
npm run test:unit -- --grep "bootstrap"

# CSP 手動驗證：
# 1. 開啟 SPA，DevTools Network → 確認 fonts.googleapis.com 請求 200
# 2. DevTools Console → 無 CSP Refused 字型錯誤
# 3. DevTools Application → Headers → 確認 Content-Security-Policy 包含 font-src
# 4. 切換至 zh-TW → Noto Sans TC CDN link 注入，無 CSP 錯誤

# 無 FOCT 驗證：
# 1. 清除 localStorage，設定 localStorage["theme"] = "dark"
# 2. 強制重整頁面（Ctrl+Shift+R）
# 3. 觀察頁面從暗色直接渲染（無白色閃爍）
# 4. Performance 面板 → 首次渲染前 data-theme="dark" 在 DOM 中
```

---

## 8. Notes

- CSP header 的設定位置：若 FastAPI 已有 middleware 設定 security headers，在該 middleware 新增 `font-src` 最一致；否則考慮 `<meta http-equiv="Content-Security-Policy">` 作為 interim solution。
- Vite 的 code splitting 預設可能將 Token CSS 延遲載入；需確認 Token CSS 被設為 critical（`<link rel="stylesheet">` 而非 `<link rel="preload">`）。
- `initTheme` 的位置（inline script vs. Vite entry）影響 FOCT 保護的有效性；若使用 Vite entry，需確保 Token CSS 在 Vite entry script 之前由 `<link>` 載入（HTML 順序）。
