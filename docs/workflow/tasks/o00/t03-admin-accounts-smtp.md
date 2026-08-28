---
meta:
  type: task
  id: "o00-t03-admin-accounts-smtp"
  title: "Admin Account Management and SMTP-Backed Notifications"
  track: "requirement"
  status: "completed"
  complexity: "M"
  estimated_duration: "尚未估算——目前為 planning phase"
  source: "srs + sds + cas + cis + css + sts"
  author: human user
  generate: AI Model
  created: "2026-08-27"
  updated: "2026-08-28"
  owner_role: "delivery-planner"
refs:
  goal: "docs/formulation/goals/g00-product-goals-roadmap.md"
  objective: "docs/formulation/objectives/o00-software-issue-assistant-product-baseline.md"
  requirements_baseline: "srs"
  specifications:
    - "docs/specs/srs.md"
    - "docs/specs/sds.md"
    - "docs/specs/sts.md"
    - "docs/specs/cas.md"
    - "docs/specs/cis.md"
    - "docs/specs/css.md"
  execution_boundary: "docs/workflow/boundaries/o00-t03-admin-accounts-smtp.md"
  evidence: "docs/workflow/evidence/o00-t03-admin-accounts-smtp.md"
  primary: "docs/specs/srs.md"
  related:
    - "docs/workflow/tasks/o00/plan.md"
    - "docs/design/user_management.html"
    - "docs/design/audit_log.html"
    - "docs/design/smtp_settings.html"
relations:
  depends_on:
    - "docs/workflow/tasks/o00/t02-authentication-access-control.md"
  supersedes: []
  superseded_by: null
---

# Task: 管理員帳號管理與 SMTP 通知

> 這是一個 Implementation Task。它的 Execution Task Boundary 與
> `docs/workflow/boundaries/` 下所有 specification Boundary 是分開的。

---

## 1. 目的

實作 admin-only 的帳號列表/搜尋、帳號建立與管理（角色指派、啟用狀態、手動解鎖、密碼重設）、
安全敏感操作的稽核日誌，以及 SMTP 設定/連線測試/通知寄送。任務完成後，admin 可以完整管理
使用者帳號與郵件設定，每個帳號變更操作都需要確認並記錄稽核，密碼重設/通知信件流程也能透過
使用者自配的 SMTP 伺服器運作。

---

## 2. Boundary

### In Scope

* 帳號列表與搜尋（`FR-AUTH-009`）。
* 帳號建立、角色變更、啟用/停用、解鎖、密碼重設（`FR-AUTH-010`）。
* 登入嘗試、帳號/角色變更與管理操作的稽核與安全日誌（`FR-AUTH-007`）。
* SMTP 郵件設定、連線測試與郵件失敗記錄（`FR-AUTH-008`）。

### Out of Scope

* 登入/登出/session 機制本身（T02）。
* 個人設定、Files、Search、Feedback。
* SMTP 供應商選擇或超出 `docs/design/smtp_settings.html` 規範以外的郵件範本設計。

---

## 3. Must / Must Not

### Must

* 每個帳號變更操作都需要確認，並記錄到稽核日誌。
* 稽核日誌只允許 `admin` 帳號讀取。
* 郵件寄送失敗要記錄，且不得阻斷不相關的使用者操作。
* 遵循 `docs/design/user_management.html`、`docs/design/audit_log.html` 與
  `docs/design/smtp_settings.html`。

### Must Not

* 透過一般讀取操作暴露 SMTP credential。
* 讓 `user` 帳號檢視或執行本任務範圍內的任何操作。
* 引入對特定第三方 mail SaaS 的強制依賴。

---

## 4. Inputs

| Artifact     | Source                                                                                             |
| ------------ | -------------------------------------------------------------------------------------------------- |
| SRS 需求     | `docs/specs/srs.md` §3.1（`FR-AUTH-006`–`010`）、§4.2（`NFR-SEC-002`）                             |
| SDS 設計     | `docs/specs/sds.md`（`SDS-CMP-003`、`SDS-INT-004`、`SDS-ERR-001`）                                 |
| CAS 護欄     | `docs/specs/cas.md`（`CAS-MOD-004`、`CAS-INT-003`、`CAS-CON-005`）                                 |
| CIS 指引     | `docs/specs/cis.md`（`DC-AUTH-002`）                                                               |
| CSS 結構     | `docs/specs/css.md`（`PK-BE-004`、`FL-BE-004`）                                                    |
| UI 設計規格  | `docs/design/user_management.html`、`docs/design/audit_log.html`、`docs/design/smtp_settings.html` |
| 依賴任務輸出 | `docs/workflow/tasks/o00/t02-authentication-access-control.md`                                     |

---

## 5. Outputs

| Artifact                       | Path                                                                                 |
| ------------------------------ | ------------------------------------------------------------------------------------ |
| 帳號管理 + 稽核 service 原始碼 | `src/backend/app/services/`、`src/backend/app/domain/` 內                            |
| SMTP adapter 實作              | `src/backend/app/adapters/`、`src/backend/app/persistence/` 內，對應 CSS `PK-BE-004` |
| Admin UI 畫面                  | `src/frontend/features/admin/` 內                                                    |
| 測試檔                         | 依未來 CSS 核准的測試佈局並置                                                        |
| Execution Task Boundary        | `docs/workflow/boundaries/o00-t03-admin-accounts-smtp.md`                            |
| Evidence                       | `docs/workflow/evidence/o00-t03-admin-accounts-smtp.md`                              |

---

## 6. Acceptance Criteria

* [x] Admin 可以檢視並依 email、角色、狀態搜尋/篩選帳號，符合 `docs/design/user_management.html`
      （total/active/inactive 統計卡、列表欄位）。
* [x] Admin 可以建立帳號（email、密碼、角色）、變更單一角色、啟用、停用、解鎖與重設密碼；
      每項變更都需要確認。
* [x] 成功/失敗的登入以及帳號/角色變更都會記錄時間戳、使用者、操作類型、結果與 IP address；
      稽核日誌僅限 admin 存取，符合 `docs/design/audit_log.html`。
* [x] Admin 可以設定 SMTP（host、port、username、password、encryption）並測試連線，符合
      `docs/design/smtp_settings.html`。
* [x] 密碼重設與帳號通知信件透過已設定的 SMTP 寄送；郵件失敗會被記錄，且不阻斷不相關操作。

---

## 7. Test Plan

涵蓋 `docs/specs/sts.md` 的 `STS-TC-INT-002`（SMTP configuration 與 account notification
integration）與 `STS-TC-E2E-002`（admin account management 與 SMTP settings workflow），
以及 `STS-TC-INT-001` 中帳號/角色變更稽核的部分。

```
執行針對帳號管理 + SMTP adapter 互動產生的 integration test；
執行針對完整 admin 管理 + SMTP settings workflow 產生的 E2E test。
```

---

## 8. Notes

請與 T02 協調稽核事件的 contract（欄位、儲存邊界）——T02 已經會發出 login/failed-login
稽核事件；本任務應延伸同一份 contract，而不是重新定義一份。
