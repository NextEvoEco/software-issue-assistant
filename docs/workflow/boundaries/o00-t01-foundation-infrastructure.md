---
meta:
  type: boundary
  id: "o00-t01-foundation-infrastructure"
  target: "task"
  operation: "execution"
  requirements_baseline: "not_applicable"
  input_requirements_baseline: "not_applicable"
  output_requirements_baseline: "not_applicable"
  phase: "implementation"
  status: "confirmed"
  creation_method: "plan"
  author: human user
  generate: AI Model
  owner_role: "delivery-planner"
  created: "2026-08-27"
  updated: "2026-08-27"
refs:
  objective: "docs/formulation/objectives/o00-software-issue-assistant-product-baseline.md"
  artifact: "docs/workflow/tasks/o00/t01-foundation-infrastructure.md"
  interview: null
  impact_report: null
  upstream:
    - "docs/workflow/tasks/o00/plan.md"
    - "docs/specs/cas.md"
    - "docs/specs/cis.md"
    - "docs/specs/css.md"
  source_artifacts: []
  primary: "docs/workflow/tasks/o00/t01-foundation-infrastructure.md"
  related:
    - "docs/specs/srs.md"
    - "docs/specs/sds.md"
    - "docs/specs/sts.md"
    - "docs/design/components.html"
relations:
  depends_on: []
  supersedes: []
  superseded_by: null
  derived_from: []
  merged_from: []
trace_ids:
  expected: []
---

# 邊界：o00-t01-foundation-infrastructure

> 檔案名稱：`docs/workflow/boundaries/o00-t01-foundation-infrastructure.md`

## 1. 目的

本 Execution Task Boundary 控制 Task T01 的原始碼、測試碼、設定與驗證 evidence——建立
前後端 application shell 與後續每個任務都依賴的 infrastructure adapter 邊界（SQLite、
local file storage、ChromaDB、OpenAI API、SMTP）。本 Boundary 不控制、也不修訂任何
specification Boundary。

## 2. 範圍

### 範圍內

* `src/frontend/app/`、`src/backend/app/api/`、`src/backend/app/domain/`、`src/backend/app/services/`、
  `src/backend/app/adapters/`、`src/backend/app/persistence/` 在任務檔所描述之 scaffold 層級的原始碼。
* 驗證分層與 adapter 邊界的測試碼（`STS-TC-INT-007`、`STS-TC-INT-008`）。
* 讓前端 build 與後端 app 能在本地執行所需的設定。
* 記錄 T01 建構與驗證內容的 evidence。

### 範圍外

* T02–T07 所屬的任何 feature 行為。
* 任何 specification 或 specification Boundary 內容——本 Boundary 絕不修訂
  `docs/specs/*.md` 或其 Boundary。
* CI/CD、部署或容器化設定。

## 3. 約束

| 類型          | 約束                                                                                                                                                     |
| ------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Task identity | 只控制 Task T01；不得挪用來規劃或修訂 specification Boundary。                                                                                           |
| Stack         | 依 CAS 規定，必須保留 React + TypeScript SPA、Python 3.12 + FastAPI、SQLite、ChromaDB、OpenAI API、JWT-ready session scaffold、使用者自配 SMTP。         |
| Layering      | 依 CAS `CAS-ARCH-003` 與 CSS 的套件結構，必須保留 UI / API-application-service / domain-workflow / persistence-retrieval / external-adapter 的依賴方向。 |
| Confirmation  | 未經明確人工確認，不得標記為 confirmed。                                                                                                                 |

## 4. 輸入

| Artifact        | 必要用途                                                                                                                    |
| --------------- | --------------------------------------------------------------------------------------------------------------------------- |
| Task definition | `docs/workflow/tasks/o00/t01-foundation-infrastructure.md`——Purpose、Scope、Must/Must Not、Acceptance Criteria、Test Plan。 |
| CAS             | 分層與 adapter 隔離的架構護欄。                                                                                             |
| CIS             | Boundary-first foundation 的概念指引（`DC-FOUND-001`、`DC-FOUND-002`）。                                                    |
| CSS             | 需要照字面實作的規劃套件/檔案結構。                                                                                         |
| STS             | 需要滿足的測試規格 `STS-TC-INT-007`、`STS-TC-INT-008`。                                                                     |

## 5. 預期輸出

| 輸出     | 路徑                                                                           | Trace IDs                                         | 驗收條件                                           |
| -------- | ------------------------------------------------------------------------------ | ------------------------------------------------- | -------------------------------------------------- |
| 原始碼   | `src/frontend/app/`、`src/backend/app/{api,domain,services,adapters,persistence}/` | n/a（結構性任務，非 specification Trace ID 目標） | 符合任務的 Acceptance Criteria；前後端都能開機。   |
| 測試碼   | 依未來 CSS 核准的測試佈局並置                                                  | `STS-TC-INT-007`、`STS-TC-INT-008`                | 產生的測試驗證分層與 adapter 邊界並通過。          |
| Evidence | `docs/workflow/evidence/o00-t01-foundation-infrastructure.md`                  | n/a                                               | 依 evidence 範本記錄變更檔案、新增行為與測試結果。 |

## 6. 追溯規則

* 保留 `refs.objective` 與到 `docs/workflow/tasks/o00/plan.md` 的連結。
* 保留衍生本任務的 CAS/CIS/CSS/STS 參照。
* 本 Boundary 不帶有 specification 層級的 Trace ID（`trace_ids.expected` 刻意留空）；
  其驗收基礎直接來自任務檔的 Acceptance Criteria 與 Test Plan。
* CAS、CIS 或 CSS 中影響基礎分層的任何變更，都需要 review 本 Boundary 與其任務。

## 7. 未決問題

| #   | 問題                                                    | Owner            | 狀態     |
| --- | ------------------------------------------------------- | ---------------- | -------- |
| 1   | 無。本任務的範圍完全來自已核准的 CAS/CIS/CSS/STS 內容。 | Delivery Planner | resolved |

## 8. 確認

**Confirmed by:** user
**Confirmed at:** 2026-08-27

> Signature: 透過互動式對話明確選擇確認——使用者同意本 Boundary 的範圍與內容維持不變，T01
> 可以開始執行。Objective o00 本身已於同一次確認中一併簽署（見
> `docs/formulation/objectives/o00-software-issue-assistant-product-baseline.md` §7），
> engineering baseline blocker 已由 `docs/formulation/objectives/o01-engineering-baseline.md`
> 解除。確認後、T01 執行前，發現並補上 `docs/design/components.html`（已被 SRS/Objective/SRS
> Boundary 引用、但先前遺漏未列入本任務 Inputs 的共用元件視覺目錄）；此為確認範圍內容的小幅
> 修正，不影響已簽署的範圍決策本身。另依使用者明確要求，把 source root 從並列的
> `frontend/`、`backend/` 改為單一 `src/` 之下的 `src/frontend/`、`src/backend/`（同步更新
> CSS v0.1.2），本任務的 Inputs/Outputs path 已同步修正。

## 9. 變更控制

若 CAS、CIS、CSS 或任務計畫的依賴順序有影響 T01 範圍的變更，本 Boundary 與其任務檔必須
標記為需要 review。
