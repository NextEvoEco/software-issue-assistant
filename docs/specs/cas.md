---
meta:
  id: "cas-o02-saas-organization-onboarding"
  type: "specification"
  title: "SaaS Organization Onboarding - Coding Architecture Specification"
  status: "draft"
  phase: "specification"
  owner_role: "coding-architect"
  created: "2026-08-13"
  updated: "2026-08-13"
version:
  version: "1.0"
  status: "draft"
  date: "2026-08-13"
  author: "AI Model"
refs:
  objective: "docs/formulation/objectives/o02-saas-organization-onboarding.md"
  boundary: "docs/workflow/boundaries/cas-b02-saas-organization-onboarding.md"
  interview: ""
  impact_report: ""
  upstream:
    - "docs/engineering/stack.md"
  primary: "docs/engineering/stack.md"
  related:
    - "docs/specs/srs.md"
    - "docs/specs/sds.md"
---

# Coding Architecture Specification (CAS)

> Generation Boundary: `docs/workflow/boundaries/cas-b02-saas-organization-onboarding.md`
> Objective: `docs/formulation/objectives/o02-saas-organization-onboarding.md`

---

## Change History

| Version | Date       | Author   | Description      |
| ------- | ---------- | -------- | ---------------- |
| 1.0     | 2026-08-13 | AI Model | Initial creation |

---

## 1. Introduction

### 1.1 Purpose

本文定義 SaaS Organization Onboarding 功能的編碼架構規格（CAS）。CAS 描述編程層級的架構約束、技術棧在該功能中的應用、模組責任邊界、框架級介面設計和跨切關注點的實現方式。

CAS 基於確認的技術棧（Python 3.12 + FastAPI、TypeScript + React、SQLite、ChromaDB），並為後續的實作策略（CIS）和程式碼結構規格（CSS）提供框架。

### 1.2 Scope

* 前端編程架構（React component 層級、TypeScript 型別系統）
* 後端編程架構（FastAPI route 層級、service 層級、repository 層級）
* 多租戶隔離的編程層實現（scope 參數傳遞、認證上下文）
* 技術棧在認證、授權、資料隔離中的應用

### 1.3 Definitions, Acronyms, Abbreviations

| Term             | Description                                  |
| ---------------- | -------------------------------------------- |
| SDS              | System Design Specification（抽象設計）      |
| CIS              | Implementation Strategy（實作策略）          |
| CSS              | Code Structure and Conventions（程式碼結構） |
| REST API         | Representational State Transfer 架構風格     |
| BYOK             | Bring Your Own Key（使用者自帶金鑰）         |
| Scope            | 租戶隔離邊界（organization/product/user）    |
| Service Layer    | 業務邏輯層（FastAPI 服務類）                 |
| Repository Layer | 資料訪問層（SQLite、ChromaDB 訪問）          |

### 1.4 References

* `docs/engineering/stack.md` — 已確認技術棧
* `docs/specs/srs.md` — 功能和非功能需求
* `docs/specs/sds.md` — 抽象系統設計
* `docs/design/u02-saas-organization-onboarding.md` — UI 設計

### 1.5 Document Overview

本文由以下主要章節組成：
- **第 2 章**：架構上下文和原則
- **第 3 章**：模組結構
- **第 4 章**：架構約束
- **第 5 章**：介面架構
- **第 6 章**：技術決定和替代方案

---

## 2. Architectural Context

### 2.1 Context Overview

SaaS Organization Onboarding 在編程層由以下架構層級組成：

**前端架構**：
- React Single Page Application（SPA）
- TypeScript 型別系統確保型別安全
- Component 層級責任分明：表單、列表、狀態管理

**後端架構**：
- FastAPI 應用作為 HTTP API server
- 三層架構：Route Layer → Service Layer → Repository Layer
- Service Layer 實現業務邏輯
- Repository Layer 封裝資料訪問（SQLite）

**資料架構**：
- SQLite 為結構化資料儲存（Organization、User、Product、RegistrationToken）
- 每個租戶（organization）有獨立的邏輯隔離

### 2.2 Architectural Principles

1. **多租戶隔離優先**（CAS-ARCH-001）
   - 所有 API 路由必須強制套用 organization scope
   - Scope 由 server-side 認證上下文決定，不信任前端傳入
   - Database 查詢必須包含 organization_id 過濾

2. **認證上下文集中管理**（CAS-ARCH-002）
   - 每個 API 請求在 server-side 維護 authenticated user context
   - User context 包含 user_id、organization_id、role
   - Middleware 負責在每個 handler 前建立 context

3. **分層責任明確**（CAS-ARCH-003）
   - Route Layer：HTTP protocol handling（FastAPI routes）
   - Service Layer：業務邏輯（transaction、validation、quota）
   - Repository Layer：資料訪問（SQL query、ORM）
   - 層級間透過定義的 interface 通訊

4. **錯誤處理一致**（CAS-ARCH-004）
   - 所有層級的錯誤統一映射為 HTTP status code
   - Server-side 錯誤日誌記錄，回應不洩漏實作細節

---

### 2.3 Architectural Layers

#### 前端架構層級

```
┌─────────────────────────────────────┐
│      React Component Layer          │
│  (UI Components, Forms, Lists)      │
│  TypeScript Type System             │
└─────────────────────────────────────┘
         ↓ Uses
┌─────────────────────────────────────┐
│    State Management Layer           │
│   (React Context, Props)            │
└─────────────────────────────────────┘
         ↓ Calls
┌─────────────────────────────────────┐
│     API Client Layer                │
│  (Fetch/Axios, Request/Response)    │
└─────────────────────────────────────┘
         ↓ HTTP
      [Backend API]
```

#### 後端架構層級

```
┌─────────────────────────────────────┐
│     FastAPI Route Layer             │
│   (HTTP routes, request parsing)    │
│   (Authentication Middleware)       │
└─────────────────────────────────────┘
         ↓ Calls
┌─────────────────────────────────────┐
│      Service Layer                  │
│  (OrganizationService,              │
│   AuthenticationService,            │
│   UserManagementService,            │
│   ProductService)                   │
└─────────────────────────────────────┘
         ↓ Uses
┌─────────────────────────────────────┐
│     Repository Layer                │
│  (SQLite ORM, Query Builder)        │
└─────────────────────────────────────┘
         ↓ Accesses
┌─────────────────────────────────────┐
│    SQLite Database                  │
│  (Structured Data Storage)          │
└─────────────────────────────────────┘
```

---

## 3. Module Structure

### 3.1 前端模組

#### CAS-MODULE-FE-001: Organization Application Component

**責任**
- 組織申請表單的 React component
- 表單驗證（必填欄位、email 格式、密碼強度）
- 提交表單至後端 API

**依賴**
- API Client（HTTP request）
- State Management（form state）
- UI Component Library（form input、button、error message）

**介面**
- 輸入：使用者填入的表單數據（organization_name、first_user_email、password）
- 輸出：成功訊息或錯誤訊息

**追蹤**
- SRS: FR-ORG-001（組織申請）
- SDS: SDS-COMP-001（Organization component）

#### CAS-MODULE-FE-002: Member Management Component

**責任**
- 成員列表展示（invited、active、deactivated 狀態）
- 成員操作下拉選單（edit、delete、deactivate、resend invitation）
- 新成員邀請表單

**依賴**
- API Client（fetch member list、update member、invite member）
- State Management（member list state）
- UI Component Library（table、dropdown、modal）

**介面**
- 輸入：organization context
- 輸出：member list、action results

**追蹤**
- SRS: FR-USER-002、FR-USER-003、FR-USER-004、FR-USER-005（成員管理）
- SDS: SDS-COMP-002、SDS-FLOW-002（User Management flow）

#### CAS-MODULE-FE-003: Password Setup Component

**責任**
- 從電子郵件連結進入密碼設定頁面
- 提取 registration token 從 URL
- 顯示密碼設定表單並驗證強度
- 提交至後端完成註冊

**依賴**
- URL parsing（從 query parameter 提取 token）
- API Client（password setup endpoint）
- State Management（password state）

**介面**
- 輸入：URL query parameter（registration token）
- 輸出：password setup success 或 error

**追蹤**
- SRS: FR-USER-001（成員邀請），FR-AUTH-002（密碼設定）
- SDS: SDS-FLOW-003（Password Setup Flow）

#### CAS-MODULE-FE-004: Product Creation Component

**責任**
- 產品建立表單（admin only）
- 表單驗證
- 提交至後端 API

**依賴**
- API Client（product creation endpoint）
- Authorization Check（admin only）

**介面**
- 輸入：產品名稱、描述
- 輸出：success 或 error

**追蹤**
- SRS: FR-PROD-001（產品建立）
- SDS: SDS-COMP-003（Product component）

---

### 3.2 後端模組

#### CAS-MODULE-BE-001: FastAPI Route Layer

**責任**
- HTTP request/response handling
- 路由定義
- Request validation（Pydantic models）
- 認證 middleware（提取和驗證 token）
- Authorization decorator（檢查角色和 scope）
- 錯誤回應映射

**依賴**
- FastAPI framework
- Pydantic（request/response model）
- Authentication service（token 驗證）

**介面**
- 輸入：HTTP request（headers、body、path parameters）
- 輸出：HTTP response（JSON body、status code）

**路由組**：
- Auth Routes（/auth/login、/auth/logout）
- Organization Routes（/organizations）
- User Management Routes（/organizations/{org_id}/users）
- Product Routes（/organizations/{org_id}/products）

**追蹤**
- SRS: 所有 API 相關需求（FR-AUTH-*、FR-ORG-*、FR-USER-*、FR-PROD-*）

#### CAS-MODULE-BE-002: Organization Service

**責任**
- 組織申請邏輯
- 檢查 email 全域唯一性
- 建立 organization 記錄
- 建立第一位 admin user
- 返回組織信息

**依賴**
- User Repository
- Organization Repository
- Email validation service

**介面**
- 輸入：OrganizationApplicationRequest（organization_name、first_user_email、password）
- 輸出：OrganizationResponse（organization_id、first_user_info）
- 例外：DuplicateEmailException、ValidationException

**追蹤**
- SRS: FR-ORG-001（組織申請），BA-EMAIL-001（email 唯一性）
- SDS: SDS-COMP-001（Organization Service）

#### CAS-MODULE-BE-003: Authentication Service

**責任**
- 使用者登入驗證
- Token 產生和簽章
- Token 驗證和解析
- Session 管理（可選）

**依賴**
- User Repository
- Password hashing library
- Token signing library（JWT 或等效）

**介面**
- 輸入：email、password、organization_id
- 輸出：authentication token、user_info
- 例外：InvalidCredentialsException、UserNotActiveException

**追蹤**
- SRS: FR-AUTH-001（登入），NFR-SEC-001（密碼雜湊）
- SDS: SDS-COMP-002（AuthenticationService）

#### CAS-MODULE-BE-004: Authorization Service

**責任**
- Scope-based access control（RBAC）
- 檢查 user role（admin vs member）
- 檢查 organization membership
- 檢查 product access

**依賴**
- User Repository
- Authenticated user context（middleware 提供）

**介面**
- 輸入：authenticated_user、required_role、required_scope
- 輸出：boolean（authorized / not authorized）
- 例外：UnauthorizedException

**方法**：
- `has_admin_role(user_id, organization_id)` → bool
- `has_member_role(user_id, organization_id)` → bool
- `check_organization_access(user_id, organization_id)` → bool

**追蹤**
- SRS: NFR-SEC-003（RBAC），BA-ROLE-001（Single admin）
- SDS: SDS-COMP-003（AuthorizationService）

#### CAS-MODULE-BE-005: User Management Service

**責任**
- 成員邀請
- 成員列表查詢（含 status filter）
- 成員信息編輯
- 成員停用（軟刪除）
- 成員刪除（invited 狀態）
- 成員配額檢查

**依賴**
- User Repository
- RegistrationToken Repository
- Email service（發送邀請郵件）
- Authorization Service

**介面**
- 輸入：organization_id、member_email、action（invite/edit/delete/deactivate）
- 輸出：updated member info 或 list
- 例外：QuotaExceededException、DuplicateEmailException、InvalidStateException

**配額邏輯**：
- 僅計算 status = 'active' 的 member（不包含 admin）
- 上限 3 active members

**追蹤**
- SRS: FR-USER-001 ~ FR-USER-005（成員管理），BA-QUOTA-001（配額管理）
- SDS: SDS-COMP-004（UserManagementService）

#### CAS-MODULE-BE-006: Registration Service

**責任**
- Registration token 產生
- Token 有效期管理（7 天）
- Token 驗證
- Token 失效管理（resend 時舊 token 標註失效）
- 密碼設定（透過 token 驗證）

**依賴**
- RegistrationToken Repository
- User Repository
- Password hashing service

**介面**
- 輸入：user_id、organization_id（for token 產生）；token、new_password（for password setup）
- 輸出：registration token 或 success
- 例外：TokenExpiredException、TokenAlreadyUsedException、InvalidTokenException

**追蹤**
- SRS: FR-AUTH-002（密碼設定），FR-USER-001（成員邀請）
- SDS: SDS-COMP-005（RegistrationService）

#### CAS-MODULE-BE-007: Product Service

**責任**
- 產品建立（admin only）
- 產品列表查詢（organization scoped）
- 產品信息編輯
- 產品刪除

**依賴**
- Product Repository
- Authorization Service
- Organization Repository

**介面**
- 輸入：organization_id、product_name、product_description
- 輸出：product info 或 list
- 例外：UnauthorizedException

**追蹤**
- SRS: FR-PROD-001（產品建立）
- SDS: SDS-COMP-006（ProductService）

---

### 3.3 資料訪問層模組

#### CAS-MODULE-DA-001: Organization Repository

**責任**
- Organization 記錄的 CRUD 操作
- SQL 查詢封裝

**依賴**
- SQLite ORM（SQLAlchemy 或等效）
- Database connection pool

**方法**：
- `create(organization_name, first_user_id)` → Organization
- `find_by_id(organization_id)` → Organization
- `list_by_user(user_id)` → List[Organization]

**追蹤**
- SDS: SDS-COMP-001

#### CAS-MODULE-DA-002: User Repository

**責任**
- User 記錄的 CRUD 操作
- Email 唯一性檢查（全域範圍）
- 按 organization 過濾

**依賴**
- SQLite ORM

**方法**：
- `create(organization_id, email, password_hash, role, status)` → User
- `find_by_id(user_id)` → User
- `find_by_email(email)` → User（全域）
- `find_by_organization(organization_id, status_filter)` → List[User]
- `email_exists(email)` → bool

**追蹤**
- SDS: SDS-COMP-002

#### CAS-MODULE-DA-003: Product Repository

**責任**
- Product 記錄的 CRUD 操作
- 按 organization 過濾

**依賴**
- SQLite ORM

**方法**：
- `create(organization_id, product_name, product_description)` → Product
- `find_by_id(product_id)` → Product
- `find_by_organization(organization_id)` → List[Product]

**追蹤**
- SDS: SDS-COMP-003

#### CAS-MODULE-DA-004: RegistrationToken Repository

**責任**
- RegistrationToken 記錄的 CRUD 操作
- Token 有效期檢查
- Token 失效標記

**依賴**
- SQLite ORM

**方法**：
- `create(user_id, organization_id, expiry_datetime)` → RegistrationToken
- `find_by_token(token_string)` → RegistrationToken
- `mark_invalid(token_id)` → void
- `is_expired(token)` → bool

**追蹤**
- SDS: SDS-COMP-004

---

## 4. Architectural Constraints

#### CAS-CONSTRAINT-001: Mandatory Organization Scope

**型別**
Security / Multi-tenancy

**描述**
所有 API 路由和資料訪問必須強制套用 organization scope。Scope 由 server-side 認證上下文決定，不應信任前端傳入的 organization_id。

**約束**
* Route layer 的每個 handler 必須提取 authenticated user 的 organization_id
* Database query 必須在 WHERE 子句中包含 organization_id 過濾
* 例外：某些公開路由（如 sign-up，out-of-scope）可能例外

**追蹤**
- SRS: FR-ORG-001、NFR-SEC-004（資料隔離）
- SDS: SDS-XCUT-001（資料隔離）
- CIS: Authentication middleware 實作

#### CAS-CONSTRAINT-002: Email Global Uniqueness

**型別**
Business Rule

**描述**
電子郵件地址必須在全域範圍內唯一（跨所有 organization）。此約束在 User Repository 層級強制執行。

**約束**
* User Repository 的 `create()` 方法必須先檢查 `email_exists(email)` 回傳 true 則拒絕
* 使用 database unique index（email column）作為最後防線
* 登入時透過全域電子郵件查詢確定 user 所屬 organization

**追蹤**
- SRS: BA-EMAIL-001
- SDS: SDS-XCUT-002（Email Uniqueness）
- CSS: User schema 設計

#### CAS-CONSTRAINT-003: Single Admin Enforcement

**型別**
Business Rule

**描述**
每個 organization 只能有一個 admin 帳號。此約束在 User Management Service 層級強制執行。

**約束**
* User 建立時不允許指定 role = 'admin'（除了組織申請時的首位使用者）
* 編輯使用者時不允許升級為 admin
* 組織申請流程唯一可產生 admin user 的路徑

**追蹤**
- SRS: BA-ROLE-001
- SDS: SDS-XCUT-003（Single Admin Authority）

#### CAS-CONSTRAINT-004: Member Quota (3 Active Members)

**型別**
Business Rule

**描述**
每個 organization 最多允許 3 個 active member 帳號（不包含 admin）。

**約束**
* User Management Service 的 `invite_member()` 前必須檢查 active member count
* 計算邏輯：`SELECT COUNT(*) FROM users WHERE organization_id = ? AND status = 'active' AND role = 'member'`
* 若超過上限，拋出 QuotaExceededException

**追蹤**
- SRS: BA-QUOTA-001
- SDS: SDS-XCUT-004（Quota Management）

#### CAS-CONSTRAINT-005: Registration Token 7-Day Validity

**型別**
Business Rule

**描述**
Registration token 的有效期為 7 天（從發行時刻起算）。過期 token 不可使用。

**約束**
* Registration Service 的 `validate_token()` 必須檢查當前時刻 vs token 的 expiry_datetime
* 若當前時刻 > expiry_datetime，拋出 TokenExpiredException
* Resend 邀請時，舊 token 應標記為 invalid（在資料庫記錄 is_invalid = true）

**追蹤**
- SRS: FR-USER-001
- SDS: SDS-XCUT-005（Registration URL Lifecycle）

#### CAS-CONSTRAINT-006: Soft Delete for Deactivated Users

**型別**
Data Integrity

**描述**
停用（deactivate）使用者時應進行軟刪除（標記狀態為 'deactivated'），而非硬刪除資料。此決定保留資料以供稽核和配額釋放。

**約束**
* User Repository 的 `deactivate()` 方法應更新 status = 'deactivated'，而非執行 DELETE
* 配額計算僅計算 status = 'active' 的 member，因此停用使用者會自動釋放配額位置
* 新邀請可重複使用釋放的配額位置（如有其他 email）

**追蹤**
- SRS: FR-USER-005（停用成員）
- SDS: SDS-OPS-001

#### CAS-CONSTRAINT-007: Server-Side Authentication Context

**型別**
Security

**描述**
認證上下文（authenticated user 的身分和授權信息）必須在 server-side 維護和驗證，不應依賴前端提供。

**約束**
* 每個 API request 經過 authentication middleware，驗證 token 並建立 authenticated user context
* Context 包含 user_id、organization_id、role
* 後續 handler 和 service 透過 context 決定授權決策
* Route handler 不應直接信任 path parameter 或 body 中的 organization_id 或 user_id

**追蹤**
- SRS: NFR-SEC-002（認證）
- SDS: SDS-XCUT-006

---

## 5. Interface Architecture

### 5.1 REST API Interface Contracts

#### CAS-INT-AUTH-001: Organization Application API

**型別**
REST API

**說明**
組織申請端點，用於新組織註冊和首位使用者建立。

**契約**

```
POST /auth/organizations
Content-Type: application/json

Request Body:
{
  "organization_name": "string",
  "first_user_email": "string (email format)",
  "password": "string (min 8 chars, complexity)"
}

Response: 201 Created
{
  "organization_id": "uuid",
  "organization_name": "string",
  "first_user_id": "uuid",
  "first_user_email": "string",
  "created_at": "ISO 8601 timestamp"
}

Error Responses:
- 400 Bad Request: validation failed
- 409 Conflict: email already exists
- 500 Internal Server Error: server error
```

**追蹤**
- SRS: FR-ORG-001
- SDS: SDS-INT-001

#### CAS-INT-AUTH-002: Login API

**型別**
REST API

**說明**
使用者登入端點。

**契約**

```
POST /auth/login
Content-Type: application/json

Request Body:
{
  "email": "string",
  "password": "string",
  "organization_id": "string (optional, for multi-org users)"
}

Response: 200 OK
{
  "access_token": "string (JWT or session token)",
  "user_id": "uuid",
  "email": "string",
  "organization_id": "uuid",
  "role": "admin" | "member",
  "expires_at": "ISO 8601 timestamp (for token-based)"
}

Error Responses:
- 401 Unauthorized: invalid credentials
- 400 Bad Request: validation failed
- 500 Internal Server Error
```

**追蹤**
- SRS: FR-AUTH-001
- SDS: SDS-INT-001

#### CAS-INT-AUTH-003: Password Setup API

**型別**
REST API

**說明**
使用者透過電子郵件連結設定密碼（registration token 驗證）。

**契約**

```
POST /auth/password-setup
Content-Type: application/json

Request Body:
{
  "token": "string (registration token from email link)",
  "new_password": "string (min 8 chars, complexity)"
}

Response: 200 OK
{
  "success": true,
  "user_id": "uuid",
  "message": "Password set successfully"
}

Error Responses:
- 400 Bad Request: invalid token or password
- 401 Unauthorized: token expired
- 404 Not Found: token not found
- 500 Internal Server Error
```

**追蹤**
- SRS: FR-AUTH-002
- SDS: SDS-INT-002

#### CAS-INT-USER-001: Invite Member API

**型別**
REST API

**說明**
Admin 邀請新成員加入 organization。

**契約**

```
POST /organizations/{organization_id}/users
Content-Type: application/json
Authorization: Bearer <access_token>

Request Body:
{
  "email": "string",
  "role": "member" (hardcoded for MVP)
}

Response: 201 Created
{
  "user_id": "uuid",
  "email": "string",
  "status": "invited",
  "role": "member",
  "invitation_sent_at": "ISO 8601",
  "registration_token_expires_at": "ISO 8601 (7 days from now)"
}

Error Responses:
- 400 Bad Request: validation failed
- 401 Unauthorized: not authenticated
- 403 Forbidden: not admin
- 409 Conflict: email already exists or quota exceeded
- 500 Internal Server Error
```

**追蹤**
- SRS: FR-USER-001
- SDS: SDS-INT-003

#### CAS-INT-USER-002: List Members API

**型別**
REST API

**說明**
列出 organization 的所有成員。

**契約**

```
GET /organizations/{organization_id}/users
Authorization: Bearer <access_token>

Query Parameters:
- status: "invited" | "active" | "deactivated" | all (default)
- role: "admin" | "member" | all (default)

Response: 200 OK
{
  "members": [
    {
      "user_id": "uuid",
      "email": "string",
      "status": "invited" | "active" | "deactivated",
      "role": "admin" | "member",
      "created_at": "ISO 8601",
      "last_login_at": "ISO 8601 (nullable)"
    }
  ],
  "total_count": "integer",
  "active_member_count": "integer (for quota display)"
}

Error Responses:
- 401 Unauthorized
- 403 Forbidden: not authorized to view this organization
- 500 Internal Server Error
```

**追蹤**
- SRS: FR-USER-002
- SDS: SDS-INT-003

#### CAS-INT-USER-003: Deactivate Member API

**型別**
REST API

**說明**
Admin 停用成員（軟刪除）。

**契約**

```
PATCH /organizations/{organization_id}/users/{user_id}/deactivate
Authorization: Bearer <access_token>

Response: 200 OK
{
  "user_id": "uuid",
  "status": "deactivated",
  "deactivated_at": "ISO 8601"
}

Error Responses:
- 400 Bad Request: cannot deactivate self or admin
- 401 Unauthorized
- 403 Forbidden
- 404 Not Found: user not found
- 500 Internal Server Error
```

**追蹤**
- SRS: FR-USER-005
- SDS: SDS-INT-004

#### CAS-INT-PRODUCT-001: Create Product API

**型別**
REST API

**說明**
Admin 建立新產品（organization scoped）。

**契約**

```
POST /organizations/{organization_id}/products
Content-Type: application/json
Authorization: Bearer <access_token>

Request Body:
{
  "name": "string",
  "description": "string (optional)"
}

Response: 201 Created
{
  "product_id": "uuid",
  "organization_id": "uuid",
  "name": "string",
  "description": "string",
  "created_at": "ISO 8601",
  "created_by": "uuid (user_id)"
}

Error Responses:
- 400 Bad Request: validation failed
- 401 Unauthorized
- 403 Forbidden: not admin
- 500 Internal Server Error
```

**追蹤**
- SRS: FR-PROD-001
- SDS: SDS-INT-005

---

### 5.2 Data Structure Interfaces

#### CAS-INT-DATA-001: User Data Model

**說明**
User 資料結構在後端和資料庫中的表示。

**結構**

```python
class User:
  user_id: UUID
  organization_id: UUID
  email: str  # Globally unique
  password_hash: str  # Never expose
  role: Enum["admin", "member"]
  status: Enum["invited", "active", "deactivated"]
  created_at: datetime
  updated_at: datetime
  last_login_at: Optional[datetime]
```

**約束**
- `email` 必須全域唯一
- `password_hash` 必須使用 bcrypt 或等效雜湊演算法
- `status` 流轉：invited → active（密碼設定後）、active → deactivated（停用）
- `role` 不可變更（除組織建立時指定）

**追蹤**
- SRS: FR-USER-*、FR-AUTH-*
- SDS: SDS-COMP-002

#### CAS-INT-DATA-002: Organization Data Model

**說明**
Organization 資料結構。

**結構**

```python
class Organization:
  organization_id: UUID
  name: str
  created_at: datetime
  updated_at: datetime
  owner_user_id: UUID  # First admin
```

**追蹤**
- SRS: FR-ORG-001
- SDS: SDS-COMP-001

#### CAS-INT-DATA-003: Product Data Model

**說明**
Product 資料結構。

**結構**

```python
class Product:
  product_id: UUID
  organization_id: UUID
  name: str
  description: Optional[str]
  created_at: datetime
  updated_at: datetime
  created_by: UUID  # user_id
```

**追蹤**
- SRS: FR-PROD-001
- SDS: SDS-COMP-003

#### CAS-INT-DATA-004: RegistrationToken Data Model

**說明**
RegistrationToken 資料結構。

**結構**

```python
class RegistrationToken:
  token_id: UUID
  token_string: str  # Random, cryptographically secure
  user_id: UUID
  organization_id: UUID
  issued_at: datetime
  expiry_at: datetime  # issued_at + 7 days
  is_invalid: bool  # Marked invalid on resend
  used_at: Optional[datetime]
  created_at: datetime
```

**約束**
- `token_string` 長度至少 32 字元，使用安全隨機生成
- `expiry_at` = `issued_at` + 7 days
- Token 使用後標記 `used_at`；resend 時舊 token 標記 `is_invalid = true`

**追蹤**
- SRS: FR-USER-001
- SDS: SDS-COMP-004

---

## 6. Technical Decisions and Alternatives

### 6.1 Authentication Method

**決定**：Token-based authentication（JWT 或 opaque token）

**理由**
- 支援 REST API 的無狀態認證
- 易於前後端分離部署
- 支援跨域請求（CORS）

**替代方案考慮**
- Session-based authentication（可行，但需 server-side session storage）
- 決定後續 CIS 階段詳細定義（JWT vs opaque token）

**追蹤**
- SRS: FR-AUTH-001
- CIS: Authentication implementation strategy

### 6.2 Password Hashing

**決定**：bcrypt 或等效（如 argon2）

**理由**
- 業界標準密碼雜湊演算法
- 抗暴力破解
- 自動 salt generation

**追蹤**
- SRS: NFR-SEC-001
- CSS: Password service implementation

### 6.3 Email Service

**決定**：外部 email service（如 SendGrid、AWS SES）或內建 SMTP

**理由**
- 邀請郵件傳遞可靠性
- Registration token 連結的安全傳遞

**實作細節**：延後到 CIS 階段

**追蹤**
- SRS: FR-USER-001
- CIS: Email service integration strategy

### 6.4 Token Expiry and Refresh

**決定**：短壽命 access token（1 小時）+ optional refresh token

**理由**
- 提高安全性（token 洩露風險限制）
- 支援 token 撤銷

**實作細節**：延後到 CIS 階段

**追蹤**
- SRS: NFR-SEC-002
- CIS: Token lifecycle strategy

### 6.5 Database Transactions

**決定**：組織申請、成員邀請等操作應使用 database transaction 確保一致性

**理由**
- 防止部分操作失敗導致不一致狀態
- 例如：組織建立和第一位 admin user 建立應原子操作

**追蹤**
- SRS: NFR-REL-001
- CIS: Transaction management strategy

---

## 7. Traceability Summary

### 與 SRS 的對應

| SRS Requirement | CAS Component                             | 實現機制                                  |
| --------------- | ----------------------------------------- | ----------------------------------------- |
| FR-ORG-001      | CAS-MODULE-BE-002、CAS-INT-AUTH-001       | OrganizationService.create_organization() |
| FR-AUTH-001     | CAS-MODULE-BE-003、CAS-INT-AUTH-002       | AuthenticationService.login()             |
| FR-AUTH-002     | CAS-MODULE-BE-006、CAS-INT-AUTH-003       | RegistrationService.setup_password()      |
| FR-USER-001     | CAS-MODULE-BE-005、CAS-INT-USER-001       | UserManagementService.invite_member()     |
| FR-USER-002     | CAS-MODULE-BE-005、CAS-INT-USER-002       | UserManagementService.list_members()      |
| FR-USER-005     | CAS-MODULE-BE-005、CAS-INT-USER-003       | UserManagementService.deactivate_member() |
| FR-PROD-001     | CAS-MODULE-BE-007、CAS-INT-PRODUCT-001    | ProductService.create_product()           |
| NFR-SEC-001     | CAS-CONSTRAINT-002、CSS                   | Password hashing implementation           |
| NFR-SEC-003     | CAS-MODULE-BE-004、CAS-CONSTRAINT-003/004 | AuthorizationService（RBAC）              |
| NFR-SEC-004     | CAS-CONSTRAINT-001                        | Organization scope enforcement            |
| BA-QUOTA-001    | CAS-CONSTRAINT-004                        | Member quota validation                   |
| BA-EMAIL-001    | CAS-CONSTRAINT-002                        | Global email uniqueness                   |

---

## 8. Implementation Risks and Mitigations

### 風險 1：Scope 漏套

**風險**：某個 API 路由未正確套用 organization scope，導致跨租戶資料洩漏。

**緩解方案**
- 在 Route Layer 中實現統一的 organization scope middleware
- 代碼審查時明確檢查每個 handler 的 scope 檢查
- 測試覆蓋跨租戶資料隔離（STS-TC-E2E-005）

### 風險 2：密碼安全

**風險**：弱密碼被猜測；password_hash 暴露。

**緩解方案**
- 前後端密碼強度驗證
- 密碼雜湊使用 bcrypt（自動 salt）
- HTTPS only 傳輸
- Password_hash 絕不回傳給客戶端

### 風險 3：Token 簽名驗證失敗

**風險**：偽造的 token 被接受，導致認證繞過。

**緩解方案**
- 使用加密簽名（JWT 的 HS256 或 RS256）
- Token 驗證失敗時即時回應 401
- Token 簽章密鑰安全儲存（環境變數）

### 風險 4：Registration Token 重用

**風險**：過期或已使用的 token 被重新提交。

**緩解方案**
- RegistrationService 驗證 token 的 expiry_at、is_invalid、used_at
- 一次性使用後標記 used_at
- Resend 時明確標記舊 token 為 invalid

---

## 9. Future Considerations

* **CIS（Implementation Strategy）**：詳細定義 authentication token 格式、refresh token 流程、error handling 細節
* **CSS（Code Structure）**：檔案組織、module 命名慣例、dependency injection 設定
* **Email Service**：選擇 SendGrid、AWS SES 或內建 SMTP；設定重試策略
* **Monitoring and Logging**：應用層日誌、error tracking（Sentry 等）、性能監控

---

## 10. Approval and Sign-Off

**文件擁有人**：Coding Architect

**狀態**：Draft（待審核）

**相關邊界**：`docs/workflow/boundaries/cas-b02-saas-organization-onboarding.md`

**相關目標**：`docs/formulation/objectives/o02-saas-organization-onboarding.md`

---

**文件生成日期**：2026-08-13  
**版本**：1.0（初稿）  
**下一階段**：CIS（Implementation Strategy）產生
