---
meta:
  type: boundary
  id: "cas-b02-frontend-style-conformance"
  target: "cas"
  operation: "specification"
  requirements_baseline: "not_applicable"
  input_requirements_baseline: "not_applicable"
  output_requirements_baseline: "not_applicable"
  phase: "specification"
  status: "confirmed"
  creation_method: "generate"
  author: human user
  generate: AI Model
  owner_role: "coding-architect"
  created: "2026-09-09"
  updated: "2026-09-09"
refs:
  objective: "docs/formulation/objectives/o01-frontend-style-conformance.md"
  artifact: "docs/specs/cas.md"
  interview:
    - "docs/workflow/interviews/i05-i01-frontend-style-conformance.md"
    - "docs/workflow/interviews/i06-o01-frontend-style-conformance.md"
  impact_report: null
  upstream:
    - "docs/formulation/objectives/o01-frontend-style-conformance.md"
  source_artifacts: []
  primary: "docs/formulation/objectives/o01-frontend-style-conformance.md"
  related:
    - "docs/specs/sds.md"
    - "docs/design/dark/_dark.css"
    - "docs/design/components.html"
    - "docs/engineering/stack.md"
    - "docs/engineering/architecture.md"
relations:
  depends_on:
    - "docs/formulation/objectives/o01-frontend-style-conformance.md"
  supersedes: []
  superseded_by: null
  derived_from: []
  merged_from: []
trace_ids:
  expected:
    - "CAS-FE-MOD-001"
    - "CAS-FE-MOD-002"
    - "CAS-FE-MOD-003"
    - "CAS-FE-MOD-004"
    - "CAS-FE-CON-001"
    - "CAS-FE-CON-002"
    - "CAS-FE-CON-003"
    - "CAS-FE-CON-004"
    - "CAS-FE-CON-005"
    - "CAS-FE-CON-006"
    - "CAS-FE-CON-007"
    - "CAS-FE-INT-001"
    - "CAS-FE-INT-002"
    - "CAS-FE-INT-003"
    - "CAS-FE-INT-004"
    - "CAS-FE-ASSURE-001"
---

# Boundary: cas — Frontend Style Conformance

> File name: `docs/workflow/boundaries/cas-b02-frontend-style-conformance.md`

## 1. Purpose

此 Boundary 控制 `docs/specs/cas.md` 的 o01 Frontend Style Conformance 架構護欄新增範圍。以 o01-frontend-style-conformance Objective 為上游，以已確認的 SDS（`docs/specs/sds.md`）和設計契約（`docs/design/`）為參考 context（非強制 upstream dependency）。

CAS 在此 Boundary 中將 SDS 的抽象設計具體化為 React TypeScript SPA 的 programming architecture constraints：CSS Custom Property 實作、ThemeManager localStorage 合約、LocaleManager dir attribute 控制、FontLoader build + CDN 策略、woff2 bundle 格式、Google Fonts CDN 端點、CSP font-src allowlist，以及可靜態驗證的合規標準。

---

## 2. Scope

### In Scope

* CSS Custom Property token 系統的 React TypeScript 實作模式
* ThemeManager 的 localStorage API 合約（key、type、try-catch 規則）
* `data-theme` attribute 作為唯一主題切換機制的架構約束
* LocaleManager 的 `dir` attribute 控制責任邊界
* FontLoader 的 build-time（DM Sans woff2 bundle）與 runtime（Noto Sans CDN link inject）實作邊界
* `prefers-color-scheme` media query 作為 system theme 的純 CSS 驅動機制
* Google Fonts CDN 端點具體 URL 合約（`fonts.googleapis.com`、`fonts.gstatic.com`）
* CSP `font-src` 所需的具體 allowlist 項目
* 焦點環的具體 CSS 宣告合約（`outline: 2px solid var(--color-primary); outline-offset: 2px`）
* 靜態掃描驗證準則（grep 命令、零 match 要求）

### Out of Scope

* SDS 的抽象設計層（屬 SDS 責任，已確認）
* CIS 的實作決策理由（屬 CIS 責任）
* CSS 的檔案組織與目錄結構（屬 CSS 責任）
* STS 的測試案例設計（屬 STS 責任）
* 後端 API 架構
* React 元件樹結構或 feature module 分組（屬 CSS 責任）
* Visual regression CI pipeline 建置

---

## 3. Constraints

| 類型 | 約束 |
|---|---|
| Abstraction level | 具體（HOW）；含程式語言、框架、API、格式、端點 URL |
| Scope | 僅 o01 前端樣式系統；不擴展至 SRS 未授權的需求 |
| Traceability | 所有 CAS-FE-* 項目須追溯至 o01 Objective 或 SRS trace ID |
| SDS relationship | SDS 作為 related context；CAS 不依賴 SDS 作為必須輸入 |

---

## 4. Inputs

| Artifact | Required use |
|---|---|
| Objective o01（confirmed） | 架構決策的範圍上界；§3、§4 約束為 CAS 的直接輸入 |
| Interview i05、i06（clarified） | localStorage 合約（i06）、字型載入策略（i06）已決定 |
| SDS `docs/specs/sds.md`（confirmed, related context） | 抽象設計參考；不作為強制 upstream |
| `docs/design/dark/_dark.css` | Dark token 精確值（Nocturne DS），CAS-FE-INT-001 token catalogue 來源 |
| `docs/design/components.html` | Light token 來源（`:root` 定義）；元件狀態設計參考 |
| Engineering context（`stack.md`、`architecture.md`） | 確認 React + TypeScript SPA、Vite build tool |

---

## 5. Expected Output

| Output | Path | Trace IDs | Acceptance condition |
|---|---|---|---|
| CAS amendment §7 | `docs/specs/cas.md` | CAS-FE-MOD-001～004，CAS-FE-CON-001～007，CAS-FE-INT-001～004，CAS-FE-ASSURE-001 | 16 個 trace ID 全部出現；所有項目追溯至 o01 Objective 或 SRS；含具體技術合約（格式、端點、key、型別）|

---

## 6. Traceability Rules

* Preserve `refs.objective: docs/formulation/objectives/o01-frontend-style-conformance.md`.
* Every CAS-FE-* item must cite at least one o01 Objective section or SRS Trace ID.
* CAS-FE-* items may reference SDS trace IDs as related context in TRACE field.
* All token values in CAS-FE-INT-001 must be sourced from `docs/design/` files, not invented.

### 6.1 Expected Trace IDs

Modules:
* `CAS-FE-MOD-001` `CAS-FE-MOD-002` `CAS-FE-MOD-003` `CAS-FE-MOD-004`

Constraints:
* `CAS-FE-CON-001` `CAS-FE-CON-002` `CAS-FE-CON-003` `CAS-FE-CON-004` `CAS-FE-CON-005` `CAS-FE-CON-006` `CAS-FE-CON-007`

Interfaces:
* `CAS-FE-INT-001` `CAS-FE-INT-002` `CAS-FE-INT-003` `CAS-FE-INT-004`

Assurance:
* `CAS-FE-ASSURE-001`

---

## 7. Open Questions

| # | 問題 | 負責方 | 狀態 |
|---|---|---|---|
| 1 | 現有 `frontend/src/` CSS 架構（CSS Modules / global / 混用）影響 Token Repository 的 CSS 組織策略，待 gap analysis task 確認 | AI | open |
| 2 | ThemeManager 初始化時機（`index.html` inline script vs. Vite entry top-level）需在 CSS / task 規格中決定 | AI | open — CSS/task 層 |

---

## 8. Confirmation

**Confirmed by:** generate（auto-confirmed, creation_method: generate）
**Confirmed at:** 2026-09-09

> Signature: Generated from confirmed o01 Objective + i05 + i06 + SDS（related context）；所有 CAS-FE-* trace ID 對應已確認的架構決策。

---

## 9. Change Control

此 Boundary 由 `/adc-generate cas` 自動建立。o01 Objective 或 SRS 的修訂須重新評估此 Boundary 並將 CAS §7 標記為待審查。已確認 Boundary 不得靜默擴展。
