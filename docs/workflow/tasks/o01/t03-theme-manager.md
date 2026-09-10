---
meta:
  type: task
  id: "o01-t03-theme-manager"
  title: "ThemeManager — initTheme + useTheme + theme toggle E2E"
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
  execution_boundary: "docs/workflow/boundaries/o01-t03-theme-manager.md"
  evidence: "docs/workflow/evidence/o01-t03-theme-manager.md"
  primary: "docs/design/personal_settings.html"
  related:
    - "docs/design/dark/personal_settings.html"
    - "docs/workflow/tasks/o01/t02-token-repository.md"
relations:
  depends_on:
    - "docs/workflow/tasks/o01/t02-token-repository.md"
  supersedes: []
  superseded_by: null
---

# Task: ThemeManager — initTheme + useTheme + theme toggle E2E

> This is an Implementation Task. Its Execution Task Boundary is at
> `docs/workflow/boundaries/o01-t03-theme-manager.md`.

---

## 1. Purpose

建立 ThemeManager 的兩個元件：（1）`initTheme()` — 在 React root mount 之前同步讀取 `localStorage["theme"]` 並設定 `document.documentElement.data-theme`，以消除首次渲染的主題閃爍（FOCT）；（2）`useTheme` React custom hook — 管理 light / dark / system 三種模式的切換、localStorage 持久化與 `window.matchMedia` 系統偏好監聽。完成後使用者可在 Personal Settings 的 Theme segmented control（`docs/design/personal_settings.html`）切換主題，重整後主題持續，系統模式跟隨 OS 偏好。

---

## 2. Boundary

### In Scope

* `src/frontend/src/shared/theme/initTheme.ts`（或等效位置，依 t01 initTheme 位置決策）
* `src/frontend/src/shared/theme/useTheme.ts`（CL-STYLE-001）
* `initTheme()` 在 React mount 前的執行位置（index.html inline script 或 Vite entry 頂部）
* Personal Settings 的 Theme segmented control 連接至 `useTheme`（light / dark / system 三個按鈕）
* `localStorage["theme"]` 讀取（try-catch）/ 寫入（try-catch）
* `window.matchMedia("(prefers-color-scheme: dark)")` listener（system mode）
* `document.documentElement.setAttribute("data-theme", ...)` 或 `removeAttribute`（system mode）

### Out of Scope

* CSS token 定義 — 屬 t02（token CSS 已存在）
* LocaleManager / FontLoader — 屬 t04
* Bootstrap 整合序列驗證 — 屬 t05
* 其他 16 個畫面的視覺合規 — 屬 t06/t07
* server-side persistence / API — 不在 o01 範圍

---

## 3. Must / Must Not

### Must

* `initTheme()` 在 React mount 之前完成 data-theme 設定，無例外拋出（含 localStorage 不可用情境）
* localStorage 鍵為 `"theme"`，值為 `"light" | "dark" | "system"` 三種之一
* localStorage 讀取/寫入均有 try-catch；失敗時降級為 `"system"` 模式
* `"system"` 模式：移除 `data-theme` attribute，由 CSS `@media (prefers-color-scheme: dark)` 接管，`useTheme` 不以 JS 輪詢
* `"light"` → `data-theme="light"`；`"dark"` → `data-theme="dark"`；`"system"` → 無 `data-theme`
* Personal Settings Theme control 正確使用 `useTheme` hook 並顯示當前主題狀態

### Must Not

* 在 system mode 下以 JS 輪詢或手動更新 `data-theme`（純 CSS media query 驅動）
* 將 `data-theme` 設在 `<body>` 或任何元素以外的 `<html>` 上（CAS-FE-CON-004）
* 在 `useTheme` 中直接管理 CSS token 值（token 由 CSS 定義，hook 只控制 attribute）

---

## 4. Inputs

| Artifact                        | Source                                             |
| ------------------------------- | -------------------------------------------------- |
| Token Repository CSS（已建立）  | `src/frontend/src/shared/styles/`（t02 輸出）      |
| Personal Settings 設計頁面      | `docs/design/personal_settings.html`               |
| Personal Settings dark 設計頁面 | `docs/design/dark/personal_settings.html`          |
| initTheme 位置決策              | `docs/reports/gap/o01-gap-analysis.md`（t01 輸出） |

---

## 5. Outputs

| Artifact                             | Path                                                                    |
| ------------------------------------ | ----------------------------------------------------------------------- |
| initTheme 函式                       | `src/frontend/src/shared/theme/initTheme.ts`（或 index.html / main.ts） |
| useTheme hook                        | `src/frontend/src/shared/theme/useTheme.ts`                             |
| Personal Settings Theme control 更新 | 對應 React 元件檔案                                                     |
| ThemeManager 單元測試                | `src/frontend/src/shared/theme/__tests__/`                              |
| ThemeManager integration 測試        | `src/frontend/src/shared/theme/__tests__/`                              |
| Execution Task Boundary              | `docs/workflow/boundaries/o01-t03-theme-manager.md`                     |
| Evidence                             | `docs/workflow/evidence/o01-t03-theme-manager.md`                       |

---

## 6. Acceptance Criteria

* [x] `localStorage["theme"] === "light"` → `data-theme="light"` 設定（STS-TC-UNIT-010）
* [x] `localStorage["theme"] === "dark"` → `data-theme="dark"` 設定（STS-TC-UNIT-010）
* [x] `localStorage["theme"] === "system"` 或 null 或例外 → 無 `data-theme` attribute（STS-TC-UNIT-010）
* [x] useTheme `"light"` → `data-theme="light"` + `localStorage["theme"] === "light"`（STS-TC-INT-013）
* [x] useTheme `"dark"` → `data-theme="dark"` + `localStorage["theme"] === "dark"`（STS-TC-INT-013）
* [x] useTheme `"system"` → 無 `data-theme` + `localStorage["theme"] === "system"`（STS-TC-INT-013）
* [x] localStorage 例外 → 無例外拋出、hook 靜默降級（STS-TC-INT-013）
* [x] Personal Settings Theme control 切換（Light→Dark→System）全頁面即時反映（STS-TC-E2E-009）
* [x] 重整頁面後主題持續（重整後 dark → 仍 dark）（STS-TC-E2E-009）
* [x] System 模式 + OS 深色偏好 → dark token 套用（STS-TC-E2E-009）
* [x] 整個切換過程無 FOIT / FOCT（STS-TC-E2E-009）
* [x] grep 掃描零 match（CAS-FE-ASSURE-001，由 t02 npm script 驗證）

---

## 7. Test Plan

```bash
# STS-TC-UNIT-010：initTheme 單元測試
npm run test:unit -- --grep "initTheme"

# STS-TC-INT-013：useTheme hook integration 測試
npm run test:unit -- --grep "useTheme"

# STS-TC-E2E-009：theme toggle + 持久化 E2E（手動）
# 1. 進入 Personal Settings
# 2. 選擇 Dark → 全頁即時切換，觀察 <html data-theme="dark">
# 3. 重整 → Dark 主題保持
# 4. localStorage.getItem("theme") === "dark"
# 5. 選擇 System，模擬 OS 深色偏好（DevTools Rendering 面板）→ dark token 套用
# 6. 觀察無閃爍（FOIT / FOCT）

# PR-blocking grep（由 t02 建立）
npm run lint:colors && npm run lint:rtl
```

---

## 8. Notes

- `initTheme` 的所屬位置（`index.html` inline script vs. Vite entry 頂部）由 t01 決策決定；若放在 Vite entry，需確認 Token Repository CSS 在 entry 執行前已載入（build 設定）。
- `useTheme` 在 `"system"` mode 下應訂閱 `matchMedia.addEventListener("change", ...)` 並在 cleanup 時移除 listener（避免 memory leak）。
- 若 Personal Settings 已有舊的 theme toggle 邏輯，本任務需將其遷移至 `useTheme`，不得保留雙重邏輯。
