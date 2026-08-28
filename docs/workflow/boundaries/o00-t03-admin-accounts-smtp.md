---
meta:
  type: boundary
  id: "o00-t03-admin-accounts-smtp"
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
  artifact: "docs/workflow/tasks/o00/t03-admin-accounts-smtp.md"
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
  primary: "docs/workflow/tasks/o00/t03-admin-accounts-smtp.md"
  related:
    - "docs/specs/sts.md"
    - "docs/design/user_management.html"
    - "docs/design/audit_log.html"
    - "docs/design/smtp_settings.html"
relations:
  depends_on:
    - "docs/workflow/boundaries/o00-t02-authentication-access-control.md"
  supersedes: []
  superseded_by: null
  derived_from: []
  merged_from: []
trace_ids:
  expected:
    - "FR-AUTH-006"
    - "FR-AUTH-007"
    - "FR-AUTH-008"
    - "FR-AUTH-009"
    - "FR-AUTH-010"
    - "NFR-SEC-002"
---

# 邊界：o00-t03-admin-accounts-smtp

> 檔案名稱：`docs/workflow/boundaries/o00-t03-admin-accounts-smtp.md`

## 1. 目的

本 Execution Task Boundary 控制 Task T03 的原始碼、測試碼、設定與驗證 evidence——管理員
帳號列表/建立/管理、稽核日誌，以及 SMTP 設定/通知。本 Boundary 不控制、也不修訂任何
specification Boundary。

## 2. 範圍

### 範圍內

* 依任務檔範圍實作 `FR-AUTH-006`–`010` 的原始碼。
* `STS-TC-INT-002`、`STS-TC-E2E-002`，以及 `STS-TC-INT-001` 帳號/角色變更稽核部分的測試碼。
* 記錄 T03 建構與驗證內容的 evidence。

### 範圍外

* 登入/登出/session 機制本身（T02）。
* 任何 specification 或 specification Boundary 內容。

## 3. 約束

| 類型          | 約束                                                       |
| ------------- | ---------------------------------------------------------- |
| Task identity | 只控制 Task T03。                                          |
| Dependency    | 需先滿足 T02 的 Boundary。                                 |
| Security      | 稽核日誌僅限 admin；SMTP credential 不得透過一般讀取暴露。 |
| Confirmation  | 未經明確人工確認，不得標記為 confirmed。                   |

## 4. 輸入

| Artifact              | 必要用途                                                                                                                          |
| --------------------- | --------------------------------------------------------------------------------------------------------------------------------- |
| Task definition       | `docs/workflow/tasks/o00/t03-admin-accounts-smtp.md`                                                                              |
| SRS                   | `FR-AUTH-006`–`010`、`NFR-SEC-002`                                                                                                |
| SDS / CAS / CIS / CSS | `SDS-CMP-003`、`SDS-INT-004`、`SDS-ERR-001`、`CAS-MOD-004`、`CAS-INT-003`、`CAS-CON-005`、`DC-AUTH-002`、`PK-BE-004`、`FL-BE-004` |
| STS                   | `STS-TC-INT-002`、`STS-TC-E2E-002`、`STS-TC-INT-001`（稽核部分）                                                                  |
| UI 設計               | `docs/design/user_management.html`、`docs/design/audit_log.html`、`docs/design/smtp_settings.html`                                |

## 5. 預期輸出

| 輸出     | 路徑                                                                                  | Trace IDs                          | 驗收條件                         |
| -------- | ------------------------------------------------------------------------------------- | ---------------------------------- | -------------------------------- |
| 原始碼   | `src/backend/app/{services,domain,adapters,persistence}/`、`src/frontend/features/admin/` | `FR-AUTH-006`–`010`、`NFR-SEC-002` | 符合任務的 Acceptance Criteria。 |
| 測試碼   | 依未來 CSS 核准的測試佈局並置                                                         | `STS-TC-INT-002`、`STS-TC-E2E-002` | 產生的測試通過。                 |
| Evidence | `docs/workflow/evidence/o00-t03-admin-accounts-smtp.md`                               | n/a                                | 依 evidence 範本。               |

## 6. 追溯規則

* 保留 `refs.objective` 與到任務計畫的連結。
* 每個列出的 SRS Trace ID 都必須被產生的原始碼與測試碼實際驗證。
* 延伸而非重複定義 T02 已建立的稽核事件 contract。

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

若 SRS admin/SMTP 需求、SDS、CAS 或 CIS 相關項目有變更，本 Boundary 與其任務必須 review。
