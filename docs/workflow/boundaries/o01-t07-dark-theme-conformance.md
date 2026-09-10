---
meta:
  type: boundary
  id: "o01-t07-dark-theme-conformance"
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
  artifact: "docs/workflow/tasks/o01/t07-dark-theme-conformance.md"
  interview: "docs/workflow/interviews/i06-o01-frontend-style-conformance.md"
  impact_report: "not_available"
  upstream:
    - "docs/specs/srs.md"
    - "docs/specs/cas.md"
    - "docs/specs/sts.md"
    - "docs/workflow/tasks/o01/t06-light-theme-conformance.md"
  source_artifacts: []
  primary: "docs/design/dark/_dark.css"
  related:
    - "docs/design/dark/personal_settings.html"
    - "docs/workflow/tasks/o01/t06-light-theme-conformance.md"
relations:
  depends_on:
    - "docs/workflow/tasks/o01/t06-light-theme-conformance.md"
  supersedes: []
  superseded_by: null
  derived_from: []
  merged_from: []
trace_ids:
  expected: []
---

# Boundary: o01-t07-dark-theme-conformance

> File name: `docs/workflow/boundaries/o01-t07-dark-theme-conformance.md`

## 1. Purpose

控制 o01 Dark Theme 16 畫面視覺合規（t07）執行單元的範圍與產出。在 t06（light theme）完成後，確保所有 16 個畫面在 `data-theme="dark"` 時，色彩切換至 Nocturne DS token，視覺呈現與 `docs/design/dark/` 對應設計頁面一致，且 light ↔ dark 切換即時生效、無 FOIT。

## 2. Scope

### In Scope

* 16 個畫面在 `data-theme="dark"` 下與 `docs/design/dark/` 目視驗證
* 修正任何殘留的硬編碼 light 色彩（元件未正確使用 token）
* light ↔ dark 即時切換驗證（無頁面重整，純 CSS attribute 驅動）
* 確認無 FOIT（字型在切換過程中始終可見）
* `npm run lint:colors` 零 match，`npm run lint:rtl` 零 match

### Out of Scope

* Token 定義（屬 t02 — `:root[data-theme="dark"]` 已完成）
* ThemeManager 邏輯（屬 t03）
* ar RTL layout（屬 t08）
* 多語字型（屬 t09）
* `docs/design/` 設計檔案的任何修改

## 3. Constraints

| Type       | Constraint                                                               |
| ---------- | ------------------------------------------------------------------------ |
| Token 驅動 | 色彩切換純 CSS attribute 驅動，不以 JS 逐一更新元件 style                |
| 無殘留     | 不得有元件在 dark mode 下顯示硬編碼 light 色彩（如 `background: white`） |
| 設計唯讀   | 不修改 `docs/design/dark/` 任何設計頁面                                  |

## 4. Inputs

| Artifact                       | Required use                                                                                |
| ------------------------------ | ------------------------------------------------------------------------------------------- |
| Objective                      | Dark theme token 規格（Nocturne DS — `--color-bg: #161826`、`--color-primary: #9184d9` 等） |
| Dark token（t02 輸出）         | `:root[data-theme="dark"]` token 覆寫已就位                                                 |
| Light 合規元件 CSS（t06 輸出） | 所有元件 CSS 已使用 `var(--color-*)`                                                        |
| `docs/design/dark/`            | Dark 設計頁面（若存在）；`_dark.css` token 值為主要參考                                     |

## 5. Expected Output

| Output                     | Path                           | Trace IDs | Acceptance condition                                     |
| -------------------------- | ------------------------------ | --------- | -------------------------------------------------------- |
| 修正的元件 CSS（若有殘留） | `src/frontend/src/` 各元件目錄 | n/a       | 16 畫面 dark mode 目視與設計一致；`lint:colors` 零 match |

## 6. Traceability Rules

* 保留 `refs.objective`（o01）。
* 若有元件需修改，記錄於 Evidence（截圖 before/after）。
* 不引入設計規格以外的 dark 色彩值。

### 6.1 Expected Trace IDs

本任務對應 STS-TC-E2E-011（Dark Theme E2E），無獨立 Trace ID。

## 7. Open Questions

| #   | Question                                                   | Owner             | Status |
| --- | ---------------------------------------------------------- | ----------------- | ------ |
| 1   | `docs/design/dark/` 下是否存在所有 16 個畫面的 dark 版本？ | software-engineer | open   |
| 2   | FOIT 測試是否需要 Performance 面板錄製或目視確認即可？     | software-engineer | open   |

## 8. Confirmation

**Confirmed by:** draft
**Confirmed at:** —

> Signature: draft - not confirmed

## 9. Change Control

此 Boundary 由 `/adc-plan task o01` 建立（creation_method: plan）。t07 依賴 t06 完成。t07 完成後，t08 ar RTL 合規可開始（t08 也依賴 t06）。
