---
meta:
  id: "sds-o02"
  title: "Software Design Specification: SaaS Organization Onboarding"
  version: "1.0"
  status: "draft"
  requirements_baseline: "srs"
  author: human user
  generate: AI Model
  owner_role: "system-designer"
  created: "2026-08-13"
  updated: "2026-08-13"
refs:
  objective: "docs/formulation/objectives/o02-saas-organization-onboarding.md"
  boundary: "docs/workflow/boundaries/sds-b02-saas-organization-onboarding.md"
  requirements_baseline: "docs/specs/srs.md"
  interview: "docs/workflow/interviews/srs-i02-saas-organization-onboarding.md"
  impact_report: ""
  upstream:
    - "docs/specs/srs.md"
  primary: "docs/specs/srs.md"
  related:
    - "docs/design/u02-saas-organization-onboarding.md"
    - "docs/engineering/stack.md"
created: "2026-08-13"
updated: "2026-08-13"
---

# Software Design Specification (SDS)
## SaaS Organization Onboarding

> **Generation Boundary:** `docs/workflow/boundaries/sds-b02-saas-organization-onboarding.md`
>
> This document defines the abstract system design for SaaS Organization Onboarding. It remains implementation-neutral and serves as the bridge between requirements (SRS) and implementation strategies (CIS/CSS).

---

## Change History

| Version | Date       | Author   | Description                     |
| ------- | ---------- | -------- | ------------------------------- |
| 1.0     | 2026-08-13 | AI Model | Initial SDS generation from SRS |

---

## 1. Purpose & Scope

### 1.1 Purpose

本文檔定義 SaaS Organization Onboarding 功能的抽象系統設計。設計涵蓋核心元件、責任、互動、資料流、介面合約和跨切關注點，不涉及具體程式語言或實作框架細節。

此 SDS 指導系統開發、整合和驗證工作，確保設計符合 SRS 定義的 16 項功能需求、9 項非功能需求和 4 項業務規則。

### 1.2 Scope

此 SDS 涵蓋：
* 系統架構設計和多租戶隔離策略
* 核心領域模型（Organization, User, Product, RegistrationToken）
* 元件責任和通信模式
* 認證和授權流程設計
* 用戶邀請、註冊和狀態管理流程
* 成員配額和角色強制執行
* 介面設計（API contracts、資料結構）
* 跨切關注點（安全、錯誤處理、日誌）
* 操作考慮（多租戶管理、資料隔離）

此 SDS **不涵蓋**：
* 程式語言實作細節
* 具體框架選擇（FastAPI、React 配置）
* 資料庫 SQL 或 ORM 配置（由 CAS 處理）
* 測試策略和測試案例（由 STS 處理）
* 部署和基礎設施詳情

---

## 2. Architectural Overview

### 2.1 Multi-Tenant Architecture

系統採用**多租戶隔離架構**。每個 Organization 是獨立的租戶邊界：

```
┌─────────────────────────────────────────────────────┐
│ SaaS Platform                                       │
├─────────────────────────────────────────────────────┤
│ ┌──────────────────┐  ┌──────────────────┐         │
│ │ Organization 1   │  │ Organization 2   │  ...    │
│ ├──────────────────┤  ├──────────────────┤         │
│ │ - Users          │  │ - Users          │         │
│ │ - Products       │  │ - Products       │         │
│ │ - Data           │  │ - Data           │         │
│ └──────────────────┘  └──────────────────┘         │
│                                                     │
│ Shared Services:                                    │
│ - Authentication (Email-based)                      │
│ - Authorization (Role-based)                        │
│ - Email Service                                     │
└─────────────────────────────────────────────────────┘
```

**設計原則：**
- Email 作為全域唯一識別符，跨所有 Organization
- 登入後確定 Organization 上下文
- 所有查詢自動過濾當前 Organization 資料
- 核心服務（auth、email）共享，業務資料完全隔離

### 2.2 Layered Architecture

系統分為三層：

```
┌────────────────────────────────┐
│ Presentation Layer             │
│ (Forms, Pages, Components)     │
└────────────────────────────────┘
              ↓
┌────────────────────────────────┐
│ Application Layer              │
│ (API Endpoints, Workflows)     │
└────────────────────────────────┘
              ↓
┌────────────────────────────────┐
│ Domain/Data Layer              │
│ (Entities, Business Logic)     │
└────────────────────────────────┘
```

---

## 3. Domain Model

### 3.1 Core Entities

#### Entity: Organization (SDS-COMP-001)

**TITLE:** 組織實體

**DESCRIPTION:**
代表 SaaS 平台中的一個租戶組織。Organization 是所有資料的邊界容器。

**ATTRIBUTES:**
- `id`: UUID（主鍵）
- `name`: String（組織名稱，非空）
- `description`: String（組織描述，可選）
- `status`: Enum('active', 'suspended', 'deleted')（組織狀態）
- `created_at`: DateTime
- `updated_at`: DateTime

**RELATIONSHIPS:**
- 一對多：Organization → Users（該組織的所有使用者）
- 一對多：Organization → Products（該組織的所有產品）

**RESPONSIBILITIES:**
- 定義租戶邊界
- 存儲組織元資料
- 提供租戶隔離基礎

**TRACE:**
- SRS: FR-ORG-001, FR-ORG-002, FR-ORG-003
- BA: BA-QUOTA-001

---

#### Entity: User (SDS-COMP-002)

**TITLE:** 使用者實體

**DESCRIPTION:**
代表平台中的個人帳號。User 屬於唯一一個 Organization，並具有角色（admin 或 member）和狀態（invited、active、deactivated）。

**ATTRIBUTES:**
- `id`: UUID（主鍵）
- `email`: String（全域唯一，跨所有 Organization）
- `password_hash`: String（bcrypt 雜湊，invited 時為空）
- `organization_id`: UUID（外鍵 → Organization）
- `role`: Enum('admin', 'member')
- `status`: Enum('invited', 'active', 'deactivated')
- `created_at`: DateTime
- `updated_at`: DateTime
- `last_login_at`: DateTime（可選）

**CONSTRAINTS:**
- Email 全域唯一
- 每個 Organization 限一個 role='admin'
- active members（role='member', status='active'）上限 3 個
- invited 和 deactivated 用戶不計配額

**RELATIONSHIPS:**
- 多對一：User → Organization
- 一對多：User → RegistrationTokens（該用戶的所有註冊 token）

**RESPONSIBILITIES:**
- 管理用戶身分和認證資訊
- 追蹤用戶狀態生命週期
- 強制執行角色和權限

**STATE MACHINE:**
```
User Status Lifecycle:

  invited ──(password set)──→ active ──(deactivate)──→ deactivated
   ↓                            ↓                           ↓
(edit email)  (delete)    (normal use)            (no login, keep data)
(resend email)            (operations)            (can reactivate later)

invited 特性：
  - 無法登入
  - Admin 可編輯 email 或刪除
  - 不計配額

active 特性：
  - 可登入
  - 可使用系統功能
  - 計配額
  - Admin 可停用

deactivated 特性：
  - 無法登入
  - 資料保留（軟刪除）
  - 不計配額
  - 佔用的位置釋放
```

**TRACE:**
- SRS: FR-USER-001 through FR-USER-008, FR-AUTH-001, FR-AUTH-002
- BA: BA-ROLE-001, BA-ROLE-002, BA-EMAIL-001

---

#### Entity: Product (SDS-COMP-003)

**TITLE:** 產品實體

**DESCRIPTION:**
代表 Organization 內的產品或專案單位。Product 必須屬於某個 Organization，且只能由 admin 建立。

**ATTRIBUTES:**
- `id`: UUID（主鍵）
- `organization_id`: UUID（外鍵 → Organization，非空）
- `name`: String（產品名稱，非空）
- `description`: String（產品描述，可選）
- `status`: Enum('active', 'archived')
- `created_at`: DateTime
- `updated_at`: DateTime
- `created_by`: UUID（建立者 User ID）

**CONSTRAINTS:**
- 必須屬於某個 Organization
- 建立者必須是該 Organization 的 admin
- 無孤立產品

**RELATIONSHIPS:**
- 多對一：Product → Organization
- 多對一：Product → User（created_by）

**RESPONSIBILITIES:**
- 代表 Organization 的業務單位
- 提供產品層級的邊界和組織
- 為後續 RAG、授權等功能奠定基礎

**TRACE:**
- SRS: FR-ORG-004, FR-ORG-005, FR-PROD-001

---

#### Entity: RegistrationToken (SDS-COMP-004)

**TITLE:** 註冊令牌實體

**DESCRIPTION:**
代表發送給 invited 用戶的一次性密碼設定連結。Token 有 7 天有效期，使用後或重新寄送時標註失效。

**ATTRIBUTES:**
- `id`: UUID（主鍵）
- `user_id`: UUID（外鍵 → User）
- `token`: String（唯一隨機令牌，32+ 字元）
- `created_at`: DateTime
- `expires_at`: DateTime（created_at + 7 days）
- `used_at`: DateTime（可選，首次使用時設置）
- `invalidated_at`: DateTime（可選，重新寄送時設置）

**CONSTRAINTS:**
- Token 全域唯一
- 有效期限：7 天
- 使用後不可再用
- 重新寄送時舊 token 失效

**RELATIONSHIPS:**
- 多對一：RegistrationToken → User

**RESPONSIBILITIES:**
- 管理密碼設定 URL 的生命週期
- 驗證 token 有效性（未過期、未使用、未失效）
- 追蹤使用狀態

**TRACE:**
- SRS: FR-USER-003, FR-USER-005, FR-USER-006

---

### 3.2 Value Objects

#### Value: Email

全域唯一的電子郵件識別符。

**ATTRIBUTES:**
- `address`: String（標準化格式）

**INVARIANTS:**
- 全域唯一（跨所有 Organization）
- 有效的電子郵件格式
- 標準化（小寫、去空白）

**TRACE:**
- SRS: FR-AUTH-001, BA-EMAIL-001

---

#### Value: Role

用戶在 Organization 內的角色。

**VALUES:**
- `admin`: Organization 管理員（1 個/Organization）
- `member`: 普通成員（最多 3 個 active/Organization）

**RESPONSIBILITIES:**
- 控制用戶權限
- 決定可執行的操作

**TRACE:**
- SRS: FR-AUTH-003, BA-ROLE-001, BA-ROLE-002

---

#### Value: UserStatus

用戶帳號的生命週期狀態。

**VALUES:**
- `invited`: 已邀請，密碼待設定
- `active`: 已激活，可正常使用
- `deactivated`: 已停用，無法登入

**STATE TRANSITIONS:**
- invited → active（設定密碼）
- active → deactivated（停用）
- invited 可 delete、edit email
- deactivated 無操作（軟刪除）

**TRACE:**
- SRS: FR-USER-002, FR-USER-004, FR-USER-007, FR-USER-008

---

## 4. Design Components

### 4.1 Authentication Service (SDS-COMP-005)

**TITLE:** 驗證服務

**DESCRIPTION:**
負責用戶身分驗證、登入管理和工作階段創建。

**RESPONSIBILITIES:**
- 驗證 email 和密碼
- 查詢 email 對應的 Organization 上下文
- 建立並管理工作階段/Token
- 提供當前使用者上下文（email、organization_id、role）

**INTERACTIONS:**
- User 儲存庫：查詢、更新
- 加密服務：密碼驗證

**INTERFACE:**
```
authenticate(email: String, password: String) → {
  user_id: UUID,
  email: String,
  organization_id: UUID,
  role: Role,
  token: String (JWT or session ID)
}

validateToken(token: String) → UserContext {
  user_id: UUID,
  email: String,
  organization_id: UUID,
  role: Role
}

logout(token: String) → void
```

**TRACE:**
- SRS: FR-AUTH-001, FR-AUTH-002, NFR-SEC-001

---

### 4.2 Authorization Service (SDS-COMP-006)

**TITLE:** 授權服務

**DESCRIPTION:**
根據用戶角色（admin / member）控制操作權限。

**RESPONSIBILITIES:**
- 檢查用戶是否為 admin
- 檢查用戶是否屬於目標 Organization
- 決定用戶是否可執行特定操作

**OPERATIONS:**
```
canInviteMember(user: User, organization_id: UUID) → Boolean
  // 必須是 admin 且屬於該 Organization

canCreateProduct(user: User, organization_id: UUID) → Boolean
  // 必須是 admin 且屬於該 Organization

isAdmin(user: User) → Boolean
  // 角色是否為 admin

isMember(user: User) → Boolean
  // 角色是否為 member
```

**TRACE:**
- SRS: FR-AUTH-003, FR-ORG-004, FR-PROD-001

---

### 4.3 Organization Service (SDS-COMP-007)

**TITLE:** 組織服務

**DESCRIPTION:**
管理組織建立和第一位 admin 的自動化。

**RESPONSIBILITIES:**
- 建立新 Organization
- 驗證組織名稱
- 自動建立第一位 admin 用戶
- 事務性保證組織和首 admin 的同步建立

**OPERATIONS:**
```
createOrganization(name: String, description: String?, 
                  adminEmail: String, adminPassword: String) → Organization {
  
  事務：
  1. 驗證 adminEmail 全域唯一
  2. 建立 Organization 記錄
  3. 建立 admin User 記錄（status=active, role=admin）
  4. 密碼雜湊和存儲
  
  返回：Organization 物件（含 admin 資訊）
}

getOrganization(org_id: UUID) → Organization
```

**TRACE:**
- SRS: FR-ORG-001, FR-ORG-002, FR-ORG-003, NFR-REL-001

---

### 4.4 User Management Service (SDS-COMP-008)

**TITLE:** 使用者管理服務

**DESCRIPTION:**
管理成員邀請、狀態轉換和操作（編輯、刪除、停用）。

**RESPONSIBILITIES:**
- 邀請新成員（建立 invited 用戶 + 註冊 token）
- 驗證成員配額（最多 3 active members）
- 管理狀態轉換（invited → active）
- 支援 admin 操作（編輯、刪除、停用）

**OPERATIONS:**
```
inviteMember(organization_id: UUID, email: String) → {
  user_id: UUID,
  status: 'invited',
  tokenId: UUID
}
// 檢查配額：active members < 3

deleteInvitedUser(user_id: UUID) → void
// 刪除 invited 用戶和其 token

editInvitedEmail(user_id: UUID, newEmail: String) → {
  user_id: UUID,
  newEmail: String,
  newTokenId: UUID  // 新 token 已發送
}
// 驗證新 email 全域唯一

deactivateActiveUser(user_id: UUID) → void
// 設置 status = 'deactivated'
// 釋放配額位置

resendRegistrationEmail(user_id: UUID) → {
  tokenId: UUID,
  expiresAt: DateTime
}
// 新 token，舊 token 失效
```

**QUOTA LOGIC:**
```
countActiveMembers(organization_id: UUID) → Integer
  SELECT COUNT(*) 
  FROM users 
  WHERE organization_id = org_id 
    AND role = 'member' 
    AND status = 'active'

canInvite(organization_id: UUID) → Boolean
  RETURN countActiveMembers(organization_id) < 3
```

**TRACE:**
- SRS: FR-USER-001 through FR-USER-008, BA-QUOTA-001, NFR-REL-001

---

### 4.5 Registration Service (SDS-COMP-009)

**TITLE:** 註冊服務

**DESCRIPTION:**
處理 invited 用戶透過 email 連結完成密碼設定的流程。

**RESPONSIBILITIES:**
- 驗證 registration token（未過期、未使用、未失效）
- 驗證密碼強度
- 設置密碼並轉換用戶狀態為 active
- 標記 token 為已使用

**OPERATIONS:**
```
validateRegistrationToken(token: String) → {
  user_id: UUID,
  email: String,
  isValid: Boolean,
  expiresAt: DateTime
}
// 檢查：
// - token 存在
// - now < expires_at
// - used_at 為空
// - invalidated_at 為空

completeRegistration(token: String, password: String) → {
  user_id: UUID,
  status: 'active'
}
// 事務：
// 1. 驗證 token
// 2. 驗證密碼強度（8+ chars, uppercase, lowercase, number, special）
// 3. 雜湊密碼
// 4. 更新 user.password_hash 和 status='active'
// 5. 設置 token.used_at = now
```

**TOKEN EXPIRY:**
```
expires_at = created_at + 7 days

當 now > expires_at，token 無效
錯誤：「連結已過期」

Admin 重新寄送：
- 建立新 RegistrationToken（expires_at = now + 7 days）
- 設置舊 token.invalidated_at = now
```

**TRACE:**
- SRS: FR-USER-003, FR-USER-005, FR-USER-006, NFR-SEC-002

---

### 4.6 Product Service (SDS-COMP-010)

**TITLE:** 產品服務

**DESCRIPTION:**
管理產品的建立和查詢。只有 admin 可建立產品。

**RESPONSIBILITIES:**
- 建立新產品（admin 專屬）
- 驗證 admin 身份
- 查詢組織產品列表

**OPERATIONS:**
```
createProduct(organization_id: UUID, user: User, 
             name: String, description: String?) → Product {
  
  檢查：
  - user.organization_id == organization_id
  - user.role == 'admin'
  
  建立 Product：
  - id: UUID
  - organization_id
  - name
  - description
  - status: 'active'
  - created_by: user.id
  - created_at: now
}

getProducts(organization_id: UUID) → List[Product]
```

**TRACE:**
- SRS: FR-ORG-004, FR-ORG-005, FR-PROD-001, BA-ROLE-001

---

## 5. Data Flow & Interaction Scenarios

### 5.1 Organization Application Flow (SDS-FLOW-001)

**TITLE:** 組織申請流程

```
User Form → OrganizationService.createOrganization()
  ↓
  事務開始：
  1. Email 全域唯一性檢查
  2. Organization 記錄建立
  3. First Admin User 建立（status=active, role=admin）
  4. Admin 密碼雜湊和存儲
  5. 事務提交
  ↓
成功 → Dashboard 登入
失敗 → 錯誤訊息重試
```

**涉及元件：**
- Organization Service
- User 儲存庫
- Email Validation Service
- Password Hashing Service

**TRACE:**
- SRS: FR-ORG-001, FR-ORG-002, FR-ORG-003

---

### 5.2 Member Invitation Flow (SDS-FLOW-002)

**TITLE:** 成員邀請流程

```
Admin 點擊邀請 → UserManagementService.inviteMember(email)
  ↓
  1. 檢查配額：countActiveMembers < 3
  2. Email 全域唯一性檢查
  3. 建立 User 記錄（status=invited, role=member）
  4. 建立 RegistrationToken（expires_at = now + 7 days）
  5. EmailService.send(email, registration_link)
  ↓
成功 → "邀請已發送" 訊息，列表更新
失敗 → "配額已滿" 或 "Email 已使用" 等錯誤
```

**涉及元件：**
- Authorization Service（檢查 admin）
- User Management Service
- User 儲存庫
- RegistrationToken 儲存庫
- Email Service

**TRACE:**
- SRS: FR-USER-001, FR-USER-004, BA-QUOTA-001

---

### 5.3 Password Setup via Email Link (SDS-FLOW-003)

**TITLE:** 密碼設定流程（Email 連結）

```
User 開啟 email → Registration URL
  ↓
  1. RegistrationService.validateRegistrationToken(token)
  2. Token 有效性檢查（未過期、未使用、未失效）
  ↓
有效 → 顯示密碼設定表單
無效 → 錯誤訊息，建議 admin 重新寄送
  ↓
User 設定密碼 → RegistrationService.completeRegistration(token, password)
  ↓
  事務：
  1. Token 驗證
  2. 密碼強度驗證
  3. User.password_hash 更新
  4. User.status = 'active'
  5. RegistrationToken.used_at = now
  ↓
成功 → "註冊完成" 訊息，自動重定向登入頁面
失敗 → 錯誤訊息
```

**涉及元件：**
- Registration Service
- User 儲存庫
- RegistrationToken 儲存庫
- Password Hashing Service
- Validation Service

**TRACE:**
- SRS: FR-USER-003, FR-USER-005, FR-USER-006

---

### 5.4 Deactivate Member Flow (SDS-FLOW-004)

**TITLE:** 停用成員流程

```
Admin 點擊停用 → UserManagementService.deactivateActiveUser(user_id)
  ↓
  檢查：
  1. admin 屬於正確 Organization
  2. target user 屬於同一 Organization
  ↓
  事務：
  1. User.status = 'deactivated'（軟刪除）
  2. 配額計數更新（該位置釋放）
  3. 記錄操作日誌（audit）
  ↓
成功 → "成員已停用" 訊息，UI 更新
失敗 → 錯誤訊息
```

**涉及元件：**
- Authorization Service
- User Management Service
- User 儲存庫
- Audit Logger

**TRACE:**
- SRS: FR-USER-008, NFR-SEC-004

---

## 6. API Interface Design

### 6.1 Authentication Endpoints (SDS-INT-001)

**TITLE:** 驗證 API 介面

```
POST /api/v1/auth/login
  Input: { email, password }
  Output: {
    token: String (JWT or Session ID),
    user_id: UUID,
    organization_id: UUID,
    role: 'admin' | 'member'
  }
  Errors: 401 (invalid credentials), 403 (not activated)

POST /api/v1/auth/register
  Input: { token, password }
  Output: { user_id, email, status: 'active' }
  Errors: 400 (invalid token), 401 (token expired)

POST /api/v1/auth/logout
  Input: { token }
  Output: { success: true }
```

**TRACE:**
- SRS: FR-AUTH-001, FR-AUTH-002, FR-USER-003

---

### 6.2 Organization Endpoints (SDS-INT-002)

**TITLE:** 組織 API 介面

```
POST /api/v1/organizations
  Input: {
    name: String,
    description?: String,
    adminEmail: String,
    adminPassword: String
  }
  Output: {
    id: UUID,
    name: String,
    status: 'active',
    created_at: DateTime
  }
  Errors: 400 (validation), 409 (email exists)

GET /api/v1/organizations/{org_id}
  Auth: Required (token)
  Output: Organization object
  Errors: 404, 403 (not member)
```

**TRACE:**
- SRS: FR-ORG-001, FR-ORG-002, FR-ORG-003

---

### 6.3 User Management Endpoints (SDS-INT-003)

**TITLE:** 使用者管理 API 介面

```
POST /api/v1/organizations/{org_id}/members/invite
  Auth: Required (token, must be admin)
  Input: { email: String }
  Output: { user_id, status: 'invited', tokenId }
  Errors: 400, 401, 403 (not admin), 409 (quota full)

DELETE /api/v1/organizations/{org_id}/members/{user_id}
  Auth: Required (token, must be admin)
  Output: { success: true }
  Errors: 404, 403

PATCH /api/v1/organizations/{org_id}/members/{user_id}
  Auth: Required (token, must be admin)
  Input: { email?: String, action?: 'deactivate' }
  Output: User object
  Errors: 400, 403, 409

POST /api/v1/organizations/{org_id}/members/{user_id}/resend-email
  Auth: Required (token, must be admin)
  Output: { tokenId, expiresAt }
  Errors: 404, 403
```

**TRACE:**
- SRS: FR-USER-001 through FR-USER-008

---

### 6.4 Product Endpoints (SDS-INT-004)

**TITLE:** 產品 API 介面

```
POST /api/v1/organizations/{org_id}/products
  Auth: Required (token, must be admin)
  Input: { name: String, description?: String }
  Output: {
    id: UUID,
    organization_id: UUID,
    name: String,
    created_by: UUID
  }
  Errors: 400, 401, 403 (not admin)

GET /api/v1/organizations/{org_id}/products
  Auth: Required (token)
  Output: List[Product]
  Errors: 404, 403 (not member)
```

**TRACE:**
- SRS: FR-ORG-004, FR-ORG-005, FR-PROD-001

---

## 7. Cross-Cutting Concerns

### 7.1 Data Isolation (SDS-XCUT-001)

**TITLE:** 多租戶資料隔離

**DESCRIPTION:**
所有資料查詢必須根據當前登入使用者的 organization_id 進行過濾。

**MECHANISM:**
```
// 在每個 API 端點強制執行：
currentUser = AuthenticationService.validateToken(token)
query.where(organization_id = currentUser.organization_id)

// 禁止跨 Organization 查詢：
// ❌ SELECT * FROM users  (無過濾，錯誤)
// ✅ SELECT * FROM users WHERE organization_id = ? (正確)
```

**ENFORCEMENT:**
- 每個 API 端點檢查登入用戶的 organization_id
- 資料庫查詢自動包含 organization_id 過濾
- 存儲庫層提供組織感知的查詢方法

**TRACE:**
- SRS: NFR-SEC-004

---

### 7.2 Email Uniqueness (SDS-XCUT-002)

**TITLE:** Email 全域唯一性

**DESCRIPTION:**
Email 作為全域唯一識別符跨所有 Organization。

**MECHANISM:**
```
CREATE UNIQUE INDEX idx_users_email ON users(email)

// 新建或編輯時檢查：
IF email_exists_anywhere(newEmail) THEN
  THROW DuplicateEmailError
END IF
```

**ENFORCEMENT:**
- 資料庫層 UNIQUE 約束
- 應用層驗證（double-check）

**TRACE:**
- SRS: FR-AUTH-001, BA-EMAIL-001

---

### 7.3 Role-Based Access Control (SDS-XCUT-003)

**TITLE:** 基於角色的存取控制

**DESCRIPTION:**
根據用戶角色（admin / member）限制操作權限。

**RULES:**
```
admin 可以：
  - 邀請成員
  - 編輯/刪除 invited 成員
  - 停用 active 成員
  - 建立產品
  - 查看組織成員和產品

member 可以：
  - 查看其他成員資訊
  - 查看組織產品
  - （後續功能）使用 RAG、訪問文件等

非成員：
  - 無任何操作權限
```

**ENFORCEMENT:**
```
// 在 API 層檢查：
requireAdmin(currentUser)  // 邀請成員
requireMember(currentUser) // 查看成員
requireSameOrganization(currentUser, targetUser)
```

**TRACE:**
- SRS: FR-AUTH-003, BA-ROLE-001, BA-ROLE-002

---

### 7.4 Quota Management (SDS-XCUT-004)

**TITLE:** 成員配額管理

**DESCRIPTION:**
每個組織限制最多 3 個 active members（不計 admin）。

**MECHANISM:**
```
BEFORE_INVITE:
  activeCount = SELECT COUNT(*) FROM users
    WHERE organization_id = ? AND role = 'member' AND status = 'active'
  
  IF activeCount >= 3 THEN
    THROW QuotaExceededError
  END IF

WHEN_INVITED_BECOMES_ACTIVE:
  activeCount += 1 (自動更新)

WHEN_DEACTIVATED:
  activeCount -= 1 (釋放配額)

WHEN_DELETED:
  activeCount -= 1 (if was active)
```

**ENFORCEMENT:**
- 應用層：邀請前檢查
- 資料庫層：可選觸發器確保一致性

**TRACE:**
- SRS: BA-QUOTA-001, FR-USER-004

---

## 8. Error Handling Strategy

### 8.1 Authentication Errors (SDS-ERR-001)

**TITLE:** 驗證錯誤處理

```
InvalidCredentialsError (401):
  - Email 不存在或密碼錯誤
  - 回應：「Email 或密碼不正確」
  - 不洩露具體原因（安全最佳實踐）

NotActivatedError (403):
  - User 狀態為 'invited'
  - 回應：「帳號尚未激活」或「請檢查註冊電子郵件」

ExpiredTokenError (401):
  - Session/JWT 已過期
  - 回應：「工作階段已過期，請重新登入」
  - 自動重定向登入頁面

InvalidTokenError (400):
  - Registration token 無效
  - 回應：「連結無效或已過期」
  - 建議重新寄送或聯繫 admin
```

**TRACE:**
- SRS: NFR-USA-001

---

### 8.2 Authorization Errors (SDS-ERR-002)

**TITLE:** 授權錯誤處理

```
PermissionDeniedError (403):
  - User 無權執行操作（例如非 admin 嘗試邀請）
  - 回應：「您無權執行此操作」
  - 後端拒絕，隱藏功能

CrossOrganizationAccessError (403):
  - User 嘗試訪問其他 Organization 資料
  - 回應：「無法訪問此資源」
  - 記錄為安全警報
```

**TRACE:**
- SRS: NFR-SEC-003, NFR-USA-001

---

### 8.3 Quota Errors (SDS-ERR-003)

**TITLE:** 配額錯誤處理

```
QuotaExceededError (409):
  - 嘗試邀請超過 3 個成員
  - 回應：「成員已滿。請停用現有成員後再邀請。」
  - UI：禁用邀請按鈕或顯示警告

DuplicateEmailError (409):
  - Email 已被使用
  - 回應：「此 Email 已被使用」
  - 建議使用其他 email 或登入
```

**TRACE:**
- SRS: BA-QUOTA-001, FR-AUTH-001

---

### 8.4 Validation Errors (SDS-ERR-004)

**TITLE:** 驗證錯誤處理

```
InvalidEmailFormatError (400):
  - Email 格式無效
  - 回應：「請輸入有效的電子郵件」

PasswordStrengthError (400):
  - 密碼不符要求（8+ chars, 大小寫, 數字, 特殊字元）
  - 回應：「密碼必須至少 8 個字元，含大小寫、數字和特殊符號」
  - UI：實時密碼強度檢查器

NameValidationError (400):
  - 組織或產品名稱無效
  - 回應：「名稱長度應在 3-100 字元之間」
```

**TRACE:**
- SRS: NFR-USA-001, NFR-USA-002

---

## 9. Operational Design

### 9.1 Multi-Tenant Operations (SDS-OPS-001)

**TITLE:** 多租戶操作

**CONSIDERATIONS:**
- 每個 Organization 的資料物理隔離（邏輯層級）
- 監控工具應能按 Organization 隔離指標
- 租戶級別的備份和恢復
- 租戶停用不影響其他組織
- 審計日誌應記錄租戶上下文

**TRACE:**
- SRS: NFR-SEC-004

---

### 9.2 Email Service Integration (SDS-OPS-002)

**TITLE:** Email 服務集成

**FLOWS:**
1. **邀請 email**：包含 registration URL（7 天有效）
2. **編輯 email**：舊 URL 失效，新 URL 發送
3. **重新寄送**：生成新 URL 或使用現有未過期 URL

**RELIABILITY:**
- Email 失敗不阻止 User 建立（異步重試）
- Admin 可手動重新寄送
- 記錄所有 email 發送試圖

**TRACE:**
- SRS: FR-USER-005, FR-USER-006, NFR-USA-001

---

### 9.3 Audit & Logging (SDS-OPS-003)

**TITLE:** 稽核和日誌

**AUDIT EVENTS:**
- 組織建立
- 成員邀請、刪除、停用
- 密碼重設
- 登入（成功和失敗）
- 授權失敗（跨組織訪問嘗試）

**LOG FIELDS:**
- timestamp
- event_type
- user_id / email
- organization_id
- resource_id (if applicable)
- action (邀請、刪除等)
- result (成功、失敗 + 錯誤碼)

**TRACE:**
- SRS: NFR-SEC-*, NFR-USA-*

---

## 10. Design Assumptions & Open Questions

### 10.1 Assumptions

1. **Email 可靠性**：假設 Email Service 可靠，郵件最終會送達
2. **無跨組織查詢**：假設應用邏輯不需要跨 Organization 報告或資料
3. **軟刪除足夠**：假設停用（軟刪除）滿足合規性，無需硬刪除
4. **7 天 URL 期限**：假設 7 天對用戶和安全性都足夠
5. **3 成員限制**：假設 MVP 中 3 個成員上限符合商業模式

### 10.2 Open Questions (Deferred to CIS/CSS)

| #   | Question                                       | Deferred To |
| --- | ---------------------------------------------- | ----------- |
| 1   | 資料庫選擇（SQLite vs PostgreSQL）是否有影響？ | CAS         |
| 2   | 是否使用事件溯源或傳統事務日誌？               | CIS         |
| 3   | 快取策略（Redis vs 記憶體）?                   | CIS         |
| 4   | JWT 或 Session Cookie？                        | CAS         |
| 5   | 異步 email 發送的隊列選擇？                    | CIS         |

---

## Appendix A: Traceability Matrix (SDS to SRS)

| SDS 元件                           | SRS 需求                      | 覆蓋狀態 |
| ---------------------------------- | ----------------------------- | -------- |
| SDS-COMP-001 (Organization)        | FR-ORG-001, 002, 003          | ✅        |
| SDS-COMP-002 (User)                | FR-USER-001 to 008, FR-AUTH-* | ✅        |
| SDS-COMP-003 (Product)             | FR-ORG-004, 005, FR-PROD-001  | ✅        |
| SDS-COMP-004 (RegistrationToken)   | FR-USER-003, 005, 006         | ✅        |
| SDS-COMP-005 (AuthService)         | FR-AUTH-001, 002              | ✅        |
| SDS-COMP-006 (AuthzService)        | FR-AUTH-003                   | ✅        |
| SDS-COMP-007 (OrgService)          | FR-ORG-001, 002, 003          | ✅        |
| SDS-COMP-008 (UserMgmtService)     | FR-USER-001 to 008            | ✅        |
| SDS-COMP-009 (RegistrationService) | FR-USER-003, 005, 006         | ✅        |
| SDS-COMP-010 (ProductService)      | FR-ORG-004, 005, FR-PROD-001  | ✅        |
| SDS-XCUT-*                         | NFR-SEC-*, NFR-PERF-*, BA-*   | ✅        |

---

## Appendix B: Notes

此 SDS 定義了 Organization Onboarding 功能的抽象系統設計。設計完全跟蹤 SRS 的 16 項 FR、9 項 NFR 和 4 項 BA 需求。

後續階段（CAS、CIS、CSS）應遵循此設計，但可在實作細節上進行優化（例如技術棧、框架選擇、部署架構）。

所有開放問題（資料庫、快取、隊列）已延遲到適當的規格階段（CAS / CIS）。
