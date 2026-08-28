---
meta:
  type: boundary
  id: "o00-t06-problem-trace-search-answer"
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
  artifact: "docs/workflow/tasks/o00/t06-problem-trace-search-answer.md"
  interview: null
  impact_report: null
  upstream:
    - "docs/workflow/tasks/o00/plan.md"
    - "docs/workflow/tasks/o00/t05-file-upload-management.md"
    - "docs/specs/srs.md"
    - "docs/specs/sds.md"
    - "docs/specs/cas.md"
    - "docs/specs/cis.md"
    - "docs/specs/css.md"
  source_artifacts: []
  primary: "docs/workflow/tasks/o00/t06-problem-trace-search-answer.md"
  related:
    - "docs/specs/sts.md"
    - "docs/design/issue_trace_chat.html"
relations:
  depends_on:
    - "docs/workflow/boundaries/o00-t05-file-upload-management.md"
  supersedes: []
  superseded_by: null
  derived_from: []
  merged_from: []
trace_ids:
  expected:
    - "FR-SEARCH-001"
    - "FR-SEARCH-002"
    - "FR-SEARCH-003"
    - "FR-SEARCH-004"
    - "FR-SEARCH-005"
    - "FR-SEARCH-006"
    - "FR-SEARCH-007"
    - "FR-SEARCH-008"
    - "NFR-REL-001"
    - "BA-TRACE-001"
---

# 邊界：o00-t06-problem-trace-search-answer

> 檔案名稱：`docs/workflow/boundaries/o00-t06-problem-trace-search-answer.md`

## 1. 目的

本 Execution Task Boundary 控制 Task T06 的原始碼、測試碼、設定與驗證 evidence——Problem
Trace 搜尋、澄清與結構化答案。本 Boundary 不控制、也不修訂任何 specification Boundary。

## 2. 範圍

### 範圍內

* 依任務檔範圍實作 `FR-SEARCH-001`–`008` 的原始碼。
* `STS-TC-UNIT-005`、`STS-TC-INT-004` 與 `STS-TC-E2E-005` 的測試碼。
* 記錄 T06 建構與驗證內容的 evidence。

### 範圍外

* 檔案上傳/擷取/索引本身（T05，本任務作為依賴消費它）。
* 答案評分、回饋、AI 自評與 New Issue 建立（T07）。
* 任何 specification 或 specification Boundary 內容。

## 3. 約束

| 類型          | 約束                                     |
| ------------- | ---------------------------------------- |
| Task identity | 只控制 Task T06。                        |
| Dependency    | 需先滿足 T05 的 Boundary。               |
| Statelessness | 後端不得持久化一般對話歷史。             |
| Confirmation  | 未經明確人工確認，不得標記為 confirmed。 |

## 4. 輸入

| Artifact              | 必要用途                                                                                                                                                  |
| --------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Task definition       | `docs/workflow/tasks/o00/t06-problem-trace-search-answer.md`                                                                                              |
| SRS                   | `FR-SEARCH-001`–`008`、`NFR-REL-001`、`BA-TRACE-001`                                                                                                      |
| SDS / CAS / CIS / CSS | `SDS-CMP-007/008`、`SDS-FLOW-003`、`SDS-XCUT-002/003`、`CAS-MOD-006`、`CAS-CON-004`、`CAS-INT-002`、`DC-SEARCH-001/002`、`CL-SEARCH-001`、`FN-SEARCH-001` |
| STS                   | `STS-TC-UNIT-005`、`STS-TC-INT-004`、`STS-TC-E2E-005`                                                                                                     |
| UI 設計               | `docs/design/issue_trace_chat.html`                                                                                                                       |

## 5. 預期輸出

| 輸出     | 路徑                                                              | Trace IDs                                             | 驗收條件                         |
| -------- | ----------------------------------------------------------------- | ----------------------------------------------------- | -------------------------------- |
| 原始碼   | `src/backend/app/{services,domain}/`、`src/frontend/features/search/` | `FR-SEARCH-001`–`008`、`NFR-REL-001`、`BA-TRACE-001`  | 符合任務的 Acceptance Criteria。 |
| 測試碼   | 依未來 CSS 核准的測試佈局並置                                     | `STS-TC-UNIT-005`、`STS-TC-INT-004`、`STS-TC-E2E-005` | 產生的測試通過。                 |
| Evidence | `docs/workflow/evidence/o00-t06-problem-trace-search-answer.md`   | n/a                                                   | 依 evidence 範本。               |

## 6. 追溯規則

* 保留 `refs.objective` 與到任務計畫的連結。
* 每個列出的 SRS Trace ID 都必須被產生的原始碼與測試碼實際驗證。
* `STS-TC-E2E-005` 與 T07 由搜尋衍生的部分共用；本 Boundary 負責搜尋/答案/trace 的一半。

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

若 SRS Search 需求、SDS、CAS 或 CIS 相關項目有變更，本 Boundary 與其任務必須 review。
