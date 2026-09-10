---
meta:
  type: boundary
  id: "sds-b02-frontend-style-conformance"
  target: "sds"
  operation: "specification"
  requirements_baseline: "srs"
  input_requirements_baseline: "srs"
  output_requirements_baseline: "not_applicable"
  phase: "specification"
  status: "confirmed"
  creation_method: "generate"
  author: human user
  generate: AI Model
  owner_role: "system-designer"
  created: "2026-09-09"
  updated: "2026-09-09"
refs:
  objective: "docs/formulation/objectives/o01-frontend-style-conformance.md"
  artifact: "docs/specs/sds.md"
  interview: null
  impact_report: null
  upstream:
    - "docs/specs/srs.md"
    - "docs/formulation/objectives/o01-frontend-style-conformance.md"
  source_artifacts: []
  primary: "docs/specs/srs.md"
  related:
    - "docs/design/components.html"
    - "docs/design/dark/_dark.css"
    - "docs/design/personal_settings.html"
    - "docs/design/ar/login.html"
relations:
  depends_on:
    - "docs/specs/srs.md"
    - "docs/formulation/objectives/o01-frontend-style-conformance.md"
  supersedes: []
  superseded_by: null
  derived_from: []
  merged_from: []
trace_ids:
  expected:
    - "SDS-DES-001"
    - "SDS-DES-002"
    - "SDS-DES-003"
    - "SDS-DES-004"
    - "SDS-COMP-001"
    - "SDS-COMP-002"
    - "SDS-COMP-003"
    - "SDS-COMP-004"
    - "SDS-COMP-005"
    - "SDS-COMP-006"
    - "SDS-FLOW-001"
    - "SDS-FLOW-002"
    - "SDS-FLOW-003"
    - "SDS-FLOW-004"
    - "SDS-INT-001"
    - "SDS-INT-002"
    - "SDS-INT-003"
    - "SDS-INT-004"
    - "SDS-XCUT-001"
    - "SDS-XCUT-002"
    - "SDS-XCUT-003"
    - "SDS-XCUT-004"
    - "SDS-ERR-001"
    - "SDS-ERR-002"
    - "SDS-OPS-001"
    - "SDS-OPS-002"
---

# Boundary: sds — Frontend Style Conformance

> File name: `docs/workflow/boundaries/sds-b02-frontend-style-conformance.md`

## 1. Purpose

此 Boundary 控制 `docs/specs/sds.md` 的生成範圍，以 o01-frontend-style-conformance 為 Objective 上游，以已確認的 SRS（`docs/specs/srs.md`，32 個 trace ID）為唯一需求基線。

SDS 將 SRS 需求對應為抽象系統設計：元件責任、互動流程、介面契約、橫切關注點與操作設計。設計須保持實作中立（不涉及程式語言、框架 API 或檔案結構）。

---

## 2. Scope

### In Scope

* CSS 自定義屬性 token 系統的抽象設計架構
* 主題切換機制（data-theme attribute）的元件設計
* 主題持久化（localStorage 介面）的抽象定義
* RTL 雙向 layout（邏輯屬性）的設計策略
* 字型載入（bundle + CDN + fallback）的抽象架構
* 16 個畫面的 Screen Component 抽象責任
* 元件互動狀態的設計層責任
* 橫切關注點（token 合規、無障礙、RTL、響應式）
* 錯誤降級策略（localStorage 失敗、字型 CDN 失敗）
* 操作設計（DM Sans bundle 納入 build、CSP 設定）

### Out of Scope

* 程式語言語法或 React API 細節（屬 CAS/CIS）
* 檔案組織與程式碼結構（屬 CSS）
* 測試策略與測試案例（屬 STS）
* 後端 API（不在 SRS 範圍）
* 第三方 UI library 選型決策
* Visual regression CI pipeline 建置

---

## 3. Constraints

| Type | Constraint |
| --- | --- |
| Requirements baseline | srs route only；不混用 role-split（SFR/SNFR/SBA） |
| Abstraction level | 抽象設計（WHAT）；不含程式語言 / 框架 / 檔案結構（HOW）|
| Scope | 不得擴展至 SRS 未授權的需求 |
| Traceability | 所有設計項目須追溯至 SRS trace ID |

---

## 4. Inputs

| Artifact | Required use |
| --- | --- |
| SRS `docs/specs/srs.md`（confirmed） | 32 個需求作為設計輸入；FR/NFR/CON/BA 追溯來源 |
| Objective o01（confirmed） | 範圍上界；16 畫面 × light/dark × 9 語系 |
| Design files `docs/design/` | 理解 UI 設計意圖，驅動元件責任定義 |
| Interview records i05, i06 | font loading 策略、localStorage 規格確認 |

---

## 5. Expected Output

| Output | Path | Trace IDs | Acceptance condition |
| --- | --- | --- | --- |
| SDS artifact | `docs/specs/sds.md` | SDS-DES-001～004，SDS-COMP-001～006，SDS-FLOW-001～004，SDS-INT-001～004，SDS-XCUT-001～004，SDS-ERR-001～002，SDS-OPS-001～002 | 26 個 trace ID 全部出現；所有設計項目追溯至 SRS；無實作細節洩漏 |

---

## 6. Traceability Rules

* Preserve `refs.objective: docs/formulation/objectives/o01-frontend-style-conformance.md`.
* Preserve `refs.boundary: docs/workflow/boundaries/sds-b02-frontend-style-conformance.md` in `docs/specs/sds.md`.
* Preserve `refs.upstream: ["docs/specs/srs.md"]` in `docs/specs/sds.md`.
* Every SDS item must cite at least one SRS Trace ID in its TRACE field.
* No SDS item may cite a SRS trace ID that does not exist in `docs/specs/srs.md`.

### 6.1 Expected Trace IDs

Design Overview:
* `SDS-DES-001` `SDS-DES-002` `SDS-DES-003` `SDS-DES-004`

Components:
* `SDS-COMP-001` `SDS-COMP-002` `SDS-COMP-003` `SDS-COMP-004` `SDS-COMP-005` `SDS-COMP-006`

Flows:
* `SDS-FLOW-001` `SDS-FLOW-002` `SDS-FLOW-003` `SDS-FLOW-004`

Interfaces:
* `SDS-INT-001` `SDS-INT-002` `SDS-INT-003` `SDS-INT-004`

Cross-Cutting:
* `SDS-XCUT-001` `SDS-XCUT-002` `SDS-XCUT-003` `SDS-XCUT-004`

Error Handling:
* `SDS-ERR-001` `SDS-ERR-002`

Operational:
* `SDS-OPS-001` `SDS-OPS-002`

---

## 7. Open Questions

| # | Question | Owner | Status |
| --- | --- | --- | --- |
| 1 | Gap 規模：現行 CSS 架構（Modules / global / 混用）影響 token 導入設計方案，設計前應先確認 | AI | open — gap analysis task |
| 2 | Visual regression testing 策略決定後，SDS 可能需補充 SDS-OPS-003 | human | open — STS 規格時 |

---

## 8. Confirmation

**Confirmed by:** generate（auto-confirmed, creation_method: generate）
**Confirmed at:** 2026-09-09

> Signature: Generated from confirmed SRS v1.0.0 + o01 + i05 + i06；所有 SRS trace ID 已確認作為設計輸入。

---

## 9. Change Control

此 Boundary 由 `/adc-generate sds` 自動建立。SRS 修訂或 o01 範圍調整須重新評估此 Boundary 並將 SDS 標記為待審查。已確認 Boundary 不得靜默擴展。
