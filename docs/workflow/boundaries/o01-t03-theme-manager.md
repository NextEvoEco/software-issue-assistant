---
meta:
  type: boundary
  id: "o01-t03-theme-manager"
  target: "task"
  operation: "execution"
  requirements_baseline: "not_applicable"
  input_requirements_baseline: "not_applicable"
  output_requirements_baseline: "not_applicable"
  phase: "implementation"
  status: "draft"
  creation_method: "plan"
  author: human user
  generate: AI Model
  owner_role: "software-engineer"
  created: "2026-09-10"
  updated: "2026-09-10"
refs:
  objective: "docs/formulation/objectives/o01-frontend-style-conformance.md"
  artifact: "docs/workflow/tasks/o01/t03-theme-manager.md"
  interview: "docs/workflow/interviews/i06-o01-frontend-style-conformance.md"
  impact_report: "not_available"
  upstream:
    - "docs/specs/srs.md"
    - "docs/specs/cas.md"
    - "docs/specs/cis.md"
    - "docs/workflow/tasks/o01/t02-token-repository.md"
  source_artifacts: []
  primary: "docs/design/personal_settings.html"
  related:
    - "docs/workflow/tasks/o01/t02-token-repository.md"
relations:
  depends_on:
    - "docs/workflow/tasks/o01/t02-token-repository.md"
  supersedes: []
  superseded_by: null
  derived_from: []
  merged_from: []
trace_ids:
  expected:
    - "DC-STYLE-004"
    - "DC-STYLE-005"
---

# Boundary: o01-t03-theme-manager

> File name: `docs/workflow/boundaries/o01-t03-theme-manager.md`

## 1. Purpose

控制 o01 ThemeManager（t03）執行單元的範圍與產出。此任務實作 `initTheme()`（pre-React 同步執行，防止 FOCT）、`useTheme` React hook，以及 Personal Settings 畫面的主題切換 UI，確保 light/dark/system 三種主題模式正確運作。

## 2. Scope

### In Scope

* `initTheme()` 函式：在 React mount 前讀取 `localStorage["theme"]` 並設定 `data-theme` attribute（try-catch 降級至 system mode）
* `useTheme` React hook：監聽 `data-theme` 變更，提供 `setTheme(value)` 方法
* Personal Settings 主題切換 UI（三選項：Light / Dark / System）與 localStorage 寫入
* light ↔ dark 即時切換（純 CSS attribute 驅動，無頁面重整）
* system mode：`@media (prefers-color-scheme: dark)` 自動回應

### Out of Scope

* Token Repository CSS（屬 t02）
* LocaleManager / FontLoader（屬 t04）
* Bootstrap 序列中 initTheme 的插入位置（屬 t05，但 t03 實作函式本身）
* 元件視覺合規（屬 t06~t09）

## 3. Constraints

| Type         | Constraint                                                                              |
| ------------ | --------------------------------------------------------------------------------------- |
| localStorage | key: `"theme"`，values: `"light" \| "dark" \| "system"`，default: `"system"` on failure |
| FOCT         | `initTheme()` 必須在 React 首次 render 之前執行（CSS data-theme 已就位）                |
| try-catch    | localStorage 讀取必須有 try-catch，失敗時 fallback 至 system mode（CON-STORAGE-001）    |
| token 使用   | 切換 UI 元件的 CSS 使用 `var(--color-*)` token，不使用硬編碼色彩                        |

## 4. Inputs

| Artifact                             | Required use                                                   |
| ------------------------------------ | -------------------------------------------------------------- |
| Objective                            | 主題切換需求（localStorage 鍵值規格、三種模式、FOCT 防護）     |
| Token Repository（t02 輸出）         | `data-theme` attribute 與 `:root[data-theme]` token 覆寫已就位 |
| `docs/design/personal_settings.html` | Personal Settings 主題切換 UI 設計                             |
| `docs/specs/cas.md`                  | CAS-FE-CON-006（localStorage 鍵值規格）                        |

## 5. Expected Output

| Output                    | Path                                        | Trace IDs                  | Acceptance condition                                |
| ------------------------- | ------------------------------------------- | -------------------------- | --------------------------------------------------- |
| ThemeManager 模組         | `src/frontend/src/shared/theme/`            | DC-STYLE-004、DC-STYLE-005 | `initTheme()` pre-React 執行；localStorage 讀寫正確 |
| `useTheme` hook           | `src/frontend/src/shared/theme/useTheme.ts` | DC-STYLE-005               | 切換後即時生效                                      |
| Personal Settings 切換 UI | `src/frontend/src/` Personal Settings 元件  | DC-STYLE-004               | 三選項切換符合設計                                  |

## 6. Traceability Rules

* 保留 `refs.objective`（o01）。
* `initTheme()` 的 localStorage 鍵值規格必須與 CAS-FE-CON-006 完全一致。
* 不在 ThemeManager 中引入視覺 token 以外的功能（業務邏輯分離）。

### 6.1 Expected Trace IDs

* `DC-STYLE-004`（ThemeManager / initTheme）
* `DC-STYLE-005`（useTheme hook + Personal Settings 切換 UI）

## 7. Open Questions

| #   | Question                                                      | Owner             | Status              |
| --- | ------------------------------------------------------------- | ----------------- | ------------------- |
| 1   | initTheme 以 inline `<script>` 還是 Vite entry 的第一行實作？ | software-engineer | open（待 t01 決定） |
| 2   | Personal Settings 頁面是否已有骨架，t03 僅補充主題切換邏輯？  | software-engineer | open                |

## 8. Confirmation

**Confirmed by:** draft
**Confirmed at:** —

> Signature: draft - not confirmed

## 9. Change Control

此 Boundary 由 `/adc-plan task o01` 建立（creation_method: plan）。t03 依賴 t02（Token Repository）；t02 完成並確認後，t03 可平行於 t04 執行。
