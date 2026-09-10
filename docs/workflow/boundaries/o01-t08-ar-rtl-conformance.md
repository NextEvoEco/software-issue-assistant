---
meta:
  type: boundary
  id: "o01-t08-ar-rtl-conformance"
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
  artifact: "docs/workflow/tasks/o01/t08-ar-rtl-conformance.md"
  interview: "docs/workflow/interviews/i06-o01-frontend-style-conformance.md"
  impact_report: "not_available"
  upstream:
    - "docs/specs/srs.md"
    - "docs/specs/cas.md"
    - "docs/specs/sts.md"
    - "docs/workflow/tasks/o01/t04-locale-font-loader.md"
    - "docs/workflow/tasks/o01/t06-light-theme-conformance.md"
    - "docs/workflow/tasks/o01/t07-dark-theme-conformance.md"
  source_artifacts: []
  primary: "docs/design/ar/"
  related:
    - "docs/design/dark/ar/"
    - "docs/workflow/tasks/o01/t04-locale-font-loader.md"
    - "docs/workflow/tasks/o01/t06-light-theme-conformance.md"
    - "docs/workflow/tasks/o01/t07-dark-theme-conformance.md"
relations:
  depends_on:
    - "docs/workflow/tasks/o01/t04-locale-font-loader.md"
    - "docs/workflow/tasks/o01/t06-light-theme-conformance.md"
    - "docs/workflow/tasks/o01/t07-dark-theme-conformance.md"
  supersedes: []
  superseded_by: null
  derived_from: []
  merged_from: []
trace_ids:
  expected: []
---

# Boundary: o01-t08-ar-rtl-conformance

> File name: `docs/workflow/boundaries/o01-t08-ar-rtl-conformance.md`

## 1. Purpose

控制 o01 ar RTL 16 畫面視覺合規（t08）執行單元的範圍與產出。此任務確保切換至 `ar` 語系後，`<html dir="rtl">` 正確設定，16 個畫面在 light + dark 兩主題下版面配置與 `docs/design/ar/` 和 `docs/design/dark/ar/` 設計頁面一致，RTL 行為完全依賴 CSS 邏輯屬性自動生效。

## 2. Scope

### In Scope

* 確認 t04 LocaleManager 對 ar 語系正確設定 `dir="rtl"`
* ar 語系 16 畫面在 light theme 下對照 `docs/design/ar/*.html` 目視驗證（版面鏡像）
* ar 語系 16 畫面在 dark theme 下對照 `docs/design/dark/ar/*.html` 目視驗證
* 修正任何元件中殘留的物理方向屬性（`padding-left/right` 等）
* 切換回 en 後確認 `dir="ltr"` 恢復
* `npm run lint:rtl` 零 match，`npm run lint:colors` 零 match

### Out of Scope

* ar 語系阿拉伯文字型（屬 t09 — 系統字型 fallback）
* 非 ar 語系的 RTL 測試（只有 ar 使用 RTL）
* `docs/design/ar/` 設計頁面的任何修改（唯讀）

## 3. Constraints

| Type       | Constraint                                                                            |
| ---------- | ------------------------------------------------------------------------------------- |
| RTL 策略   | RTL layout 由 `dir="rtl"` + CSS 邏輯屬性自動產生，禁止新增 `[dir="rtl"]` CSS 覆寫規則 |
| 零物理屬性 | `npm run lint:rtl` 零 match（CON-LOGIC-001）                                          |
| dir 語意   | 只有 ar 語系為 `dir="rtl"`，切換回非 ar 後恢復 `dir="ltr"`（CAS-FE-CON-002）          |

## 4. Inputs

| Artifact                       | Required use                                                 |
| ------------------------------ | ------------------------------------------------------------ |
| Objective                      | ar RTL 規格（dir="rtl" 設定、CSS 邏輯屬性要求、16 畫面驗收） |
| LocaleManager（t04 輸出）      | `LocaleManager.init("ar")` 設定 `dir="rtl"`                  |
| Light 合規元件 CSS（t06 輸出） | 元件 CSS 已使用 CSS 邏輯屬性（驗證是否完整）                 |
| Dark 合規元件 CSS（t07 輸出）  | Dark mode 下 RTL 也正確                                      |
| `docs/design/ar/`              | ar 語系 light 版面設計參考（唯讀）                           |
| `docs/design/dark/ar/`         | ar 語系 dark 版面設計參考（唯讀）                            |

## 5. Expected Output

| Output                             | Path                           | Trace IDs | Acceptance condition                         |
| ---------------------------------- | ------------------------------ | --------- | -------------------------------------------- |
| 修正的元件 CSS（移除物理屬性殘留） | `src/frontend/src/` 各元件目錄 | n/a       | `lint:rtl` 零 match；ar 語系 16 畫面鏡像正確 |

## 6. Traceability Rules

* 保留 `refs.objective`（o01）。
* 若有元件需修改，記錄於 Evidence（截圖 LTR vs RTL 對照）。
* 禁止引入 `[dir="rtl"]` CSS 選擇器。

### 6.1 Expected Trace IDs

本任務對應 STS-TC-E2E-012（ar RTL E2E），無獨立 Trace ID。

## 7. Open Questions

| #   | Question                                                                | Owner             | Status |
| --- | ----------------------------------------------------------------------- | ----------------- | ------ |
| 1   | `docs/design/ar/` 下是否有所有 16 個畫面的 ar 版本？                    | software-engineer | open   |
| 2   | 若 ar 設計頁面缺某畫面，以 LTR light 設計的鏡像效果為準，或有其他標準？ | software-engineer | open   |

## 8. Confirmation

**Confirmed by:** draft
**Confirmed at:** —

> Signature: draft - not confirmed

## 9. Change Control

此 Boundary 由 `/adc-plan task o01` 建立（creation_method: plan）。t08 依賴 t04（dir 設定）、t06（CSS 邏輯屬性基礎）、t07（dark + RTL 組合）。t08 完成後，t09 為最後一個任務。
