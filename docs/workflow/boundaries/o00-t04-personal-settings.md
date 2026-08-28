---
meta:
  type: boundary
  id: "o00-t04-personal-settings"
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
  artifact: "docs/workflow/tasks/o00/t04-personal-settings.md"
  interview: null
  impact_report: null
  upstream:
    - "docs/workflow/tasks/o00/plan.md"
    - "docs/workflow/tasks/o00/t02-authentication-access-control.md"
    - "docs/specs/srs.md"
    - "docs/specs/sds.md"
    - "docs/specs/cas.md"
    - "docs/specs/cis.md"
    - "docs/specs/css.md"
  source_artifacts: []
  primary: "docs/workflow/tasks/o00/t04-personal-settings.md"
  related:
    - "docs/specs/sts.md"
    - "docs/design/personal_settings.html"
relations:
  depends_on:
    - "docs/workflow/boundaries/o00-t02-authentication-access-control.md"
  supersedes: []
  superseded_by: null
  derived_from: []
  merged_from: []
trace_ids:
  expected:
    - "FR-SETTINGS-001"
    - "FR-SETTINGS-002"
    - "FR-SETTINGS-003"
    - "FR-SETTINGS-004"
    - "FR-SETTINGS-005"
    - "FR-SETTINGS-006"
    - "FR-SETTINGS-007"
    - "NFR-USE-002"
---

# 邊界：o00-t04-personal-settings

> 檔案名稱：`docs/workflow/boundaries/o00-t04-personal-settings.md`

## 1. 目的

本 Execution Task Boundary 控制 Task T04 的原始碼、測試碼、設定與驗證 evidence——個人設定
與偏好。本 Boundary 不控制、也不修訂任何 specification Boundary。

## 2. 範圍

### 範圍內

* 依任務檔範圍實作 `FR-SETTINGS-001`–`007` 的原始碼。
* `STS-TC-UNIT-003` 與 `STS-TC-E2E-003` 的測試碼。
* 記錄 T04 建構與驗證內容的 evidence。

### 範圍外

* 身份驗證/session 機制（T02）與管理員帳號管理（T03）。
* 任何 specification 或 specification Boundary 內容。

## 3. 約束

| 類型          | 約束                                                      |
| ------------- | --------------------------------------------------------- |
| Task identity | 只控制 Task T04。                                         |
| Dependency    | 需先滿足 T02 的 Boundary。                                |
| Privacy       | 每個設定操作都必須在後端邊界強制 current-user ownership。 |
| Confirmation  | 未經明確人工確認，不得標記為 confirmed。                  |

## 4. 輸入

| Artifact              | 必要用途                                                                                                   |
| --------------------- | ---------------------------------------------------------------------------------------------------------- |
| Task definition       | `docs/workflow/tasks/o00/t04-personal-settings.md`                                                         |
| SRS                   | `FR-SETTINGS-001`–`007`、`NFR-USE-002`                                                                     |
| SDS / CAS / CIS / CSS | `SDS-CMP-004`、`SDS-XCUT-004`、`CAS-MOD-001/002`、`DC-SETTINGS-001`、`PK-FE-002`、`FL-FE-002`、`PK-BE-003` |
| STS                   | `STS-TC-UNIT-003`、`STS-TC-E2E-003`                                                                        |
| UI 設計               | `docs/design/personal_settings.html`                                                                       |

## 5. 預期輸出

| 輸出     | 路徑                                                       | Trace IDs                              | 驗收條件                         |
| -------- | ---------------------------------------------------------- | -------------------------------------- | -------------------------------- |
| 原始碼   | `src/backend/app/services/`、`src/frontend/features/settings/` | `FR-SETTINGS-001`–`007`、`NFR-USE-002` | 符合任務的 Acceptance Criteria。 |
| 測試碼   | 依未來 CSS 核准的測試佈局並置                              | `STS-TC-UNIT-003`、`STS-TC-E2E-003`    | 產生的測試通過。                 |
| Evidence | `docs/workflow/evidence/o00-t04-personal-settings.md`      | n/a                                    | 依 evidence 範本。               |

## 6. 追溯規則

* 保留 `refs.objective` 與到任務計畫的連結。
* 每個列出的 SRS Trace ID 都必須被產生的原始碼與測試碼實際驗證。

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

若 SRS Settings 需求、SDS、CAS 或 CIS 相關項目有變更，本 Boundary 與其任務必須 review。
