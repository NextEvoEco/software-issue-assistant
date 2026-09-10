---
meta:
  type: boundary
  id: "o01-t01-gap-analysis"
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
  artifact: "docs/workflow/tasks/o01/t01-gap-analysis.md"
  interview: "docs/workflow/interviews/i06-o01-frontend-style-conformance.md"
  impact_report: "not_available"
  upstream:
    - "docs/specs/srs.md"
    - "docs/specs/cas.md"
    - "docs/specs/cis.md"
    - "docs/specs/css.md"
  source_artifacts: []
  primary: "docs/workflow/tasks/o01/t01-gap-analysis.md"
  related:
    - "docs/design/"
    - "src/frontend/src/"
relations:
  depends_on: []
  supersedes: []
  superseded_by: null
  derived_from: []
  merged_from: []
trace_ids:
  expected: []
---

# Boundary: o01-t01-gap-analysis

> File name: `docs/workflow/boundaries/o01-t01-gap-analysis.md`

## 1. Purpose

控制 o01 Gap Analysis（t01）執行單元的範圍與產出。此任務分析現有 `frontend/src/` CSS 架構與 `docs/design/` 設計規格之間的差距，產出 Gap Analysis 報告，為後續 t02~t09 的實作策略提供依據。

## 2. Scope

### In Scope

* 讀取 `frontend/src/` 中所有 CSS 相關檔案（全域 CSS、元件 CSS、CSS Modules）
* 讀取 `docs/design/` 設計規格（color tokens、spacing、typography、component states）
* 比對現有實作與規格的差距（色彩硬編碼、物理方向屬性、token 缺失）
* 決定 CSS 架構策略（全域 CSS vs CSS Modules vs hybrid）
* 評估 `initTheme()` 在 React 啟動序列中的最佳插入位置
* 產出 `docs/reports/gap/o01-gap-analysis.md`

### Out of Scope

* 實際修改任何原始碼檔案（唯讀分析）
* 撰寫規格文件（屬計畫階段）
* 決定 CJK 字型 CDN URL 的細節（屬 t04）
* 視覺合規的驗證（屬 t06~t09）

## 3. Constraints

| Type | Constraint                                                    |
| ---- | ------------------------------------------------------------- |
| 唯讀 | 不修改任何 `frontend/src/` 或 `docs/design/` 檔案             |
| 範圍 | 只分析 o01 相關差距（色彩、字型、RTL、theme），不分析業務邏輯 |
| 產出 | 必須提供明確的 CSS 架構決策（t02 需要此決策才能開始）         |

## 4. Inputs

| Artifact            | Required use                                                                   |
| ------------------- | ------------------------------------------------------------------------------ |
| Objective           | o01 Frontend Style Conformance 的成功邊界與 CSS token 規格                     |
| `docs/specs/cas.md` | CAS-FE-CON-001~007 — 架構約束（PR-blocking grep、self-hosted DM Sans、CSP 等） |
| `docs/specs/css.md` | CSS 慣例：CSS Modules、token 引用規則、邏輯屬性要求                            |
| `docs/design/`      | 設計參考（color tokens、spacing、component appearances）                       |
| Interview record    | i06-o01-frontend-style-conformance.md — 設計規格確認                           |

## 5. Expected Output

| Output            | Path                                   | Trace IDs | Acceptance condition                     |
| ----------------- | -------------------------------------- | --------- | ---------------------------------------- |
| Gap Analysis 報告 | `docs/reports/gap/o01-gap-analysis.md` | n/a       | 包含 CSS 架構決策 + initTheme 插入點建議 |

## 6. Traceability Rules

* 保留 `refs.objective`（o01）。
* Gap Analysis 報告必須明確列出影響 t02~t09 的架構決策。
* 不引入任何規格範圍以外的約束。

### 6.1 Expected Trace IDs

本任務為分析任務，不產出帶有 Trace ID 的規格條目。

## 7. Open Questions

| #   | Question                                          | Owner             | Status |
| --- | ------------------------------------------------- | ----------------- | ------ |
| 1   | 現有 frontend/src/ 使用 CSS Modules 或全域 CSS？  | software-engineer | open   |
| 2   | initTheme 應以 inline script 或 Vite entry 實作？ | software-engineer | open   |

## 8. Confirmation

**Confirmed by:** draft
**Confirmed at:** —

> Signature: draft - not confirmed

## 9. Change Control

此 Boundary 由 `/adc-plan task o01` 建立（creation_method: plan）。實作 t01 前應由人工確認。若後續發現架構與設計規格不符，需更新本 Boundary 並觸發 t02 的重新評估。
