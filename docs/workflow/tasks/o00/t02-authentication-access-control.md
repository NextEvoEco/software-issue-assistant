---
meta:
  type: task
  id: "o00-t02-authentication-access-control"
  title: "Authentication, Session, and Access Control"
  track: "requirement"
  status: "completed"
  complexity: "M"
  estimated_duration: "尚未估算——目前為 planning phase"
  actual_duration: "2026-08-28 14:15-15:35 (UTC+8)，約 1h20m"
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
  execution_boundary: "docs/workflow/boundaries/o00-t02-authentication-access-control.md"
  evidence: "docs/workflow/evidence/o00-t02-authentication-access-control.md"
  primary: "docs/specs/srs.md"
  related:
    - "docs/workflow/tasks/o00/plan.md"
    - "docs/design/login.html"
    - "docs/design/logout_confirmation.html"
    - "docs/design/account_locked.html"
    - "docs/design/forbidden.html"
relations:
  depends_on:
    - "docs/workflow/tasks/o00/t01-foundation-infrastructure.md"
  supersedes: []
  superseded_by: null
---

# Task: 身份驗證、工作階段與存取控制

> 這是一個 Implementation Task。它的 Execution Task Boundary 與
> `docs/workflow/boundaries/` 下所有 specification Boundary 是分開的。

---

## 1. 目的

實作 email/password 登入、JWT-based session 管理、附確認流程的登出、後端強制執行的
protected-route 授權、密碼安全（雜湊、不暴露明文）、單一角色（`admin`/`user`）權限模型，以及
帳號狀態處理（active/inactive/locked）。任務完成後，使用者可以登入、被系統識別為 `admin` 或
`user`、每個受保護的後端操作都會強制執行該角色檢查，並能安全登出——鎖定/禁止/工作階段過期等
狀態都清楚呈現在 UI 上。

---

## 2. Boundary

### In Scope

* 登入（`FR-AUTH-001`）、附確認流程的登出（`FR-AUTH-002`）、JWT session 的核發、驗證與過期
  （`FR-AUTH-003`）。
* 受保護路由與後端強制授權，包含 403 forbidden 狀態（`FR-AUTH-004`）。
* 密碼雜湊與驗證，不暴露明文（`FR-AUTH-005`）。
* 單一角色（`admin`/`user`）權限模型與其強制執行（`FR-AUTH-006`）。
* 帳號狀態（`active`/`inactive`/`locked`）與帳號鎖定畫面（`FR-AUTH-011`）。
* 不依賴前端隱藏 UI 的後端強制授權保證（`NFR-SEC-001`）與密碼等敏感資料保護
  （`NFR-SEC-002`）。

### Out of Scope

* 稽核日誌擷取與稽核日誌 UI、帳號建立/管理，以及 SMTP 通知——這些屬於 T03。
* 個人設定（顯示名稱、頭像、語言、主題）——屬於 T04。
* 任何 Files/Search/Feedback 行為。

---

## 3. Must / Must Not

### Must

* 在後端 API 邊界強制執行每個受保護操作的授權；絕不能只依賴前端路由防護。
* 使用 bcrypt 或等效演算法雜湊密碼；絕不回傳或記錄明文密碼。
* 每個帳號同一時間只能持有一種角色（`admin` 或 `user`）。
* 遵循 `docs/design/login.html`、`docs/design/logout_confirmation.html`、
  `docs/design/account_locked.html` 與 `docs/design/forbidden.html` 對應的所有 UI 狀態。

### Must Not

* 實作帳號建立、角色指派、稽核日誌或 SMTP 通知流程（保留給 T03）。
* 保存任何對話、設定、檔案、搜尋或回饋資料。
* 引入 JWT 以外的 session 機制（不使用伺服器端 session store，不使用 Redis）。

---

## 4. Inputs

| Artifact                        | Source                                                                                                                            |
| ------------------------------- | --------------------------------------------------------------------------------------------------------------------------------- |
| SRS Auth 需求                   | `docs/specs/srs.md` §3.1（`FR-AUTH-001`–`005`、`FR-AUTH-011`）、§4.2（`NFR-SEC-001`、`NFR-SEC-002`）                              |
| SDS identity/authorization 設計 | `docs/specs/sds.md`（`SDS-CMP-001`、`SDS-CMP-002`、`SDS-FLOW-001`、`SDS-XCUT-001`）                                               |
| CAS 架構護欄                    | `docs/specs/cas.md`（`CAS-MOD-003`、`CAS-MOD-004`、`CAS-CON-003`、`CAS-INT-001`）                                                 |
| CIS 概念指引                    | `docs/specs/cis.md`（`DC-AUTH-001`）                                                                                              |
| CSS 規劃結構                    | `docs/specs/css.md`（`PK-BE-001`、`CL-AUTH-001`、`FN-AUTH-001`、`FL-BE-001`）                                                     |
| UI 設計規格                     | `docs/design/login.html`、`docs/design/logout_confirmation.html`、`docs/design/account_locked.html`、`docs/design/forbidden.html` |
| 依賴任務輸出                    | `docs/workflow/tasks/o00/t01-foundation-infrastructure.md`                                                                        |

---

## 5. Outputs

| Artifact                    | Path                                                                        |
| --------------------------- | --------------------------------------------------------------------------- |
| Auth session service 原始碼 | `src/backend/app/services/` 與 `src/backend/app/domain/` 內，對應 CSS `CL-AUTH-001` |
| Auth API route 原始碼       | `src/backend/app/api/` 內，對應 CSS `PK-BE-001`                                 |
| Auth UI 畫面                | `src/frontend/features/auth/` 內                                            |
| 測試檔                      | 依未來 CSS 核准的測試佈局並置                                               |
| Execution Task Boundary     | `docs/workflow/boundaries/o00-t02-authentication-access-control.md`         |
| Evidence                    | `docs/workflow/evidence/o00-t02-authentication-access-control.md`           |

---

## 6. Acceptance Criteria

* [x] 使用有效且帳號為 active 的憑證，使用者可以登入並進入已驗證的應用程式區域。
* [x] 使用無效憑證時，顯示清楚的登入失敗狀態，符合 `docs/design/login.html`。
* [x] 登出顯示確認對話框（依 `docs/design/logout_confirmation.html`）；確認後結束 session 並
      導向 `/login`；取消則保留目前 session。
* [x] Session 採 JWT，有明確過期時間；過期的 session 會讓使用者回到登入流程。
* [x] 未驗證的使用者存取受保護頁面時會被導向 `/login`；未授權的後端請求回傳 403；forbidden
      畫面（`docs/design/forbidden.html`）顯示所需角色、目前角色、返回操作與聯繫管理員操作。
* [x] 密碼以雜湊形式儲存；登入驗證過程不會暴露或記錄明文。
* [x] 沒有帳號同時持有 `admin` 與 `user`；admin-only UI 對 `user` 帳號隱藏；後端權限檢查會拒絕
      `user` 嘗試執行 admin-only 操作。
* [x] 鎖定帳號會顯示帳號鎖定畫面（`docs/design/account_locked.html`），內容包含帳號、鎖定時間、
      失敗次數、預計解鎖時間、返回登入操作與聯繫管理員操作；未激活帳號無法登入。

---

## 7. Test Plan

涵蓋 `docs/specs/sts.md` 的 `STS-TC-UNIT-001`（identity/session outcome）、`STS-TC-UNIT-002`
（role authorization decision）、`STS-TC-INT-001`（login/authorization/audit integration——
稽核擷取本身在 T03 驗證，本任務負責 login/authorization 的部分），以及 `STS-TC-E2E-001`
（login、protected navigation 與 logout workflow）。

```
執行針對 AuthSessionService 與 authorization decision 邊界產生的 unit test；
執行針對 login + protected access 產生的 integration test；
執行針對完整 login -> protected navigation -> logout workflow 產生的 E2E test。
```

---

## 8. Notes

`STS-TC-INT-001` 中提到的帳號/角色變更稽核紀錄擷取，在 T03 完成，因為帳號管理功能在
那之前尚不存在；T02 這部分只需要讓 login 與 failed-login 稽核事件成為 auth service 可以呼叫的
能力即可。請與 T03 協調稽核事件的 contract，而不是重複定義一份。
