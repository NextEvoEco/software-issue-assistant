---
meta:
  type: boundary
  id: "o01-t02-token-repository"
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
  artifact: "docs/workflow/tasks/o01/t02-token-repository.md"
  interview: "docs/workflow/interviews/i06-o01-frontend-style-conformance.md"
  impact_report: "not_available"
  upstream:
    - "docs/specs/srs.md"
    - "docs/specs/cas.md"
    - "docs/specs/cis.md"
    - "docs/specs/css.md"
    - "docs/workflow/tasks/o01/t01-gap-analysis.md"
  source_artifacts: []
  primary: "docs/design/components.html"
  related:
    - "docs/design/dark/_dark.css"
    - "docs/workflow/tasks/o01/t01-gap-analysis.md"
relations:
  depends_on:
    - "docs/workflow/tasks/o01/t01-gap-analysis.md"
  supersedes: []
  superseded_by: null
  derived_from: []
  merged_from: []
trace_ids:
  expected:
    - "DC-STYLE-001"
    - "DC-STYLE-002"
    - "DC-STYLE-003"
---

# Boundary: o01-t02-token-repository

> File name: `docs/workflow/boundaries/o01-t02-token-repository.md`

## 1. Purpose

控制 o01 Token Repository（t02）執行單元的範圍與產出。此任務建立 `shared/styles/` Token Repository CSS，定義所有 design token（19 色彩 token light + dark、spacing、border-radius）及 DM Sans `@font-face` self-hosted bundle，是後續所有視覺合規任務的基礎。

## 2. Scope

### In Scope

* 建立 `src/frontend/src/shared/styles/tokens.css`（或等效路徑，依 t01 架構決策）
* `:root` light token 定義（19 色彩、spacing、radius）—值來自 `docs/design/components.html`
* `:root[data-theme="dark"]` dark token 覆寫—值來自 `docs/design/dark/_dark.css`
* `@media (prefers-color-scheme: dark) :root:not([data-theme="light"])` system mode 支援
* DM Sans `@font-face` self-hosted woff2 bundle（same-origin，非 Google Fonts CDN）
* `npm run lint:colors` 與 `npm run lint:rtl` 腳本在 `package.json` 中就位
* PR-blocking grep 命令確認零 match（在 shared/styles 本身）

### Out of Scope

* ThemeManager / `initTheme()` 邏輯（屬 t03）
* LocaleManager / FontLoader（屬 t04）
* Bootstrap 序列整合（屬 t05）
* 元件 CSS 修改（屬 t06~t09）

## 3. Constraints

| Type        | Constraint                                                                                                        |
| ----------- | ----------------------------------------------------------------------------------------------------------------- |
| 色彩來源    | 所有 token 值必須來自 `docs/design/components.html`（light）和 `docs/design/dark/_dark.css`（dark），不得自行推導 |
| PR-blocking | `npm run lint:colors` 在 `shared/styles/` 內部執行時零 match                                                      |
| DM Sans     | self-hosted woff2，不向 fonts.googleapis.com 發 DM Sans 請求（CAS-FE-CON-005）                                    |
| 邏輯屬性    | `shared/styles/` 中如有間距相關規則，使用邏輯屬性（CON-LOGIC-001）                                                |

## 4. Inputs

| Artifact                      | Required use                                                            |
| ----------------------------- | ----------------------------------------------------------------------- |
| Objective                     | o01 token 規格（19 色彩 light/dark、spacing、radius）                   |
| `docs/design/components.html` | Light token 原始 hex 值                                                 |
| `docs/design/dark/_dark.css`  | Dark token 原始 hex 值（Nocturne DS）                                   |
| Gap Analysis（t01 輸出）      | CSS 架構決策（token 檔案路徑、命名規則）                                |
| `docs/specs/cas.md`           | CAS-FE-CON-005（DM Sans self-hosted）、CAS-FE-ASSURE-001（PR-blocking） |

## 5. Expected Output

| Output               | Path                                        | Trace IDs                                | Acceptance condition                                     |
| -------------------- | ------------------------------------------- | ---------------------------------------- | -------------------------------------------------------- |
| Token Repository CSS | `src/frontend/src/shared/styles/tokens.css` | DC-STYLE-001、DC-STYLE-002、DC-STYLE-003 | `npm run lint:colors` 零 match；DM Sans 來自 same-origin |
| lint 腳本            | `package.json` scripts                      | n/a                                      | `lint:colors` 和 `lint:rtl` 可執行                       |

## 6. Traceability Rules

* 保留 `refs.objective`（o01）。
* Token 值必須 1:1 對應 `docs/design/` 原始值。
* 不引入任何規格外的 token 或色彩值。

### 6.1 Expected Trace IDs

* `DC-STYLE-001`（色彩 token light）
* `DC-STYLE-002`（色彩 token dark）
* `DC-STYLE-003`（DM Sans @font-face）

## 7. Open Questions

| #   | Question                                                | Owner             | Status              |
| --- | ------------------------------------------------------- | ----------------- | ------------------- |
| 1   | DM Sans woff2 bundle 現有在 `public/assets/` 或需新增？ | software-engineer | open                |
| 2   | Token 檔案是否需要 CSS Modules 匯出或保持全域 `:root`？ | software-engineer | open（待 t01 決定） |

## 8. Confirmation

**Confirmed by:** draft
**Confirmed at:** —

> Signature: draft - not confirmed

## 9. Change Control

此 Boundary 由 `/adc-plan task o01` 建立（creation_method: plan）。實作 t02 前，t01 Gap Analysis 必須已完成。若 Token 值發現與設計頁面不一致，需以設計頁面為準並更新報告。
