---
meta:
  type: boundary
  id: "cis-b02-frontend-style-conformance"
  target: "cis"
  operation: "specification"
  requirements_baseline: "not_applicable"
  input_requirements_baseline: "not_applicable"
  output_requirements_baseline: "not_applicable"
  phase: "specification"
  status: "confirmed"
  creation_method: "generate"
  author: human user
  generate: AI Model
  owner_role: "implementation-analyst"
  created: "2026-09-09"
  updated: "2026-09-09"
refs:
  objective: "docs/formulation/objectives/o01-frontend-style-conformance.md"
  artifact: "docs/specs/cis.md"
  interview:
    - "docs/workflow/interviews/i05-i01-frontend-style-conformance.md"
    - "docs/workflow/interviews/i06-o01-frontend-style-conformance.md"
  impact_report: null
  upstream:
    - "docs/formulation/objectives/o01-frontend-style-conformance.md"
  source_artifacts: []
  primary: "docs/specs/sds.md"
  related:
    - "docs/specs/sds.md"
    - "docs/specs/cas.md"
    - "docs/design/dark/_dark.css"
    - "docs/design/components.html"
relations:
  depends_on:
    - "docs/formulation/objectives/o01-frontend-style-conformance.md"
    - "docs/specs/sds.md"
    - "docs/specs/cas.md"
  supersedes: []
  superseded_by: null
  derived_from: []
  merged_from: []
trace_ids:
  expected:
    - "DC-STYLE-001"
    - "DC-STYLE-002"
    - "DC-STYLE-003"
    - "DC-STYLE-004"
    - "DC-STYLE-005"
    - "DC-STYLE-006"
---

# Boundary: cis — Frontend Style Conformance

> File name: `docs/workflow/boundaries/cis-b02-frontend-style-conformance.md`

## 1. Purpose

此 Boundary 控制 `docs/specs/cis.md` 的 o01 Frontend Style Conformance 概念性實作指引新增範圍。以 o01-frontend-style-conformance Objective 為上游，以已確認的 SDS（`docs/specs/sds.md`）和 CAS（`docs/specs/cas.md`，§7 CAS-FE-*）為輸入來源。

CIS 在此 Boundary 中將 SDS 的抽象前端樣式設計（Token Repository、ThemeManager、LocaleManager、FontLoader、Component State Layer）對應至 CAS 的具體架構護欄（CAS-FE-MOD-*、CAS-FE-CON-*、CAS-FE-INT-*），定義 CSS 規格與 source-code 工作的概念性實作路徑：初始化順序、模組責任邊界、整合模式，以及樣式合規技術考量。

---

## 2. Scope

### In Scope

* CSS Custom Property token 系統的概念性實作路徑（從 SDS-COMP-001 到 CAS-FE-MOD-001）
* ThemeManager 的 localStorage 合約概念性實作（從 SDS-COMP-002 到 CAS-FE-MOD-002 / CAS-FE-CON-003/004/006）
* LocaleManager 的 dir attribute 控制與 CJK 字型觸發的概念性實作
* FontLoader 的 woff2 bundle + Noto Sans CDN 策略概念性實作
* 前端樣式系統四個模組的 bootstrap 初始化順序與相依關係
* Component State Layer 的 RTL、focus ring、元件狀態樣式合規概念指引
* 前述 mapping 的實作優先序與技術考量

### Out of Scope

* CAS 護欄的具體技術合約（屬 CAS-FE-* 責任，已確認）
* SDS 的抽象設計（屬 SDS 責任，已確認）
* CSS 規格的檔案組織與目錄結構（屬 CSS 責任）
* STS 的測試策略與測試案例設計（屬 STS 責任）
* 後端 API 架構
* React 元件實作細節、算法或 code snippet

---

## 3. Constraints

| 類型 | 約束 |
|---|---|
| Abstraction level | 概念性（HOW）；含設計-架構 mapping、整合模式、實作順序；不含 file/function 結構或程式碼 |
| Scope | 僅 o01 前端樣式系統；不擴展至 o01 Objective 未授權的範疇 |
| Traceability | 所有 DC-STYLE-* 項目須追溯至 SDS 與 CAS trace ID |
| SDS/CAS relationship | SDS 提供 abstract design；CAS 提供架構護欄；CIS 定義兩者之間的概念性實作橋梁 |

---

## 4. Inputs

| Artifact | Required use |
|---|---|
| Objective o01（confirmed） | 範圍上界；樣式系統需求與 constraint 的最終來源 |
| SDS `docs/specs/sds.md`（confirmed） | SDS-COMP-001～006、SDS-FLOW-001/003/004、SDS-INT-001～004、SDS-XCUT-001～004 作為設計輸入 |
| CAS `docs/specs/cas.md` §7（confirmed） | CAS-FE-MOD-001～004、CAS-FE-CON-001～007、CAS-FE-INT-001～004、CAS-FE-ASSURE-001 作為架構護欄 |
| Interview i05、i06（clarified） | localStorage 合約、字型載入策略、RTL 需求已決定 |

---

## 5. Expected Output

| Output | Path | Trace IDs | Acceptance condition |
|---|---|---|---|
| CIS amendment §7+ | `docs/specs/cis.md` | DC-STYLE-001～006 | 6 個 trace ID 全部出現；所有項目追溯至 SDS 與 CAS；含 design-to-architecture mapping、實作順序、整合模式 |

---

## 6. Traceability Rules

* Preserve `refs.objective: docs/formulation/objectives/o01-frontend-style-conformance.md`.
* Every DC-STYLE-* item must cite at least one SDS trace ID and at least one CAS trace ID in its TRACE field.
* DC-STYLE-* items must not duplicate CAS constraints — they interpret them as implementation guidance.
* Existing DC-FOUND-001 through DC-LLM-003 must not be modified by this boundary.

### 6.1 Expected Trace IDs

Frontend Style Implementation Guidance:
* `DC-STYLE-001` `DC-STYLE-002` `DC-STYLE-003` `DC-STYLE-004` `DC-STYLE-005` `DC-STYLE-006`

---

## 7. Open Questions

| # | 問題 | 負責方 | 狀態 |
|---|---|---|---|
| 1 | 現有 `frontend/src/` CSS 架構（CSS Modules / global / 混用）影響 Token Repository 的 CSS 組織策略，待 gap analysis task 確認後 CSS 規格才能確定 | AI | open |
| 2 | ThemeManager init 時機（`index.html` inline script vs. Vite entry top-level）在 CSS / task 規格中決定 | AI | open — CSS/task 層 |

---

## 8. Confirmation

**Confirmed by:** generate（auto-confirmed, creation_method: generate）
**Confirmed at:** 2026-09-09

> Signature: Generated from confirmed o01 Objective + SDS v1.0.0 + CAS v0.3.0 §7；所有 DC-STYLE-* trace ID 對應已確認的 SDS/CAS 架構決策。

---

## 9. Change Control

此 Boundary 由 `/adc-generate cis` 自動建立。o01 Objective、SDS 或 CAS §7 的修訂須重新評估此 Boundary 並將 CIS 中對應的 DC-STYLE-* 標記為待審查。已確認 Boundary 不得靜默擴展。
