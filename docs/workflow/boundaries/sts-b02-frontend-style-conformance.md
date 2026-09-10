---
meta:
  type: boundary
  id: "sts-b02-frontend-style-conformance"
  target: "sts"
  operation: "specification"
  requirements_baseline: "srs"
  input_requirements_baseline: "srs"
  output_requirements_baseline: "not_applicable"
  phase: "specification"
  status: "confirmed"
  creation_method: "generate"
  author: human user
  generate: AI Model
  owner_role: "test-analyst"
  created: "2026-09-09"
  updated: "2026-09-09"
refs:
  objective: "docs/formulation/objectives/o01-frontend-style-conformance.md"
  artifact: "docs/specs/sts.md"
  interview:
    - "docs/workflow/interviews/i05-i01-frontend-style-conformance.md"
    - "docs/workflow/interviews/i06-o01-frontend-style-conformance.md"
  impact_report: null
  upstream:
    - "docs/formulation/objectives/o01-frontend-style-conformance.md"
    - "docs/specs/srs.md"
    - "docs/specs/sds.md"
    - "docs/specs/cas.md"
    - "docs/specs/cis.md"
    - "docs/specs/css.md"
  source_artifacts: []
  primary: "docs/specs/srs.md"
  related:
    - "docs/workflow/boundaries/srs-b02-frontend-style-conformance.md"
    - "docs/workflow/boundaries/cas-b02-frontend-style-conformance.md"
    - "docs/workflow/boundaries/cis-b02-frontend-style-conformance.md"
    - "docs/workflow/boundaries/css-b02-frontend-style-conformance.md"
    - "docs/design/components.html"
    - "docs/design/dark/_dark.css"
    - "docs/design/personal_settings.html"
    - "docs/design/ar/login.html"
relations:
  depends_on:
    - "docs/formulation/objectives/o01-frontend-style-conformance.md"
    - "docs/specs/srs.md"
    - "docs/specs/sds.md"
    - "docs/specs/cas.md"
    - "docs/specs/cis.md"
    - "docs/specs/css.md"
  supersedes: []
  superseded_by: null
  derived_from: []
  merged_from: []
trace_ids:
  expected:
    - "STS-TC-UNIT-010"
    - "STS-TC-UNIT-011"
    - "STS-TC-UNIT-012"
    - "STS-TC-UNIT-013"
    - "STS-TC-UNIT-014"
    - "STS-TC-INT-012"
    - "STS-TC-INT-013"
    - "STS-TC-INT-014"
    - "STS-TC-INT-015"
    - "STS-TC-E2E-009"
    - "STS-TC-E2E-010"
    - "STS-TC-E2E-011"
    - "STS-TC-E2E-012"
    - "STS-TC-E2E-013"
    - "STS-TC-E2E-014"
---

# Boundary: sts — Frontend Style Conformance

> File name: `docs/workflow/boundaries/sts-b02-frontend-style-conformance.md`

## 1. Purpose

此 Boundary 控制 `docs/specs/sts.md` 的 o01 Frontend Style Conformance 測試規格新增範圍。以 o01-frontend-style-conformance Objective 和已確認的 SRS v1.0.0（FR-TOKEN-001～003、FR-LIGHT-001/002、FR-DARK-001/002、FR-TOGGLE-001～003、FR-STORE-001/002、FR-RTL-001/002、FR-FONT-001～003、FR-COMP-001～004、FR-LOCALE-001、NFR-PERF-001、NFR-CSP-001、NFR-A11Y-001、NFR-MAINT-001/002、CON-DESIGN-001、CON-CSS-001、CON-LOGIC-001、CON-FRAME-001、BA-CONTRACT-001）為上游，以 CAS §7、CIS §4、CSS §4 為架構輸入。

STS 在此 Boundary 中將前端樣式合規的可驗收條件具體化為三層測試規格：Unit（isolated function behavior）、Integration（component interaction + grep scan）、E2E（complete user workflows + visual conformance），涵蓋 Token 系統、ThemeManager、LocaleManager、FontLoader 四個共用模組，以及 16 個設計畫面的視覺符合、RTL layout、多語字型、元件狀態與可及性。

---

## 2. Scope

### In Scope

* `initTheme()` pre-React sync init 的 unit-level behavior 規格（FR-STORE-001/002，DC-STYLE-002）
* CSS Custom Property token 完整性與覆蓋規格（FR-TOKEN-001/002/003）
* `LocaleManager` locale-to-dir mapping unit 規格（FR-RTL-001，DC-STYLE-003）
* `loadCJKFont()` 冪等 CDN link injection unit 規格（FR-FONT-002，DC-STYLE-004）
* Bootstrap 初始化序列 integration 規格（DC-STYLE-005）
* `useTheme` hook localStorage 持久化 + data-theme 同步 integration 規格（FR-TOGGLE-001～003，FR-STORE-001/002）
* hex 色彩 grep 掃描 integration 規格（CON-CSS-001，NFR-MAINT-001）— PR-blocking
* 邏輯屬性 grep 掃描 integration 規格（CON-LOGIC-001，NFR-MAINT-002）— PR-blocking
* Theme toggle 與跨頁面重整持久化 E2E 規格（FR-TOGGLE-001～003，FR-STORE-001/002）
* Light theme 16 個畫面視覺符合 E2E 規格（FR-LIGHT-001/002，BA-CONTRACT-001）
* Dark theme 16 個畫面視覺符合 E2E 規格（FR-DARK-001/002）
* ar 語系 RTL layout 16 個畫面 E2E 規格（FR-RTL-001/002，FR-LOCALE-001）
* 多語字型與 CJK CDN 載入 E2E 規格（FR-FONT-001～003，NFR-PERF-001，NFR-CSP-001）
* 元件狀態與 focus-visible 可及性 E2E 規格（FR-COMP-001～004，NFR-A11Y-001）

### Out of Scope

* 既有 STS-TC-UNIT-001～009、STS-TC-INT-001～011、STS-TC-E2E-001～008 的內容（b00/b01 確認範圍）
* 後端 API、資料庫、Vector 搜尋測試（屬 b00 範圍）
* Visual regression CI pipeline 建置（屬 o01 Open Q5，人工決策；STS 僅定義驗收條件，不決定工具）
* Test framework、test runner 選型（屬 implementation task 層次）
* Gap analysis task 的產出驗證（在 source generation task 實際執行後確認）

---

## 3. Constraints

| 類型 | 約束 |
|---|---|
| Abstraction level | 僅 observable behavior（WHAT is verified）；不含 executable test code、framework API、fixture strategy |
| Scope | 僅 o01 SRS + CAS/CIS/CSS §*-STYLE-* 在 STS 層的 test case 延伸；不擴展至 o01 未授權的範疇 |
| Traceability | 所有新增 test case 須追溯至 FR-*/NFR-*/CON-*/BA-* SRS trace ID 及至少一個 CAS-FE-* 或 DC-STYLE-* ID |
| ID continuity | 新增 test case 從 UNIT-010、INT-012、E2E-009 連續編號，不跳號、不衝突 |
| Visual regression | STS 定義驗收條件（人工視覺比對或工具輔助），不強制指定 Playwright 截圖比對 |

---

## 4. Inputs

| Artifact | Required use |
|---|---|
| SRS v1.0.0（confirmed） | FR-TOKEN-001～003、FR-LIGHT-001/002、FR-DARK-001/002、FR-TOGGLE-001～003、FR-STORE-001/002、FR-RTL-001/002、FR-FONT-001～003、FR-COMP-001～004、FR-LOCALE-001、NFR-*/CON-*/BA-* 作為 test target |
| SDS（confirmed） | SDS-COMP-001～006、SDS-FLOW-001～004、SDS-DES-001～004、SDS-INT-001～004、SDS-OPS-001/002、SDS-XCUT-001～004、SDS-ERR-001/002 作為設計輸入 |
| CAS §7（confirmed） | CAS-FE-MOD-001～004、CAS-FE-CON-001～007、CAS-FE-INT-001～004、CAS-FE-ASSURE-001 作為架構護欄 |
| CIS §4（confirmed） | DC-STYLE-001～006 作為概念性實作參考 |
| CSS §4（confirmed） | CL-STYLE-001～003、FN-STYLE-001/002、FL-FE-STYLE-001～004、PK-FE-STYLE-001 作為結構追溯來源 |
| Interview i05、i06 | RTL、font loading、localStorage、dark theme 決策確認 |

---

## 5. Expected Output

| Output | Path | Trace IDs | Acceptance condition |
|---|---|---|---|
| STS amendment（v0.3.0） | `docs/specs/sts.md` | STS-TC-UNIT-010～014, STS-TC-INT-012～015, STS-TC-E2E-009～014 | 15 個 trace ID 全部出現；每個 case 追溯至 SRS FR-*/NFR-*/CON-*/BA-* 及 CAS-FE-* / DC-STYLE-* / CSS *-STYLE-* |

---

## 6. Traceability Rules

* Preserve `refs.objective: docs/formulation/objectives/o01-frontend-style-conformance.md`.
* Every new STS-TC-* case must cite at least one SRS trace ID and at least one CAS-FE-* or DC-STYLE-* trace ID.
* New test cases must not modify or re-number existing STS-TC-UNIT-001～009, STS-TC-INT-001～011, STS-TC-E2E-001～008.
* grep-based acceptance conditions (STS-TC-INT-014, STS-TC-INT-015) remain implementation-agnostic: specify the command pattern as observable outcome, not as CI step.

### 6.1 Expected Trace IDs

Unit:
* `STS-TC-UNIT-010` `STS-TC-UNIT-011` `STS-TC-UNIT-012` `STS-TC-UNIT-013` `STS-TC-UNIT-014`

Integration:
* `STS-TC-INT-012` `STS-TC-INT-013` `STS-TC-INT-014` `STS-TC-INT-015`

End-to-End:
* `STS-TC-E2E-009` `STS-TC-E2E-010` `STS-TC-E2E-011` `STS-TC-E2E-012` `STS-TC-E2E-013` `STS-TC-E2E-014`

---

## 7. Open Questions

| # | 問題 | 負責方 | 狀態 |
|---|---|---|---|
| 1 | Visual regression testing 工具（Playwright 截圖比對 / 人工目視 / 其他）— 影響 STS-TC-E2E-010/011/012 的測試執行策略；STS 定義驗收條件，工具選型在 task 層確定 | human | open |
| 2 | ThemeManager pre-React init 時機（`index.html` inline script vs. Vite entry）— 影響 STS-TC-UNIT-010 和 STS-TC-INT-012 的執行環境假設；由 task 規格決定 | AI | open |

---

## 8. Confirmation

**Confirmed by:** generate（auto-confirmed, creation_method: generate）
**Confirmed at:** 2026-09-09

> Signature: Generated from confirmed o01 Objective + SRS v1.0.0 + CAS v0.3.0 §7 + CIS v0.3.0 §4 + CSS v0.3.0 §4；所有 15 個 STS-TC-*-STYLE-* trace ID 對應已確認的需求與架構決策。

---

## 9. Change Control

此 Boundary 由 `/adc-generate sts` 自動建立。o01 SRS、CAS §7、CIS §4 或 CSS §4 的修訂須重新評估此 Boundary 並將對應的 STS test cases 標記為待審查。已確認 Boundary 不得靜默擴展。
