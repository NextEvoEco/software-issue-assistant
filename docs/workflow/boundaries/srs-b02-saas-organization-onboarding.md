---
meta:
  type: boundary
  id: "srs-b02-saas-organization-onboarding"
  title: "SRS Boundary: SaaS Organization Onboarding"
  target: "srs"
  operation: "specification"
  requirements_baseline: "srs"
  input_requirements_baseline: "not_applicable"
  output_requirements_baseline: "srs"
  phase: "specification"
  status: "draft"
  creation_method: "generate"
  author: human user
  generate: AI Model
  owner_role: "system-analyst"
  created: "2026-08-13"
  updated: "2026-08-13"
refs:
  objective: "docs/formulation/objectives/o02-saas-organization-onboarding.md"
  artifact: "docs/specs/srs.md"
  interview: "docs/workflow/interviews/i02-o02-saas-organization-onboarding.md"
  impact_report: ""
  upstream:
    - "docs/formulation/goals/g02-saas-organization-onboarding.md"
    - "docs/formulation/intents/i02-saas-organization-onboarding.md"
  source_artifacts: []
  primary: "docs/formulation/objectives/o02-saas-organization-onboarding.md"
  related:
    - "docs/design/README.md"
    - "docs/design/user_management.html"
    - "docs/engineering/stack.md"
relations:
  depends_on:
    - "docs/formulation/objectives/o02-saas-organization-onboarding.md"
  supersedes: []
  superseded_by: null
  derived_from: []
  merged_from: []
trace_ids:
  expected:
    - "FR-ORG-*"
    - "FR-AUTH-*"
    - "FR-USER-*"
    - "FR-PROD-*"
    - "NFR-SEC-*"
    - "NFR-PERF-*"
    - "BA-QUOTA-*"
    - "BA-ROLE-*"
---

# Boundary: SRS — SaaS Organization Onboarding

> File name: `docs/workflow/boundaries/srs-b02-saas-organization-onboarding.md`

## 1. Purpose

此 Boundary 控制 SRS（軟體需求規格）的產生範圍，涵蓋 SaaS 組織上線功能。SRS 應包括組織申請、admin 管理、成員邀請、註冊流程和產品建立等功能需求，以及安全性、效能等非功能需求。

此 Boundary 確保 SRS 保持在目標定義的範圍內，不擴大到設計、實作或測試階段。

---

## 2. Scope

### In Scope

* 組織申請流程的功能需求
* 第一位 admin 建立的自動化要求
* 單一 admin 強制執行的業務規則
* 成員邀請和待確認狀態的功能需求
* 成員計數和 3 名上限的配額強制規則
* 註冊電子郵件和 URL 的生命週期管理（有效期限、重新寄送、失效機制）
* Email 全域唯一識別符的要求
* 產品建立和組織範圍隔離的業務規則
* 用戶管理介面相關的功能需求
* 相應的非功能需求（安全性、效能、可靠性、可用性）
* 介面需求（UI、API、資料介面）

### Out of Scope

* 系統設計和架構決定（SDS 的職責）
* 實作細節、程式碼結構、技術棧選擇（CIS/CSS 的職責）
* 完整的測試案例集和測試策略（STS 的職責）
* 計費、付款和訂閱邏輯
* 企業級 RBAC 和稽核功能
* RAG、BYOK 和其他下游功能的技術實作

---

## 3. Constraints

| Type          | Constraint                                                                  |
| ------------- | --------------------------------------------------------------------------- |
| Business      | 遵守目標中定義的業務規則（單一 admin、3 名成員上限、角色限制）             |
| Technical     | 尊重 `docs/engineering/stack.md` 中已確認的技術基線               |
| Product       | Email 全域唯一，待確認狀態名稱預設為 `pending_registration`          |
| Traceability  | 所有需求應有唯一的 Trace ID（FR-*、NFR-*、BA-* 前綴）                 |
| Scope         | 不超出目標的範圍邊界；有疑義時應標註為開放問題              |

---

## 4. Inputs

| Artifact          | Required use                                                          |
| ----------------- | --------------------------------------------------------------------- |
| Objective         | 定義交付邊界、成功準則和開放問題                                      |
| Interview record  | 澄清的決定（使用者組織綁定、成員配額、URL 有效期管理）              |
| Goal & Intent     | 提供產品背景和需求動機                                                |
| Design reference  | `docs/design/README.md` 和 `user_management.html` 的 UI 參考（如適用） |
| Engineering ref   | `docs/engineering/stack.md` 的技術基線                               |

---

## 5. Expected Output

| Output            | Path                  | Trace IDs         | Acceptance condition                                                      |
| ----------------- | --------------------- | ----------------- | ------------------------------------------------------------------------- |
| SRS 主要工件      | `docs/specs/srs.md`   | FR-*、NFR-*、BA-* | 所有需求可追溯到目標；範圍遵守此 Boundary；無設計或實作細節              |

---

## 6. Traceability Rules

* 保留 `refs.objective` 和 `refs.interview`
* 在目標工件中記錄 `refs.artifact: docs/specs/srs.md`
* 記錄所有上游依賴於 `refs.upstream`
* 每個需求必須有穩定的 Trace ID（例如 `FR-ORG-001`、`BA-QUOTA-001`）
* Trace ID 必須在此 Boundary 允許的前綴範圍內
* 不引入超出目標支援的需求或決定

### 6.1 Expected Trace IDs

* `FR-ORG-*`：組織管理功能需求
* `FR-AUTH-*`：驗證和授權相關需求
* `FR-USER-*`：使用者管理和邀請相關需求
* `FR-PROD-*`：產品管理相關需求
* `NFR-SEC-*`：安全性非功能需求
* `NFR-PERF-*`：效能非功能需求
* `BA-QUOTA-*`：配額和限制的業務規則
* `BA-ROLE-*`：角色和權限的業務規則

---

## 7. Open Questions

| #   | Question                                    | Owner        | Status   |
| --- | ------------------------------------------- | ------------ | -------- |
| 1   | 待確認狀態的具體名稱是否確定為 `pending_registration`？ | Product      | open     |
| 2   | 待確認使用者在 admin UI 中應有哪些操作（刪除、重新寄送等）？ | Product/SRS  | open     |
| 3   | 設計檔案的權威性（UI 模型）是否已確定？        | Design/SRS   | open     |

---

## 8. Confirmation

**Status:** draft

此 Boundary 為草稿狀態，將在 SRS 產生時應用。待 SRS 生成並審核後，可標記為 confirmed。

**Notes:**
- 此 Boundary 由 SRS 產生技能的內部 Boundary 解析器自動建立
- 遵循 `.adc/templates/workflow/boundary.md` 結構
- 開放問題應在 SRS 層級進行澄清或標註

---

## 9. Change Control

此 Boundary 由產生技能建立。若 SRS 審核發現範圍偏移或需求超出此 Boundary，應更新此 Boundary 或 SRS，並標記受影響的工件待審核。
