---
meta:
  type: boundary
  id: "o01-t09-fonts-states-a11y"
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
  artifact: "docs/workflow/tasks/o01/t09-fonts-states-a11y.md"
  interview: "docs/workflow/interviews/i06-o01-frontend-style-conformance.md"
  impact_report: "not_available"
  upstream:
    - "docs/specs/srs.md"
    - "docs/specs/cas.md"
    - "docs/specs/sts.md"
    - "docs/workflow/tasks/o01/t04-locale-font-loader.md"
    - "docs/workflow/tasks/o01/t05-bootstrap-csp.md"
    - "docs/workflow/tasks/o01/t06-light-theme-conformance.md"
    - "docs/workflow/tasks/o01/t07-dark-theme-conformance.md"
  source_artifacts: []
  primary: "docs/design/components.html"
  related:
    - "docs/workflow/tasks/o01/t04-locale-font-loader.md"
    - "docs/workflow/tasks/o01/t06-light-theme-conformance.md"
    - "docs/workflow/tasks/o01/t07-dark-theme-conformance.md"
relations:
  depends_on:
    - "docs/workflow/tasks/o01/t04-locale-font-loader.md"
    - "docs/workflow/tasks/o01/t05-bootstrap-csp.md"
    - "docs/workflow/tasks/o01/t06-light-theme-conformance.md"
    - "docs/workflow/tasks/o01/t07-dark-theme-conformance.md"
  supersedes: []
  superseded_by: null
  derived_from: []
  merged_from: []
trace_ids:
  expected: []
---

# Boundary: o01-t09-fonts-states-a11y

> File name: `docs/workflow/boundaries/o01-t09-fonts-states-a11y.md`

## 1. Purpose

控制 o01 多語字型 + 元件狀態 + a11y（t09）執行單元的範圍與產出。此為 o01 的最後任務，完成兩個最終驗收層：（1）9 語系字型正確性（en DM Sans self-hosted、CJK Noto Sans CDN 冪等、ar 系統字型 fallback、9 語系無 tofu）；（2）元件互動狀態與鍵盤可及性（hover/active/disabled/focus-visible 符合設計規格、Tab 鍵導覽顯示焦點環、light + dark 均正確）。

## 2. Scope

### In Scope

**字型（STS-TC-E2E-013）：**
* en DM Sans self-hosted 驗證（無 Google Fonts DM Sans 請求）
* zh-TW/zh-CN/ja/ko Noto Sans CDN 請求驗證（各一次，200 回應）
* ar 系統字型 fallback（無 CDN 字型 404，阿拉伯文顯示正常）
* 9 語系 × light + dark 目視無缺字（tofu 方塊）
* DevTools Console 無 CSP 字型阻擋錯誤

**元件狀態 + a11y（STS-TC-E2E-014）：**
* hover/active/disabled 視覺狀態符合 `docs/design/components.html`
* `:focus-visible`：`outline: 2px solid var(--color-primary); outline-offset: 2px`
* skeleton/spinner/callout（error/success/warning）使用 design token 色彩
* 表單驗證錯誤：輸入框邊框 `--color-danger` + 錯誤訊息
* Tab 鍵導覽所有互動元素顯示可見焦點環
* light + dark 兩主題下所有狀態均正確

### Out of Scope

* 其他語系（非 ar）的 RTL 測試（只有 ar 使用 RTL）
* 業務功能 UX 流程
* Screen reader、ARIA、color contrast ratio 計算（視覺無障礙以外的 a11y）

## 3. Constraints

| Type       | Constraint                                                          |
| ---------- | ------------------------------------------------------------------- |
| DM Sans    | 不向 Google Fonts 發 DM Sans 請求（CAS-FE-CON-005）                 |
| 冪等       | 每個 CJK locale CDN 請求僅一次（t04 保證，t09 驗證）                |
| 焦點環     | 禁止 `outline: 0` 或 `outline: none` 無替代（CAS-FE-CON-007）       |
| token 使用 | hover/focus/active 狀態 CSS 使用 `var(--color-*)` token，無 hex/rgb |

## 4. Inputs

| Artifact                               | Required use                                                                |
| -------------------------------------- | --------------------------------------------------------------------------- |
| Objective                              | 9 語系字型規格、`:focus-visible` 規格、元件狀態設計參考                     |
| LocaleManager + FontLoader（t04 輸出） | 9 語系切換 + CJK CDN 注入就位                                               |
| Bootstrap + CSP（t05 輸出）            | CSP font-src 允許 CJK CDN                                                   |
| Light 合規元件 CSS（t06 輸出）         | 元件 CSS 基礎已合規                                                         |
| Dark 合規元件 CSS（t07 輸出）          | Dark mode 元件 CSS 已合規                                                   |
| `docs/design/components.html`          | 元件狀態設計規格（hover/active/disabled/focus/skeleton/callout 等）（唯讀） |

## 5. Expected Output

| Output            | Path                           | Trace IDs | Acceptance condition                              |
| ----------------- | ------------------------------ | --------- | ------------------------------------------------- |
| 元件狀態 CSS 補充 | `src/frontend/src/` 各元件目錄 | n/a       | 元件狀態符合設計；Tab 鍵焦點環可見；9 語系無 tofu |

## 6. Traceability Rules

* 保留 `refs.objective`（o01）。
* 若有元件狀態 CSS 修改，記錄於 Evidence（截圖 + DevTools Network 字型請求截圖）。
* t09 完成後，o01 整體驗收可展開。

### 6.1 Expected Trace IDs

本任務對應 STS-TC-E2E-013（多語字型）和 STS-TC-E2E-014（元件狀態 + a11y），無獨立 Trace ID。

## 7. Open Questions

| #   | Question                                                                 | Owner             | Status |
| --- | ------------------------------------------------------------------------ | ----------------- | ------ |
| 1   | ar 語系的 `font-family` font-stack 是否需要明確加入 `Noto Sans Arabic`？ | software-engineer | open   |
| 2   | 焦點環規格（outline vs box-shadow）是否需與設計頁面核對？                | software-engineer | open   |
| 3   | t09 完成後是否需要自動 a11y scan（`npm run test:a11y`）？                | software-engineer | open   |

## 8. Confirmation

**Confirmed by:** draft
**Confirmed at:** —

> Signature: draft - not confirmed

## 9. Change Control

此 Boundary 由 `/adc-plan task o01` 建立（creation_method: plan）。t09 依賴 t04 + t05 + t06 + t07 全部完成（t08 ar RTL 合規可平行進行）。t09 完成標誌 o01 所有實作任務結束，可進入 o01 整體驗收。
