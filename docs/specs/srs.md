---
meta:
  id: "srs-o02"
  title: "Software Requirements Specification: SaaS Organization Onboarding"
  version: "1.0"
  status: "draft"
  requirements_baseline: "srs"
  author: human user
  generate: AI Model
  owner_role: "system-analyst"
  created: "2026-08-13"
  updated: "2026-08-13"
refs:
  objective: "docs/formulation/objectives/o02-saas-organization-onboarding.md"
  boundary: "docs/workflow/boundaries/srs-b02-saas-organization-onboarding.md"
  interview: "docs/workflow/interviews/i02-o02-saas-organization-onboarding.md"
  impact_report: ""
  upstream:
    - "docs/formulation/goals/g02-saas-organization-onboarding.md"
    - "docs/formulation/intents/i02-saas-organization-onboarding.md"
  primary: "docs/formulation/objectives/o02-saas-organization-onboarding.md"
  related:
    - "docs/design/README.md"
    - "docs/design/user_management.html"
    - "docs/engineering/stack.md"
trace_ids:
  - "FR-ORG-*"
  - "FR-AUTH-*"
  - "FR-USER-*"
  - "FR-PROD-*"
  - "NFR-SEC-*"
  - "NFR-PERF-*"
  - "BA-QUOTA-*"
  - "BA-ROLE-*"
---

# Software Requirements Specification (SRS)
## SaaS Organization Onboarding

> **Generation Boundary:** `docs/workflow/boundaries/srs-b02-saas-organization-onboarding.md`
>
> This document is derived from objective `o02-saas-organization-onboarding` and must remain within its defined scope and constraints.

---

## Change History

| Version | Date       | Author   | Description                                     |
| ------- | ---------- | -------- | ----------------------------------------------- |
| 1.0     | 2026-08-13 | AI Model | Initial SRS generation from objective interview |

---

## 1. Introduction

### 1.1 Purpose

本文檔定義試用 SaaS 平台組織上線功能的軟體需求規格。此 SRS 涵蓋組織申請、第一位 admin 建立、成員管理、待確認註冊流程和產品建立等功能，以及相應的非功能需求和業務規則。本規格指導系統設計、實作和測試工作，確保交付物符合目標定義的邊界和成功準則。

### 1.2 Scope

此 SRS 涵蓋：
* 組織申請流程的功能和流程需求
* 組織建立時的第一位 admin 建立和指派
* Admin 管理成員邀請、待確認狀態、計數和配額的需求
* 成員透過電子郵件完成密碼設定的註冊流程
* 註冊 URL 有效期限和重新寄送機制
* Email 全域唯一識別符和登入驗證
* Admin 專屬的產品建立和組織產品邊界
* 相關的安全性、效能、可用性需求
* 使用者管理和組織管理的介面需求

本 SRS **不涵蓋**：
* 計費、付款或訂閱邏輯
* 企業級 RBAC 或稽核功能
* RAG、BYOK 或其他下游功能的技術實作
* 系統設計和架構選擇（由 SDS 處理）
* 實作細節和程式碼結構（由 CIS/CSS 處理）

### 1.3 Definitions, Acronyms, Abbreviations

| Term             | Description                                                    |
| ---------------- | -------------------------------------------------------------- |
| SaaS             | Software as a Service（軟體即服務）                            |
| Admin            | Organization Administrator（組織管理員，擁有管理權限的使用者） |
| Member           | Organization Member（組織成員，普通使用者）                    |
| Organization     | 使用者建立的業務邊界單位，包含 users 和 products               |
| Product          | 組織內的產品或專案單位，屬於特定組織                           |
| Invited          | 使用者被 admin 邀請但尚未設定密碼的狀態                        |
| Active           | 已完成密碼設定且狀態為有效的使用者                             |
| Deactivated      | 已停用的使用者，佔用的成員位置可用於新邀請                     |
| Email Unique     | Email 作為全域唯一識別符（跨所有組織）                         |
| Registration URL | 用戶透過此 URL 設定密碼並完成註冊                              |
| Member Quota     | 每個組織最多允許的 active members（不計 admin）上限為 3 名     |
| Role             | 使用者在組織內的角色（admin 或 member）                        |

### 1.4 References

* Goal: `docs/formulation/goals/g02-saas-organization-onboarding.md`
* Intent: `docs/formulation/intents/i02-saas-organization-onboarding.md`
* Objective: `docs/formulation/objectives/o02-saas-organization-onboarding.md`
* Interview Record: `docs/workflow/interviews/i02-o02-saas-organization-onboarding.md`
* Design References:
  - `docs/design/README.md`
  - `docs/design/user_management.html`
* Engineering References:
  - `docs/engineering/stack.md`

### 1.5 Document Overview

本文檔按以下結構組織：
- **Section 2**: 產品概況、用戶類別、設計制約
- **Section 3**: 功能需求（組織、驗證、使用者、產品管理）
- **Section 4**: 非功能需求（安全性、效能、可靠性、可用性）
- **Section 5**: 業務規則
- **Section 6**: 介面需求（UI、API、資料）

---

## 2. Overall Description

### 2.1 Product Perspective

試用 SaaS 平台提供組織級別的上線能力。平台從單一帳號工具演進為多租戶系統，以組織為業務邊界，支援 admin 管理團隊成員和產品。此功能為後續的授權、RAG 檢索、計費等功能奠定基礎。

### 2.2 Product Functions

主要功能模組：

1. **Organization Management**
   - 使用者提交組織申請
   - 系統建立組織
   - 系統同時建立第一位使用者並指派為 admin

2. **Authentication & Authorization**
   - Email 全域唯一識別符
   - 透過 email 登入並識別組織上下文
   - Role-based access control（admin 對 member）

3. **User Management**
   - Admin 邀請成員加入組織
   - 系統建立待確認使用者帳號
   - 發送註冊電子郵件
   - 使用者透過 URL 設定密碼完成註冊
   - Admin 重新寄送註冊電子郵件
   - 成員計數和 3 名上限強制

4. **Product Management**
   - Admin 建立組織內的產品
   - 產品必須屬於某個組織
   - 非 admin 無法建立產品

### 2.3 User Classes and Characteristics

| User Class             | Characteristics | Goals                                     |
| ---------------------- | --------------- | ----------------------------------------- |
| Organization Applicant | 初次使用者      | 申請建立組織                              |
| Organization Admin     | 組織管理員      | 管理成員、建立產品、邀請使用者            |
| Organization Member    | 普通組織成員    | 使用組織的服務和產品                      |
| System Administrator   | 平台管理者      | 監控組織、使用者狀態（此版本 MVP 不涵蓋） |

### 2.4 Operating Environment

* **Frontend:** React SPA（根據 `docs/engineering/stack.md`）
* **Backend:** FastAPI REST API
* **Database:** SQLite（開發）
* **Authentication:** Email-based identification
* **Storage:** ChromaDB for vector retrieval（後續功能）
* **Browser Support:** 現代瀏覽器（Chrome、Firefox、Safari）

### 2.5 Design and Implementation Constraints

| Constraint          | Description                                          |
| ------------------- | ---------------------------------------------------- |
| Email Uniqueness    | Email 必須跨組織全域唯一                             |
| Role Constraint     | MVP 僅支援 `admin` 和 `member` 角色                  |
| Member Quota        | 每個組織最多 3 名 active members                     |
| Single Admin        | 每個組織限一個 admin 帳號                            |
| Registration Flow   | Admin 建立帳號 + 使用者透過 email 設定密碼           |
| URL Expiry          | 註冊 URL 需有效期限，過期後失效                      |
| URL Versioning      | 重新寄送時舊 URL 必須標註失效                        |
| UI Updates Required | 設計需支援組織申請、admin 上線、成員管理、待確認狀態 |
| Tech Baseline       | 遵循 `docs/engineering/stack.md` 的技術決定          |

### 2.6 Assumptions and Dependencies

**Assumptions:**
* 使用者有有效的電子郵件帳號
* 使用者能收到並開啟系統發送的電子郵件
* 組織申請流程不需要付款或驗證
* 待確認使用者可由 admin 取消邀請或刪除（未在本規格明確定義，留待後續 SDS）

**Dependencies:**
* Email service provider（發送註冊電子郵件）
* Authentication system（email 登入和身分識別）
* Database（組織、使用者、產品、角色等資料）

---

## 3. Functional Requirements

### 3.1 Organization Management

#### FR-ORG-001: Organization Application

**TITLE:** 使用者申請建立組織

**DESCRIPTION:**
使用者可透過組織申請表單提交申請。申請表單應包含組織名稱和可選描述。系統驗證輸入後，建立組織並記錄其狀態為 `active`。

**RATIONALE:**
組織是多租戶系統的基本單位。申請流程允許使用者初始化組織並建立第一位 admin。

**ACCEPTANCE_CRITERIA:**
* [ ] 組織申請表單可正常載入和顯示
* [ ] 使用者可輸入組織名稱（必填）和描述（選填）
* [ ] 系統驗證組織名稱非空且長度在可接受範圍內（例如 3-100 字元）
* [ ] 申請提交後，系統建立組織
* [ ] 系統記錄組織建立時間和狀態

---

#### FR-ORG-002: First Admin Creation

**TITLE:** 組織建立時自動建立第一位 admin

**DESCRIPTION:**
當組織建立時，系統自動建立該組織的第一位使用者，並將其角色設為 `admin`。第一位 admin 的 email 由組織申請表單中的使用者 email 確定。

**RATIONALE:**
每個組織需要至少一個 admin 來管理其他成員。第一位 admin 應自動建立和指派，以簡化上線流程。

**ACCEPTANCE_CRITERIA:**
* [ ] 組織建立後，系統自動建立對應的 user 記錄
* [ ] 該 user 的 email 為組織申請人的 email
* [ ] 該 user 的 role 設為 `admin`
* [ ] 該 user 的 status 為 `active`
* [ ] 該 user 與組織有正確的外鍵關聯

---

#### FR-ORG-003: Single Admin Enforcement

**TITLE:** 每個組織限一個 admin 帳號

**DESCRIPTION:**
系統強制執行每個組織只能有一個 `admin` 角色的使用者。嘗試建立第二個 admin 時，系統應拒絕或自動降級。

**RATIONALE:**
MVP 中，admin 角色代表最高權限。限制為一個 admin 簡化了權限模型和審批流程。

**ACCEPTANCE_CRITERIA:**
* [ ] 資料模型在 organization_id + role='admin' 上有唯一性約束或業務邏輯檢查
* [ ] 嘗試建立第二個 admin 時，系統返回錯誤
* [ ] 錯誤消息清楚表明原因（例如「此組織已有 admin」）

---

#### FR-ORG-004: Product Creation Authorization

**TITLE:** Admin 專屬產品建立功能

**DESCRIPTION:**
只有 `admin` 角色的使用者可建立組織內的產品。`member` 角色的使用者無法建立產品。

**RATIONALE:**
產品代表業務單位，其建立決定應由 admin 掌控，防止濫用。

**ACCEPTANCE_CRITERIA:**
* [ ] Admin 可訪問產品建立表單
* [ ] Member 訪問產品建立表單時被拒絕（403 Forbidden 或隐藏 UI 元素）
* [ ] 系統在後端驗證使用者角色是否為 admin
* [ ] 非 admin 嘗試透過 API 建立產品時返回 403

---

#### FR-ORG-005: Product Organization Scope

**TITLE:** 產品必須屬於某個組織

**DESCRIPTION:**
每個產品在建立時必須明確關聯到一個組織。系統不允許孤立產品存在。當組織被刪除時（未在此版本實作），其產品應被適當處理（軟刪除或級聯刪除）。

**RATIONALE:**
產品是組織的資源。組織邊界隔離確保資料安全和租戶隔離。

**ACCEPTANCE_CRITERIA:**
* [ ] Product 表有 organization_id 外鍵，且不可為空
* [ ] 建立產品的表單自動填充組織 ID（從登入上下文）
* [ ] API 驗證產品的 organization_id 與請求者的組織一致
* [ ] 查詢產品時，系統自動過濾當前組織的產品

---

### 3.2 Authentication & Authorization

#### FR-AUTH-001: Email-Based Global Uniqueness

**TITLE:** Email 作為全域唯一識別符

**DESCRIPTION:**
系統在跨所有組織範圍內強制 email 唯一性。一個 email 只能對應一個使用者，且該使用者只能屬於一個組織。

**RATIONALE:**
Email 作為全域身分識別可簡化登入邏輯，防止重複帳號。此決定源自訪談澄清，確保使用者登入時可快速確認其組織。

**ACCEPTANCE_CRITERIA:**
* [ ] User 表在 email 列有 UNIQUE 約束（全域範圍）
* [ ] 嘗試以相同 email 建立第二個使用者時，系統返回錯誤
* [ ] 錯誤消息明確表示 email 已被使用

---

#### FR-AUTH-002: Email-Based Login with Organization Context

**TITLE:** 透過 email 登入並識別組織

**DESCRIPTION:**
使用者提供 email 和密碼進行登入。系統驗證 email 和密碼，並根據 email 查詢使用者所屬組織。登入後，使用者的工作階段應綁定到該組織上下文。

**RATIONALE:**
Email 登入簡化了 UI 和 UX。組織上下文決定了使用者的資料視圖和權限範圍。

**ACCEPTANCE_CRITERIA:**
* [ ] 登入表單只需 email 和密碼
* [ ] 系統驗證 email 存在且密碼正確
* [ ] 系統查詢 email 對應的 user 和 organization
* [ ] 登入成功後，session 或 token 應包含 organization_id
* [ ] 後續 API 請求基於 organization_id 進行資料過濾

---

#### FR-AUTH-003: Role-Based Access Control

**TITLE:** 基於角色的存取控制（Admin vs Member）

**DESCRIPTION:**
系統根據使用者的角色（`admin` 或 `member`）控制其訪問權限。Admin 可執行管理操作（邀請成員、建立產品），member 只能進行基本操作。

**RATIONALE:**
角色定義了使用者在組織內的權限邊界，是保護系統的基本機制。

**ACCEPTANCE_CRITERIA:**
* [ ] User 表有 role 列，值為 `admin` 或 `member`
* [ ] 後端在每個 API 端點檢查使用者角色
* [ ] Admin 限定功能（邀請、產品建立）僅對 admin 開放
* [ ] Member 嘗試訪問 admin 功能時返回 403

---

### 3.3 User Management & Invitation

#### FR-USER-001: Admin Invite Member

**TITLE:** Admin 邀請成員加入組織

**DESCRIPTION:**
Admin 可透過使用者管理介面邀請新成員。Admin 輸入成員 email 後，系統建立一個待確認的使用者帳號，發送註冊電子郵件，並等待成員設定密碼。

**RATIONALE:**
此流程允許 admin 快速擴展團隊，同時保持安全（成員必須驗證 email 和設定密碼）。

**ACCEPTANCE_CRITERIA:**
* [ ] Admin 可訪問「邀請成員」功能或表單
* [ ] Admin 輸入 email 後，系統驗證 email 非空、格式有效、未被組織使用
* [ ] 系統建立 user 記錄：email、role='member'、status='pending_registration'
* [ ] 系統生成唯一的 registration URL
* [ ] 系統發送電子郵件，包含 registration URL
* [ ] Admin 可看到待邀成員的列表和邀請狀態

---

#### FR-USER-002: Invited Status Management

**TITLE:** 已邀請狀態管理

**DESCRIPTION:**
被 admin 邀請但尚未設定密碼的使用者處於 `invited` 狀態。此狀態不計入成員配額（見 FR-USER-004）。Invited 使用者無法登入系統，直到密碼設定完成。Admin 可刪除 invited 使用者或編輯其 email。

**RATIONALE:**
此狀態區分已邀請和已激活的使用者，是成員配額計算和使用者生命週期管理的基礎。允許 admin 編輯或刪除改善了邀請流程的靈活性。

**ACCEPTANCE_CRITERIA:**
* [ ] User 表有 status 列，值可為 `active`、`invited` 或 `deactivated`
* [ ] Invited 使用者無法使用 email/password 登入
* [ ] 登入時，系統應返回錯誤（例如「帳號尚未激活」）或提示重新寄送電子郵件
* [ ] Invited 使用者可在管理介面中識別、刪除或編輯 email
* [ ] 編輯 email 後，原 registration URL 應失效，新 URL 應重新寄送

---

#### FR-USER-003: Email-Based Password Setup

**TITLE:** 透過 email URL 設定密碼完成註冊

**DESCRIPTION:**
被邀請的成員收到電子郵件，包含一個唯一的 registration URL。成員開啟該 URL 後，系統顯示密碼設定表單。成員設定密碼後，系統更新使用者狀態為 `active`，註冊完成。

**RATIONALE:**
此流程驗證成員擁有申報的 email，並允許成員安全地設定密碼。

**ACCEPTANCE_CRITERIA:**
* [ ] Registration URL 包含唯一 token
* [ ] 成員訪問 URL 時，頁面顯示密碼設定表單（無需登入）
* [ ] 成員輸入密碼後，系統驗證密碼強度
* [ ] 系統更新使用者 status 為 `active`
* [ ] 系統標記 registration URL 為已使用
* [ ] 成員可成功使用 email + 新密碼登入

---

#### FR-USER-004: Member Quota Enforcement (3 Active Members, Excluding Admin)

**TITLE:** 組織成員配額限制（3 名 active members，不計 admin）

**DESCRIPTION:**
每個組織最多允許 3 名 `active` members（role='member' 且 status='active'）。Admin 不計入此配額，因此每個組織最多可有 1 個 admin + 3 個 active members = 4 個 active 使用者。Invited 和 deactivated 使用者不計入配額。

**RATIONALE:**
成員配額是 MVP 商業模式的基本制約。Admin 不計入簡化了邏輯，允許 admin 管理團隊而不受配額限制。

**ACCEPTANCE_CRITERIA:**
* [ ] 系統在邀請成員前檢查當前 active members 計數
* [ ] 計算公式：WHERE organization_id = org_id AND role = 'member' AND status = 'active'
* [ ] 若已達 3 名，系統拒絕新邀請（返回錯誤或禁用邀請按鈕）
* [ ] Invited 使用者（status='invited'）不計入配額
* [ ] Deactivated 使用者（status='deactivated'）不計入配額
* [ ] 當 invited 使用者完成密碼設定並變為 active 時，配額計數更新
* [ ] Admin 可停用 active member，釋放配額位置用於新邀請

---

#### FR-USER-005: Registration Email Resend & Email Editing

**TITLE:** Admin 重新寄送註冊電子郵件或編輯 email

**DESCRIPTION:**
若成員遺失或未收到原始電子郵件，admin 可在使用者管理介面中選擇 invited 使用者，點擊「重新寄送」。系統生成新的 registration URL 並發送電子郵件。原 URL 應標註失效。

Admin 也可編輯 invited 使用者的 email（例如若初始 email 錯誤）。編輯 email 後，系統應自動發送新的 registration email 到新 email 地址，原 URL 失效。

**RATIONALE:**
此功能改善用戶體驗，減少因郵件遺失導致的支援負擔。允許編輯 email 提高流程靈活性。

**ACCEPTANCE_CRITERIA:**
* [ ] Invited 使用者列表中有「重新寄送」和「編輯」選項或按鈕
* [ ] Admin 點擊「重新寄送」後，系統生成新的 registration URL（新 token）
* [ ] 系統發送新電子郵件，包含新 URL，到原 email
* [ ] Admin 點擊「編輯」後，系統打開 email 編輯表單
* [ ] 編輯 email 保存後，系統驗證新 email 的有效性和全域唯一性
* [ ] 編輯成功後，系統發送新的 registration email 到新 email 地址
* [ ] 原 URL 標註為失效
* [ ] 成員使用原 URL 訪問時，系統返回錯誤（例如「連結已過期」）
* [ ] 成員使用新 URL 可正常設定密碼

---

#### FR-USER-006: Registration URL Expiry (7 Days)

**TITLE:** 註冊 URL 有效期限管理（7 天）

**DESCRIPTION:**
每個 registration URL 的有效期限為 7 天。超過有效期後，URL 失效，成員無法使用該 URL 設定密碼。成員應收到錯誤消息並提示重新向 admin 請求。

**RATIONALE:**
URL 有效期限是安全措施，防止過期 token 被濫用，並督促成員及時完成註冊。7 天的期限提供了足夠的時間供成員完成註冊，同時維護安全性。

**ACCEPTANCE_CRITERIA:**
* [ ] Registration URL 記錄包含 created_at 和 expires_at 時間戳
* [ ] expires_at = created_at + 7 days
* [ ] 系統在成員訪問 URL 時檢查有效期
* [ ] 若已過期，系統返回錯誤（例如「連結已過期」）
* [ ] 錯誤提示建議成員向 admin 要求重新寄送
* [ ] Admin 重新寄送時，新 URL 的有效期重新計算（created_at = now）

---

#### FR-USER-007: Delete Invited User

**TITLE:** Admin 刪除已邀請使用者

**DESCRIPTION:**
Admin 可在使用者管理介面中刪除 invited 狀態的使用者。刪除後，該 registration URL 和 email 記錄應被移除，該成員位置釋放可供新邀請使用。

**RATIONALE:**
允許 admin 撤銷邀請提高了邀請流程的靈活性。某些情況下（例如 email 錯誤、使用者更換）admin 需要移除已邀請的使用者。

**ACCEPTANCE_CRITERIA:**
* [ ] Invited 使用者列表中有「刪除」選項或按鈕
* [ ] Admin 點擊後，系統提示確認（防誤觸）
* [ ] 確認後，系統刪除 user 記錄和關聯的 registration URL
* [ ] 成員計數更新（釋放一個位置）
* [ ] 已刪除使用者的 email 可被重新邀請

---

#### FR-USER-008: Deactivate Active User

**TITLE:** Admin 停用已激活使用者

**DESCRIPTION:**
Admin 可在使用者管理介面中停用 active 狀態的使用者。停用後，該使用者無法登入系統，其成員位置可供新邀請使用。Deactivated 使用者的資料應保留（軟刪除），以便未來的審計和恢復。

**RATIONALE:**
允許 admin 停用成員是實際業務需求。某些情況下（例如員工離職、臨時鎖定帳號）admin 需要停用使用者訪問權限。軟刪除保留資料歷史。

**ACCEPTANCE_CRITERIA:**
* [ ] Active 使用者列表中有「停用」選項或按鈕
* [ ] Admin 點擊後，系統提示確認（防誤觸）
* [ ] 確認後，系統將 user.status 更新為 'deactivated'，而非刪除記錄
* [ ] Deactivated 使用者無法使用 email/password 登入
* [ ] 成員計數更新（不計 deactivated 使用者）
* [ ] 該成員位置釋放可供新邀請使用

---

### 3.4 Product Management

#### FR-PROD-001: Product Creation by Admin

**TITLE:** Admin 建立組織內的產品

**DESCRIPTION:**
Admin 可透過產品管理介面建立新產品。產品需要名稱、可選描述，自動關聯到當前組織。系統記錄建立時間和 admin 身分。

**RATIONALE:**
產品是組織的業務單位。Admin 應能靈活建立和管理產品以適應業務需求。

**ACCEPTANCE_CRITERIA:**
* [ ] Admin 可訪問「建立產品」表單
* [ ] 表單包含產品名稱（必填）和描述（選填）
* [ ] 系統驗證名稱非空且長度有效
* [ ] 提交後，系統建立 product 記錄
* [ ] Product 自動關聯到當前登入使用者的組織
* [ ] 系統記錄 created_at 和 created_by（admin email）

---

## 4. Non-Functional Requirements

### 4.1 Security

#### NFR-SEC-001: Password Hashing

**TITLE:** 密碼安全儲存

**DESCRIPTION:**
所有使用者密碼必須使用強加密算法（例如 bcrypt、argon2）進行雜湊儲存，不能明文或簡易加密。

**ACCEPTANCE_CRITERIA:**
* [ ] 密碼儲存使用符合業界標準的雜湊算法
* [ ] 雜湊過程包含隨機 salt
* [ ] 密碼比較使用時間恆定的比較函數，防止時序攻擊

---

#### NFR-SEC-002: Email Verification

**TITLE:** 透過 email 驗證確保使用者身分

**DESCRIPTION:**
系統透過要求使用者驗證電子郵件地址來確認身分。Registration URL 中的 token 應唯一且難以預測。

**ACCEPTANCE_CRITERIA:**
* [ ] Registration token 使用加密隨機生成，長度至少 32 字元
* [ ] Token 存儲在資料庫中，關聯到使用者和 email
* [ ] Token 單次使用後失效

---

#### NFR-SEC-003: Role-Based Access Control

**TITLE:** 存取控制基於角色實施

**DESCRIPTION:**
系統在每個 API 端點和 UI 操作處檢查使用者角色，確保 member 無法訪問 admin 限定功能。

**ACCEPTANCE_CRITERIA:**
* [ ] 後端中間件或裝飾器檢查端點的 role 要求
* [ ] 無效角色返回 403 Forbidden
* [ ] UI 根據角色隱藏或禁用功能

---

#### NFR-SEC-004: Organization Data Isolation

**TITLE:** 組織資料隔離

**DESCRIPTION:**
系統必須確保一個組織的資料無法被其他組織訪問或修改。查詢應自動過濾當前登入使用者的組織。

**ACCEPTANCE_CRITERIA:**
* [ ] API 中每個返回使用者或產品資料的端點都檢查 organization_id
* [ ] 查詢自動使用 WHERE organization_id = current_org
* [ ] Cross-org 訪問嘗試返回 404 或 403

---

### 4.2 Performance

#### NFR-PERF-001: Login Response Time

**TITLE:** 登入響應時間

**DESCRIPTION:**
使用者登入應在 2 秒內完成，包括 email 查詢、密碼驗證和組織上下文載入。

**ACCEPTANCE_CRITERIA:**
* [ ] 登入端點 p99 延遲 < 2 秒
* [ ] 包含資料庫查詢、密碼雜湊驗證、session 建立的時間

---

#### NFR-PERF-002: User List Query Performance

**TITLE:** 使用者列表查詢效能

**DESCRIPTION:**
Admin 查詢組織成員列表應在 1 秒內完成，即使有 100+ 個（待確認 + active）使用者。

**ACCEPTANCE_CRITERIA:**
* [ ] 成員列表查詢 p99 延遲 < 1 秒
* [ ] 使用適當的資料庫索引（organization_id, status 等）

---

### 4.3 Reliability

#### NFR-REL-001: Data Consistency

**TITLE:** 資料一致性

**DESCRIPTION:**
系統應保證組織、使用者、產品之間的資料一致性。例如，組織建立失敗時不應產生孤立的使用者記錄。

**ACCEPTANCE_CRITERIA:**
* [ ] 組織和首 admin 建立應使用資料庫事務確保原子性
* [ ] 成員邀請和電子郵件發送也應事務保護或具有重試機制

---

### 4.4 Usability

#### NFR-USA-001: Clear Error Messages

**TITLE:** 清楚的錯誤提示

**DESCRIPTION:**
系統返回的錯誤應明確指示問題原因和建議的修正步驟（例如「Email 已被使用」、「組織成員已達上限」）。

**ACCEPTANCE_CRITERIA:**
* [ ] 每個錯誤返回有意義的錯誤代碼和用戶友善的消息
* [ ] 消息應以使用者的語言呈現

---

#### NFR-USA-002: Intuitive UI

**TITLE:** 直觀的使用者介面

**DESCRIPTION:**
組織申請、成員管理、產品建立的 UI 應直觀易用，新使用者無需培訓即可理解流程。

**ACCEPTANCE_CRITERIA:**
* [ ] 組織申請表單應清楚指示所需欄位
* [ ] 成員管理介面應清楚顯示成員狀態（active vs pending）
* [ ] UI 元素應有適當的標籤和幫助文字

---

## 5. Business Analysis / Rules

### BA-QUOTA-001: Member Count Calculation (Admin Excluded)

**TRACE ID:** `BA-QUOTA-001`

**DESCRIPTION:**
組織成員數計算規則（Admin 不計入）：
- 計數：status='active' 且 role='member' 的 users
- 不計：invited 和 deactivated 使用者
- 上限：3 active members（不計 admin）
- 實際上限：1 admin + 最多 3 active members = 最多 4 active users

**ACCEPTANCE_CRITERIA:**
* [ ] 系統查詢使用：WHERE organization_id = org_id AND role = 'member' AND status = 'active'
* [ ] 計數不包括 admin（role='admin'）
* [ ] Invited 使用者（status='invited'）不計入配額
* [ ] Deactivated 使用者（status='deactivated'）不計入配額
* [ ] 邀請新 member 前檢查計數是否 < 3
* [ ] Invited member 完成密碼設定後計入配額
* [ ] Admin 停用 active member 後，配額計數減少，位置釋放

---

### BA-ROLE-001: Admin Single Authority

**TRACE ID:** `BA-ROLE-001`

**DESCRIPTION:**
每個組織只能有一個 admin。Admin 是管理者角色，擁有邀請成員、建立產品的權限。此規則簡化了 MVP 中的權限模型。

**ACCEPTANCE_CRITERIA:**
* [ ] 資料層強制 organization_id + role='admin' 唯一
* [ ] 嘗試建立第二個 admin 時被拒絕

---

### BA-ROLE-002: Member Limited Permissions

**TRACE ID:** `BA-ROLE-002`

**DESCRIPTION:**
Member 角色是基本成員，無法邀請其他成員或建立產品。Member 可訪問組織資源和產品，但不能進行管理操作。

**ACCEPTANCE_CRITERIA:**
* [ ] Member 無法訪問邀請成員表單或 API
* [ ] Member 無法訪問產品建立表單或 API
* [ ] UI 中 admin 限定功能對 member 隱藏或禁用

---

### BA-EMAIL-001: Email as Global Identifier

**TRACE ID:** `BA-EMAIL-001`

**DESCRIPTION:**
Email 是系統全域唯一識別符。一個 email 只能對應一個使用者帳號，該帳號只屬於一個組織。此決定來自訪談澄清，目的是簡化登入邏輯和使用者身分識別。

**ACCEPTANCE_CRITERIA:**
* [ ] 資料層在 email 上有全域 UNIQUE 約束
* [ ] 登入使用 email 不需要額外的組織選擇步驟
* [ ] 系統自動查詢 email 對應的組織上下文

---

## 6. Interface Requirements

### 6.1 User Interface

#### UI-ORG-001: Organization Application Form

**DESCRIPTION:**
使用者可訪問組織申請頁面，填寫組織名稱和可選描述。表單應清晰標示必填欄位，提交後返回成功消息和組織資訊。

**ACCEPTANCE_CRITERIA:**
* [ ] 表單可正常載入
* [ ] 包含「組織名稱」必填欄位和「描述」選填欄位
* [ ] 輸入驗證（名稱長度 3-100 字元）
* [ ] 提交成功後，顯示「組織建立成功」消息
* [ ] 使用者自動重定向到組織儀表板或登入

---

#### UI-USER-001: Member Management Dashboard

**DESCRIPTION:**
Admin 可訪問成員管理儀表板，查看所有成員（active、invited 和 deactivated），邀請新成員，管理成員狀態。介面應清晰顯示成員狀態及可用操作。

**ACCEPTANCE_CRITERIA:**
* [ ] 列表顯示成員 email、role、status 和 created_at/activated_at
* [ ] Invited 成員旁有「重新寄送」、「編輯」和「刪除」按鈕
* [ ] Active 成員旁有「停用」按鈕
* [ ] Deactivated 成員應清楚標示（灰化或特殊標記）
* [ ] 介面頂部有「邀請成員」按鈕，打開邀請表單
* [ ] 列表應分頁或無限滾動，支援搜尋和排序
* [ ] 刪除或停用操作應有確認對話，防誤觸

---

#### UI-PROD-001: Product Creation Form

**DESCRIPTION:**
Admin 可訪問產品建立表單，輸入產品名稱和描述。表單應清晰指示欄位和驗證規則。提交成功後，顯示新產品資訊。

**ACCEPTANCE_CRITERIA:**
* [ ] 表單包含「產品名稱」必填欄位和「描述」選填欄位
* [ ] 輸入驗證（名稱長度 1-200 字元）
* [ ] 提交成功後，顯示新產品的 ID 和相關資訊
* [ ] 使用者可返回產品列表或建立另一個產品

---

### 6.2 API Interfaces

#### API-ORG-001: POST /organizations

**DESCRIPTION:**
建立新組織。

**ENDPOINTS:**
```
POST /api/v1/organizations
Content-Type: application/json

{
  "name": "Acme Corp",
  "description": "Our company"
}

Response 201:
{
  "id": "org_1234",
  "name": "Acme Corp",
  "description": "Our company",
  "created_at": "2026-08-13T10:30:00Z",
  "admin_email": "user@example.com"
}
```

**ERROR_HANDLING:**
* 400 Bad Request: 名稱為空或無效格式
* 409 Conflict: 組織名稱已存在（如規則要求）

---

#### API-USER-001: POST /organizations/{org_id}/members/invite

**DESCRIPTION:**
邀請新成員加入組織。

**ENDPOINTS:**
```
POST /api/v1/organizations/{org_id}/members/invite
Authorization: Bearer {token}
Content-Type: application/json

{
  "email": "newmember@example.com"
}

Response 201:
{
  "id": "user_5678",
  "email": "newmember@example.com",
  "role": "member",
  "status": "pending_registration",
  "invited_at": "2026-08-13T10:35:00Z"
}
```

**ERROR_HANDLING:**
* 400 Bad Request: email 無效
* 401 Unauthorized: 無登入
* 403 Forbidden: 請求者非 admin
* 409 Conflict: Email 已被使用或組織成員已達上限

---

#### API-USER-002: POST /auth/register

**DESCRIPTION:**
透過 registration token 完成密碼設定。

**ENDPOINTS:**
```
POST /api/v1/auth/register
Content-Type: application/json

{
  "token": "registration_token_xyz",
  "password": "SecurePassword123!"
}

Response 200:
{
  "message": "Registration successful",
  "user_id": "user_5678",
  "email": "newmember@example.com"
}
```

**ERROR_HANDLING:**
* 400 Bad Request: token 無效或密碼不符規則
* 401 Unauthorized: token 已過期
* 409 Conflict: 使用者已激活

---

#### API-AUTH-001: POST /auth/login

**DESCRIPTION:**
使用 email 和密碼登入。

**ENDPOINTS:**
```
POST /api/v1/auth/login
Content-Type: application/json

{
  "email": "user@example.com",
  "password": "SecurePassword123!"
}

Response 200:
{
  "token": "jwt_token_xyz",
  "user_id": "user_1234",
  "email": "user@example.com",
  "organization_id": "org_1234",
  "role": "admin"
}
```

**ERROR_HANDLING:**
* 400 Bad Request: email 或密碼為空
* 401 Unauthorized: email 不存在或密碼錯誤
* 403 Forbidden: 帳號尚未激活（status != 'active'）

---

#### API-PROD-001: POST /organizations/{org_id}/products

**DESCRIPTION:**
建立新產品。

**ENDPOINTS:**
```
POST /api/v1/organizations/{org_id}/products
Authorization: Bearer {token}
Content-Type: application/json

{
  "name": "Document AI",
  "description": "RAG-powered document analysis"
}

Response 201:
{
  "id": "prod_9999",
  "name": "Document AI",
  "description": "RAG-powered document analysis",
  "organization_id": "org_1234",
  "created_at": "2026-08-13T10:40:00Z",
  "created_by": "user@example.com"
}
```

**ERROR_HANDLING:**
* 400 Bad Request: 名稱為空
* 401 Unauthorized: 無登入
* 403 Forbidden: 請求者非 admin

---

### 6.3 Data Interfaces

#### DI-USER-001: User Entity Schema

**DESCRIPTION:**
使用者實體的資料結構。

**DATA_SCHEMA:**
```
User {
  id: UUID (primary key)
  email: String (unique, not null, global scope)
  password_hash: String (bcrypt, nullable - null for 'invited' status)
  organization_id: UUID (foreign key → Organization, not null)
  role: Enum('admin', 'member') (not null)
  status: Enum('invited', 'active', 'deactivated') (not null, default 'invited')
  created_at: DateTime (not null)
  updated_at: DateTime
  last_login_at: DateTime (nullable)
}
```

**DIRECTION:** 儲存在資料庫中，由認證和使用者管理 API 讀寫

**Status Meanings:**
- `invited`: 使用者被邀請但尚未設定密碼；無法登入
- `active`: 使用者已完成密碼設定且可正常登入
- `deactivated`: 使用者已停用；無法登入，但記錄保留（軟刪除）

---

#### DI-ORG-001: Organization Entity Schema

**DESCRIPTION:**
組織實體的資料結構。

**DATA_SCHEMA:**
```
Organization {
  id: UUID (primary key)
  name: String (not null, max 100)
  description: String (nullable, max 500)
  status: Enum('active', 'suspended', 'deleted') (default 'active')
  created_at: DateTime (not null)
  updated_at: DateTime
}
```

**DIRECTION:** 儲存在資料庫中，由組織管理 API 讀寫

---

#### DI-PROD-001: Product Entity Schema

**DESCRIPTION:**
產品實體的資料結構。

**DATA_SCHEMA:**
```
Product {
  id: UUID (primary key)
  organization_id: UUID (foreign key → Organization, not null)
  name: String (not null, max 200)
  description: String (nullable, max 1000)
  status: Enum('active', 'archived') (default 'active')
  created_at: DateTime (not null)
  updated_at: DateTime
  created_by: UUID (foreign key → User)
}
```

**DIRECTION:** 儲存在資料庫中，由產品管理 API 讀寫

---

#### DI-REG-001: RegistrationToken Entity Schema

**DESCRIPTION:**
Registration token 的資料結構。

**DATA_SCHEMA:**
```
RegistrationToken {
  id: UUID (primary key)
  user_id: UUID (foreign key → User, not null)
  token: String (unique, not null, random 32+ chars)
  created_at: DateTime (not null)
  expires_at: DateTime (not null, default +24 hours)
  used_at: DateTime (nullable)
  invalidated_at: DateTime (nullable)
}
```

**DIRECTION:** 儲存在資料庫中，由註冊和電子郵件模組管理

---

## 7. Traceability Matrix

| Requirement ID | Type | Title                                                        | Related Objective Criterion | Status   |
| -------------- | ---- | ------------------------------------------------------------ | --------------------------- | -------- |
| FR-ORG-001     | FR   | Organization Application                                     | SC-1, SC-2                  | proposed |
| FR-ORG-002     | FR   | First Admin Creation                                         | SC-2, SC-3                  | proposed |
| FR-ORG-003     | FR   | Single Admin Enforcement                                     | SC-3                        | proposed |
| FR-ORG-004     | FR   | Product Creation Authorization                               | SC-12                       | proposed |
| FR-ORG-005     | FR   | Product Organization Scope                                   | SC-13                       | proposed |
| FR-AUTH-001    | FR   | Email Global Uniqueness                                      | SC-11                       | proposed |
| FR-AUTH-002    | FR   | Email-Based Login with Org Context                           | SC-11                       | proposed |
| FR-AUTH-003    | FR   | Role-Based Access Control                                    | SC-1                        | proposed |
| FR-USER-001    | FR   | Admin Invite Member                                          | SC-4, SC-5                  | proposed |
| FR-USER-002    | FR   | Pending Registration State                                   | SC-5, SC-6, SC-8            | proposed |
| FR-USER-003    | FR   | Email-Based Password Setup                                   | SC-5, SC-6                  | proposed |
| FR-USER-004    | FR   | Member Quota Enforcement (3 Active Members, Excluding Admin) | SC-7                        | proposed |
| FR-USER-005    | FR   | Registration Email Resend & Email Editing                    | SC-9, SC-10                 | proposed |
| FR-USER-006    | FR   | Registration URL Expiry (7 Days)                             | SC-9, SC-10                 | proposed |
| FR-USER-007    | FR   | Delete Invited User                                          | SC-6                        | proposed |
| FR-USER-008    | FR   | Deactivate Active User                                       | SC-7                        | proposed |
| FR-PROD-001    | FR   | Product Creation by Admin                                    | SC-12                       | proposed |
| NFR-SEC-001    | NFR  | Password Hashing                                             | N/A                         | proposed |
| NFR-SEC-002    | NFR  | Email Verification                                           | N/A                         | proposed |
| NFR-SEC-003    | NFR  | Role-Based Access Control                                    | N/A                         | proposed |
| NFR-SEC-004    | NFR  | Organization Data Isolation                                  | N/A                         | proposed |
| NFR-PERF-001   | NFR  | Login Response Time                                          | N/A                         | proposed |
| NFR-PERF-002   | NFR  | User List Query Performance                                  | N/A                         | proposed |
| NFR-REL-001    | NFR  | Data Consistency                                             | N/A                         | proposed |
| NFR-USA-001    | NFR  | Clear Error Messages                                         | N/A                         | proposed |
| NFR-USA-002    | NFR  | Intuitive UI                                                 | N/A                         | proposed |
| BA-QUOTA-001   | BA   | Member Count Calculation                                     | SC-7                        | proposed |
| BA-ROLE-001    | BA   | Admin Single Authority                                       | SC-3                        | proposed |
| BA-ROLE-002    | BA   | Member Limited Permissions                                   | N/A                         | proposed |
| BA-EMAIL-001   | BA   | Email as Global Identifier                                   | SC-11                       | proposed |

---

## 8. Open Questions

| #   | Question                                           | Owner   | Status   |
| --- | -------------------------------------------------- | ------- | -------- |
| 1   | 已停用使用者的資料是否應保留（軟刪除）或永久刪除？ | SDS     | deferred |
| 2   | 編輯 invited email 時是否需要重新驗證新 email？    | SDS     | deferred |
| 3   | 停用/刪除使用者是否需要特殊權限或審核？            | Product | deferred |

---

## 9. Confirmation

**Status:** draft

此 SRS 已根據目標和訪談結果產生。待產品負責人和系統分析師審核並確認後，可標記為 `confirmed`，進而進行系統設計（SDS）和測試策略（STS）。

**Recommended next steps:**
1. 審核此 SRS 的需求完整性和準確性
2. 確認開放問題的答案
3. SRS 確認後，執行 `/adc-generate sds o02` 進行系統設計
4. 並行執行 `/adc-generate sts o02` 進行測試策略

---

## 10. Appendix: Change Tracking

本文檔第 1.0 版本為初始產生版本，基於目標訪談和澄清決定。日後修訂應記錄在 Change History 表格中，並在開放問題明確後更新相應需求。
