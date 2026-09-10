---
meta:
  type: boundary
  id: "srs-b02-frontend-style-conformance"
  target: "srs"
  operation: "specification"
  requirements_baseline: "srs"
  input_requirements_baseline: "not_applicable"
  output_requirements_baseline: "srs"
  phase: "specification"
  status: "confirmed"
  creation_method: "generate"
  author: human user
  generate: AI Model
  owner_role: "system-analyst"
  created: "2026-09-09"
  updated: "2026-09-09"
refs:
  objective: "docs/formulation/objectives/o01-frontend-style-conformance.md"
  artifact: "docs/specs/srs.md"
  interview:
    - "docs/workflow/interviews/i05-i01-frontend-style-conformance.md"
    - "docs/workflow/interviews/i06-o01-frontend-style-conformance.md"
  impact_report: null
  upstream:
    - "docs/formulation/goals/g01-frontend-style-conformance.md"
    - "docs/formulation/intents/i01-frontend-style-conformance.md"
    - "docs/formulation/objectives/o01-frontend-style-conformance.md"
  source_artifacts: []
  primary: "docs/formulation/objectives/o01-frontend-style-conformance.md"
  related:
    - "docs/design/components.html"
    - "docs/design/dark/_dark.css"
    - "docs/design/personal_settings.html"
    - "docs/design/ar/login.html"
relations:
  depends_on:
    - "docs/formulation/objectives/o01-frontend-style-conformance.md"
    - "docs/workflow/interviews/i05-i01-frontend-style-conformance.md"
    - "docs/workflow/interviews/i06-o01-frontend-style-conformance.md"
  supersedes: []
  superseded_by: null
  derived_from: []
  merged_from: []
trace_ids:
  expected:
    - "FR-TOKEN-001"
    - "FR-TOKEN-002"
    - "FR-TOKEN-003"
    - "FR-LIGHT-001"
    - "FR-LIGHT-002"
    - "FR-DARK-001"
    - "FR-DARK-002"
    - "FR-TOGGLE-001"
    - "FR-TOGGLE-002"
    - "FR-TOGGLE-003"
    - "FR-STORE-001"
    - "FR-STORE-002"
    - "FR-RTL-001"
    - "FR-RTL-002"
    - "FR-FONT-001"
    - "FR-FONT-002"
    - "FR-FONT-003"
    - "FR-COMP-001"
    - "FR-COMP-002"
    - "FR-COMP-003"
    - "FR-COMP-004"
    - "FR-LOCALE-001"
    - "NFR-PERF-001"
    - "NFR-CSP-001"
    - "NFR-A11Y-001"
    - "NFR-MAINT-001"
    - "NFR-MAINT-002"
    - "CON-DESIGN-001"
    - "CON-CSS-001"
    - "CON-LOGIC-001"
    - "CON-FRAME-001"
    - "BA-CONTRACT-001"
---

# Boundary: srs — Frontend Style Conformance

> File name: `docs/workflow/boundaries/srs-b02-frontend-style-conformance.md`

## 1. Purpose

此 Boundary 控制 `docs/specs/srs.md` 的生成範圍，以 o01-frontend-style-conformance（confirmed）為唯一 Objective 上游。

SRS 將 React SPA 前端對齊 `docs/design/` HTML 設計契約所需的全部功能需求、非功能需求、限制條件與業務規則，轉為帶有穩定 Trace ID 的可測試規格，供下游 SDS、STS、task 規劃使用。

---

## 2. Scope

### In Scope

* CSS 自定義屬性 token 系統（light + dark 雙主題）
* 16 個設計畫面的 light theme 視覺符合
* 16 個設計畫面的 dark theme 視覺符合（Nocturne DS）
* 主題切換機制（Personal Settings segmented control）
* 主題偏好 localStorage 持久化
* RTL 雙向 layout（ar 語系，完整邏輯屬性實作）
* 字型載入策略（DM Sans 本機 bundle + Noto Sans CDN + 系統 fallback）
* 元件互動狀態（hover / active / disabled / loading / callout / form validation）
* 9 個語系的多語字型支援
* 響應式斷點（1040 / 820 / 720 / 520px）

### Out of Scope

* 後端 API 契約、資料 schema、業務邏輯
* 前端路由架構或狀態管理（除主題 localStorage 外）
* 新功能（16 個畫面範圍外）
* 第三方 UI library 選型
* 動態資料整合或 API mock
* `docs/design/` 設計檔案的任何修改
* 效能最佳化（Lighthouse / bundle size）、SEO、PWA
* Visual regression CI pipeline（屬 STS 範疇，o01 Open Q5 待定）
* SDS、STS、CAS、CIS、CSS 規格內容

---

## 3. Constraints

| Type   | Constraint |
| ------ | ---------- |
| Source | Objective o01（confirmed）is the sole scope authority；design files are read-only |
| Baseline | requirements_baseline: srs；不得引用 role-split（SFR/SNFR/SBA）trace prefix |
| Scope | No requirement may be introduced without support from o01, i05, i06, or confirmed g01/i01 |
| Solution neutrality | Requirements must state WHAT, not HOW（無架構決策、無程式碼結構） |

---

## 4. Inputs

| Artifact | Required use |
| --- | --- |
| Objective o01 | 16-screen scope，22 success criteria，constraints，open questions 狀態 |
| Interview i05 | 確認 light+dark 同一 Objective、完整 RTL（logical properties）、單一 o01 |
| Interview i06 | 確認字型載入策略（DM Sans bundle + Noto Sans CDN）、localStorage 持久化規格 |
| Goal g01 | token reference、design file inventory、confirmed decisions |
| Intent i01 | known constraints、unknowns 清單（context） |
| Impact report | not available |

---

## 5. Expected Output

| Output | Path | Trace IDs | Acceptance condition |
| --- | --- | --- | --- |
| SRS artifact | `docs/specs/srs.md` | FR-TOKEN-001～003，FR-LIGHT-001～002，FR-DARK-001～002，FR-TOGGLE-001～003，FR-STORE-001～002，FR-RTL-001～002，FR-FONT-001～003，FR-COMP-001～004，FR-LOCALE-001，NFR-PERF-001，NFR-CSP-001，NFR-A11Y-001，NFR-MAINT-001～002，CON-DESIGN-001，CON-CSS-001，CON-LOGIC-001，CON-FRAME-001，BA-CONTRACT-001 | All 32 trace IDs present；每條需求含 TITLE / DESCRIPTION / RATIONALE / ACCEPTANCE_CRITERIA；refs.objective and refs.boundary preserved |

---

## 6. Traceability Rules

* Preserve `refs.objective: docs/formulation/objectives/o01-frontend-style-conformance.md`.
* Preserve `refs.boundary: docs/workflow/boundaries/srs-b02-frontend-style-conformance.md` in `docs/specs/srs.md`.
* Preserve `refs.interview` for i05 and i06 in `docs/specs/srs.md`.
* Record upstream dependencies in `refs.upstream` and `relations.depends_on`.
* All expected Trace IDs must appear in the SRS; no additional prefix may be introduced without amending this Boundary.
* Trace IDs must not be reused; each ID maps to exactly one atomic requirement.

### 6.1 Expected Trace IDs

Functional:

* `FR-TOKEN-001` `FR-TOKEN-002` `FR-TOKEN-003`
* `FR-LIGHT-001` `FR-LIGHT-002`
* `FR-DARK-001` `FR-DARK-002`
* `FR-TOGGLE-001` `FR-TOGGLE-002` `FR-TOGGLE-003`
* `FR-STORE-001` `FR-STORE-002`
* `FR-RTL-001` `FR-RTL-002`
* `FR-FONT-001` `FR-FONT-002` `FR-FONT-003`
* `FR-COMP-001` `FR-COMP-002` `FR-COMP-003` `FR-COMP-004`
* `FR-LOCALE-001`

Non-functional:

* `NFR-PERF-001`
* `NFR-CSP-001`
* `NFR-A11Y-001`
* `NFR-MAINT-001` `NFR-MAINT-002`

Constraints:

* `CON-DESIGN-001`
* `CON-CSS-001`
* `CON-LOGIC-001`
* `CON-FRAME-001`

Business rules:

* `BA-CONTRACT-001`

---

## 7. Open Questions

| # | Question | Owner | Status |
| --- | --- | --- | --- |
| 1 | Gap 規模：現行前端樣式與設計差異範圍（需 gap analysis） | AI | open — task 開始前 |
| 2 | 現有 CSS 架構：CSS Modules / global / Tailwind 混用？影響 token 導入策略 | AI | open — t01 task |
| 3 | Visual regression testing：是否引入 Playwright 截圖比對？ | human | open — STS 規格時 |

---

## 8. Confirmation

**Confirmed by:** generate（auto-confirmed at generation time per boundary creation_method: generate）
**Confirmed at:** 2026-09-09

> Signature: Generated from confirmed o01 + i05 + i06；no human-owned open questions remain for SRS generation.

---

## 9. Change Control

此 Boundary 由 `/adc-generate srs` 自動建立（creation_method: generate）。
若 o01 成功條件調整、i05/i06 答案修訂，或 SRS trace ID 新增/移除，需更新此 Boundary 並將 `docs/specs/srs.md` 標記為待重新審查。
已確認的 Boundary 不得靜默擴展；任何 scope 變更須以 `/adc-review srs` 記錄。
