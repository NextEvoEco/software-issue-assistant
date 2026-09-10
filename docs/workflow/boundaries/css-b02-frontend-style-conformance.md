---
meta:
  type: boundary
  id: "css-b02-frontend-style-conformance"
  target: "css"
  operation: "specification"
  requirements_baseline: "not_applicable"
  input_requirements_baseline: "not_applicable"
  output_requirements_baseline: "not_applicable"
  phase: "specification"
  status: "confirmed"
  creation_method: "generate"
  author: human user
  generate: AI Model
  owner_role: "structure-designer"
  created: "2026-09-09"
  updated: "2026-09-09"
refs:
  objective: "docs/formulation/objectives/o01-frontend-style-conformance.md"
  artifact: "docs/specs/css.md"
  interview:
    - "docs/workflow/interviews/i05-i01-frontend-style-conformance.md"
    - "docs/workflow/interviews/i06-o01-frontend-style-conformance.md"
  impact_report: null
  upstream:
    - "docs/formulation/objectives/o01-frontend-style-conformance.md"
  source_artifacts: []
  primary: "docs/specs/cis.md"
  related:
    - "docs/specs/cas.md"
    - "docs/specs/cis.md"
    - "docs/design/dark/_dark.css"
    - "docs/design/components.html"
    - "docs/engineering/architecture.md"
    - "docs/engineering/stack.md"
relations:
  depends_on:
    - "docs/formulation/objectives/o01-frontend-style-conformance.md"
    - "docs/specs/cas.md"
    - "docs/specs/cis.md"
  supersedes: []
  superseded_by: null
  derived_from: []
  merged_from: []
trace_ids:
  expected:
    - "PK-FE-STYLE-001"
    - "CL-STYLE-001"
    - "CL-STYLE-002"
    - "CL-STYLE-003"
    - "FN-STYLE-001"
    - "FN-STYLE-002"
    - "FL-FE-STYLE-001"
    - "FL-FE-STYLE-002"
    - "FL-FE-STYLE-003"
    - "FL-FE-STYLE-004"
---

# Boundary: css — Frontend Style Conformance

> File name: `docs/workflow/boundaries/css-b02-frontend-style-conformance.md`

## 1. Purpose

此 Boundary 控制 `docs/specs/css.md` 的 o01 Frontend Style Conformance 程式碼結構藍圖新增範圍。以 o01-frontend-style-conformance Objective 為上游，以已確認的 CAS（§7 CAS-FE-*）和 CIS（§4 DC-STYLE-*）為輸入來源。

CSS 在此 Boundary 中將 DC-STYLE-001～006 的概念性實作指引具體化為 React TypeScript SPA 的計劃程式碼結構：`src/frontend/src/shared/` 共用模組套件、CSS Custom Property Token Repository 的 CSS 檔案位置、ThemeManager hook 模組、LocaleManager 模組、FontLoader 模組，以及關鍵的 public 函式結構。每個結構元素的責任邊界均可追溯至 CAS-FE-* 和 DC-STYLE-* trace ID。

---

## 2. Scope

### In Scope

* `src/frontend/src/shared/` 共用模組套件的結構定義（PK-FE-STYLE-001）
* Token Repository CSS 全域檔案的計劃路徑（FL-FE-STYLE-001）
* ThemeManager hook 模組的計劃結構（CL-STYLE-001、FL-FE-STYLE-002）
* LocaleManager 模組的計劃結構（CL-STYLE-002、FL-FE-STYLE-003）
* FontLoader 模組的計劃結構（CL-STYLE-003、FL-FE-STYLE-004）
* Pre-React sync theme init 函式簽章（FN-STYLE-001）
* Noto Sans CJK CDN link inject 函式簽章（FN-STYLE-002）

### Out of Scope

* CAS 護欄的技術合約（屬 CAS-FE-* 責任，已確認）
* CIS 的概念性實作指引（屬 DC-STYLE-* 責任，已確認）
* React 元件的 behavior、狀態管理 algorithm 或 function body
* CSS 架構策略最終選型（CSS Modules / global CSS / 混用）— 待 gap analysis task 確認後在實作時決定
* Backend 結構（屬 PK-BE-*/CL-*/FN-*/FL-BE-* 範疇）
* STS 測試案例設計（屬 STS 責任）

---

## 3. Constraints

| 類型 | 約束 |
|---|---|
| Abstraction level | 結構藍圖（WHAT structures exist）；不含 behavior、algorithm 或 function body |
| Scope | 僅 o01 前端樣式系統的 shared module 結構；不擴展至 o01 Objective 未授權的範疇 |
| Traceability | 所有 *-STYLE-* 項目須追溯至 CAS-FE-* 或 DC-STYLE-* trace ID |
| Architecture TBD | CSS 模組架構（CSS Modules / global）為 open question；計劃路徑以 `shared/styles/` 為基準，但具體組織策略由 gap analysis 決定 |
| Existing IDs | 既有 PK-FE-001/002、FL-FE-001/002 的描述不得靜默修改 |

---

## 4. Inputs

| Artifact | Required use |
|---|---|
| Objective o01（confirmed） | 範圍上界；樣式系統結構的最終需求來源 |
| CAS §7（confirmed） | CAS-FE-MOD-001～004、CAS-FE-CON-001～007、CAS-FE-INT-001～004、CAS-FE-ASSURE-001 作為架構護欄 |
| CIS §4（confirmed） | DC-STYLE-001～006 作為概念性實作指引；定義結構責任邊界 |
| Engineering context | `docs/engineering/architecture.md`、`stack.md` 確認 React + TypeScript + Vite SPA |

---

## 5. Expected Output

| Output | Path | Trace IDs | Acceptance condition |
|---|---|---|---|
| CSS amendment §4 | `docs/specs/css.md` | PK-FE-STYLE-001，CL-STYLE-001～003，FN-STYLE-001～002，FL-FE-STYLE-001～004 | 10 個 trace ID 全部出現；所有項目追溯至 CAS-FE-* 或 DC-STYLE-*；無 behavior 或 algorithm |

---

## 6. Traceability Rules

* Preserve `refs.objective: docs/formulation/objectives/o01-frontend-style-conformance.md`.
* Every *-STYLE-* item must cite at least one CAS-FE-* or DC-STYLE-* trace ID.
* *-STYLE-* items must not duplicate CAS constraints — they define structural elements, not guardrails.
* Existing PK-FE-001 through FL-BE-004 trace IDs must not be modified.

### 6.1 Expected Trace IDs

Package:
* `PK-FE-STYLE-001`

Classes:
* `CL-STYLE-001` `CL-STYLE-002` `CL-STYLE-003`

Functions:
* `FN-STYLE-001` `FN-STYLE-002`

Files:
* `FL-FE-STYLE-001` `FL-FE-STYLE-002` `FL-FE-STYLE-003` `FL-FE-STYLE-004`

---

## 7. Open Questions

| # | 問題 | 負責方 | 狀態 |
|---|---|---|---|
| 1 | 現有 `frontend/src/` CSS 架構（CSS Modules / global / 混用）決定 Token Repository CSS 是全域單一檔案還是 Module 根匯入；待 gap analysis task 確認後實作時選定 | AI | open |
| 2 | ThemeManager pre-React init 時機（`index.html` inline script vs. Vite entry top-level）決定 `FN-STYLE-001` 的所屬位置；待 CSS/task 規格決定 | AI | open |

---

## 8. Confirmation

**Confirmed by:** generate（auto-confirmed, creation_method: generate）
**Confirmed at:** 2026-09-09

> Signature: Generated from confirmed o01 Objective + CAS v0.3.0 §7 + CIS v0.3.0 §4；所有 *-STYLE-* trace ID 對應已確認的架構與概念實作決策。

---

## 9. Change Control

此 Boundary 由 `/adc-generate css` 自動建立。o01 Objective、CAS §7 或 CIS §4 的修訂須重新評估此 Boundary 並將 CSS 中對應的 *-STYLE-* 標記為待審查。已確認 Boundary 不得靜默擴展。
