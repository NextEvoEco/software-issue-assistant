---
meta:
  type: boundary
  id: "o00-t05-file-upload-management"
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
  artifact: "docs/workflow/tasks/o00/t05-file-upload-management.md"
  interview: null
  impact_report: null
  upstream:
    - "docs/workflow/tasks/o00/plan.md"
    - "docs/workflow/tasks/o00/t01-foundation-infrastructure.md"
    - "docs/workflow/tasks/o00/t02-authentication-access-control.md"
    - "docs/specs/srs.md"
    - "docs/specs/sds.md"
    - "docs/specs/cas.md"
    - "docs/specs/cis.md"
    - "docs/specs/css.md"
  source_artifacts: []
  primary: "docs/workflow/tasks/o00/t05-file-upload-management.md"
  related:
    - "docs/specs/sts.md"
    - "docs/design/file_upload.html"
    - "docs/design/file_list.html"
relations:
  depends_on:
    - "docs/workflow/boundaries/o00-t01-foundation-infrastructure.md"
    - "docs/workflow/boundaries/o00-t02-authentication-access-control.md"
  supersedes: []
  superseded_by: null
  derived_from: []
  merged_from: []
trace_ids:
  expected:
    - "FR-FILES-001"
    - "FR-FILES-002"
    - "FR-FILES-003"
    - "FR-FILES-004"
    - "FR-FILES-005"
    - "FR-FILES-006"
    - "FR-FILES-007"
    - "FR-FILES-008"
    - "NFR-PERF-001"
    - "NFR-USE-001"
    - "CON-DATA-001"
---

# 邊界：o00-t05-file-upload-management

> 檔案名稱：`docs/workflow/boundaries/o00-t05-file-upload-management.md`

## 1. 目的

本 Execution Task Boundary 控制 Task T05 的原始碼、測試碼、設定與驗證 evidence——檔案
上傳、Problem Trace 擷取與檔案管理。本 Boundary 不控制、也不修訂任何 specification
Boundary。

## 2. 範圍

### 範圍內

* 依任務檔範圍實作 `FR-FILES-001`–`008` 的原始碼。
* `STS-TC-UNIT-004`、`STS-TC-INT-003`、`STS-TC-INT-006`（檔案保留部分）與 `STS-TC-E2E-004`
  的測試碼。
* 記錄 T05 建構與驗證內容的 evidence。

### 範圍外

* 消費這些證據的搜尋/consultation 與答案產生（T06）。
* Feedback 與 New Issue 建立（T07）。
* 任何 specification 或 specification Boundary 內容。

## 3. 約束

| 類型          | 約束                                                    |
| ------------- | ------------------------------------------------------- |
| Task identity | 只控制 Task T05。                                       |
| Dependency    | 需先滿足 T01 與 T02 兩個 Boundary。                     |
| Retention     | 軟刪除附 30 天可恢復期；90 天後清除檔案內容與索引內容。 |
| Confirmation  | 未經明確人工確認，不得標記為 confirmed。                |

## 4. 輸入

| Artifact              | 必要用途                                                                                                                                                                             |
| --------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| Task definition       | `docs/workflow/tasks/o00/t05-file-upload-management.md`                                                                                                                              |
| SRS                   | `FR-FILES-001`–`008`、`NFR-PERF-001`、`NFR-USE-001`、`CON-DATA-001`                                                                                                                  |
| SDS / CAS / CIS / CSS | `SDS-CMP-005/006`、`SDS-FLOW-002/005`、`SDS-OPS-002`、`CAS-MOD-005`、`CAS-CON-005`、`CAS-INT-004`、`CAS-ASSURE-001`、`DC-FILE-001/002`、`DC-OPS-001`、`CL-FILES-001`、`FN-FILES-001` |
| STS                   | `STS-TC-UNIT-004`、`STS-TC-INT-003`、`STS-TC-INT-006`、`STS-TC-E2E-004`                                                                                                              |
| UI 設計               | `docs/design/file_upload.html`、`docs/design/file_list.html`                                                                                                                         |

## 5. 預期輸出

| 輸出     | 路徑                                                                                  | Trace IDs                                                               | 驗收條件                         |
| -------- | ------------------------------------------------------------------------------------- | ----------------------------------------------------------------------- | -------------------------------- |
| 原始碼   | `src/backend/app/{services,domain,adapters,persistence}/`、`src/frontend/features/files/` | `FR-FILES-001`–`008`、`NFR-PERF-001`、`NFR-USE-001`、`CON-DATA-001`     | 符合任務的 Acceptance Criteria。 |
| 測試碼   | 依未來 CSS 核准的測試佈局並置                                                         | `STS-TC-UNIT-004`、`STS-TC-INT-003`、`STS-TC-INT-006`、`STS-TC-E2E-004` | 產生的測試通過。                 |
| Evidence | `docs/workflow/evidence/o00-t05-file-upload-management.md`                            | n/a                                                                     | 依 evidence 範本。               |

## 6. 追溯規則

* 保留 `refs.objective` 與到任務計畫的連結。
* 每個列出的 SRS Trace ID 都必須被產生的原始碼與測試碼實際驗證。
* `STS-TC-INT-006` 與 T03 共用（稽核日誌保留的一半）；本 Boundary 只負責檔案內容/索引內容
  的一半。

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

若 SRS Files 需求、SDS、CAS 或 CIS 相關項目有變更，本 Boundary 與其任務必須 review。
