---
meta:
  type: boundary
  id: "o00-t07-feedback-knowledge-enrichment"
  target: "task"
  operation: "execution"
  requirements_baseline: "srs"
  input_requirements_baseline: "srs"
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
  artifact: "docs/workflow/tasks/o00/t07-feedback-knowledge-enrichment.md"
  interview: null
  impact_report: null
  upstream:
    - "docs/workflow/tasks/o00/plan.md"
    - "docs/workflow/tasks/o00/t06-problem-trace-search-answer.md"
    - "docs/specs/srs.md"
    - "docs/specs/sds.md"
    - "docs/specs/cas.md"
    - "docs/specs/cis.md"
    - "docs/specs/css.md"
  source_artifacts: []
  primary: "docs/workflow/tasks/o00/t07-feedback-knowledge-enrichment.md"
  related:
    - "docs/specs/sts.md"
    - "docs/design/chat_history.html"
    - "docs/design/feedback_history.html"
relations:
  depends_on:
    - "docs/workflow/boundaries/o00-t06-problem-trace-search-answer.md"
  supersedes: []
  superseded_by: null
  derived_from: []
  merged_from: []
trace_ids:
  expected:
    - "FR-FEEDBACK-001"
    - "FR-FEEDBACK-002"
    - "FR-FEEDBACK-003"
    - "FR-FEEDBACK-004"
    - "FR-FEEDBACK-005"
    - "FR-FEEDBACK-006"
    - "FR-FEEDBACK-007"
    - "FR-FEEDBACK-008"
    - "BA-FEEDBACK-001"
---

# 邊界：o00-t07-feedback-knowledge-enrichment

> 檔案名稱：`docs/workflow/boundaries/o00-t07-feedback-knowledge-enrichment.md`

## 1. 目的

本 Execution Task Boundary 控制 Task T07 的原始碼、測試碼、設定與驗證 evidence——回饋、
AI 自評與 New Issue 補充。本 Boundary 不控制、也不修訂任何 specification Boundary。

## 2. 範圍

### 範圍內

* 依任務檔範圍實作 `FR-FEEDBACK-001`–`008` 的原始碼。
* `STS-TC-UNIT-006`、`STS-TC-INT-005`、`STS-TC-E2E-005`（由回饋衍生的部分）與
  `STS-TC-E2E-006` 的測試碼。
* 記錄 T07 建構與驗證內容的 evidence。

### 範圍外

* 被評分/補充的答案本身（T06，本任務作為依賴消費它）。
* 重建擷取/索引（T05）；本任務只把已驗證的 New Issue 記錄交接給既有管線。
* 任何 specification 或 specification Boundary 內容。

## 3. 約束

| 類型          | 約束                                                                              |
| ------------- | --------------------------------------------------------------------------------- |
| Task identity | 只控制 Task T07。                                                                 |
| Dependency    | 需先滿足 T06 的 Boundary。                                                        |
| Scope         | New Issue 欄位限定為 15 個 Problem Trace 欄位，加上來源查詢、相關答案與連結證據。 |
| Confirmation  | 未經明確人工確認，不得標記為 confirmed。                                          |

## 4. 輸入

| Artifact              | 必要用途                                                                                                  |
| --------------------- | --------------------------------------------------------------------------------------------------------- |
| Task definition       | `docs/workflow/tasks/o00/t07-feedback-knowledge-enrichment.md`                                            |
| SRS                   | `FR-FEEDBACK-001`–`008`、`BA-FEEDBACK-001`                                                                |
| SDS / CAS / CIS / CSS | `SDS-CMP-009`、`SDS-FLOW-004`、`CAS-MOD-007`、`DC-FEEDBACK-001/002`、`CL-FEEDBACK-001`、`FN-FEEDBACK-001` |
| STS                   | `STS-TC-UNIT-006`、`STS-TC-INT-005`、`STS-TC-E2E-005`（回饋部分）、`STS-TC-E2E-006`                       |
| UI 設計               | `docs/design/chat_history.html`、`docs/design/feedback_history.html`                                      |

## 5. 預期輸出

| 輸出     | 路徑                                                                | Trace IDs                                             | 驗收條件                         |
| -------- | ------------------------------------------------------------------- | ----------------------------------------------------- | -------------------------------- |
| 原始碼   | `src/backend/app/{services,domain}/`、`src/frontend/features/feedback/` | `FR-FEEDBACK-001`–`008`、`BA-FEEDBACK-001`            | 符合任務的 Acceptance Criteria。 |
| 測試碼   | 依未來 CSS 核准的測試佈局並置                                       | `STS-TC-UNIT-006`、`STS-TC-INT-005`、`STS-TC-E2E-006` | 產生的測試通過。                 |
| Evidence | `docs/workflow/evidence/o00-t07-feedback-knowledge-enrichment.md`   | n/a                                                   | 依 evidence 範本。               |

## 6. 追溯規則

* 保留 `refs.objective` 與到任務計畫的連結。
* 每個列出的 SRS Trace ID 都必須被產生的原始碼與測試碼實際驗證。
* `STS-TC-E2E-005` 與 T06 共用；本 Boundary 只負責由回饋衍生的部分。

## 7. 未決問題

| #   | 問題 | Owner            | 狀態     |
| --- | ---- | ---------------- | -------- |
| 1   | 無。 | Delivery Planner | resolved |

## 8. 確認

**Confirmed by:** user
**Confirmed at:** 2026-08-28

> Signature: 透過互動式對話明確選擇確認——與 T01 同一批一次性確認，使用者同意本 Boundary
> 的範圍與內容維持不變，可以開始執行（待其 depends_on 的上游任務完成後）。所有 source
> path 已依使用者要求更新為單一 `src/` root 下的 `src/frontend/`、`src/backend/`（同步
> 更新 CSS v0.1.2）。

## 9. 變更控制

若 SRS Feedback 需求、SDS、CAS 或 CIS 相關項目有變更，本 Boundary 與其任務必須 review。
