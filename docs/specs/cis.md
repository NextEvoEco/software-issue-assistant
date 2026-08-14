---
meta:
  id: "cis-o02-saas-organization-onboarding"
  type: "specification"
  title: "SaaS Organization Onboarding - Conceptual Implementation Specification"
  status: "draft"
  phase: "specification"
  owner_role: "implementation-analyst"
  created: "2026-08-13"
  updated: "2026-08-13"
version:
  version: "1.0"
  status: "draft"
  date: "2026-08-13"
  author: "AI Model"
refs:
  objective: "docs/formulation/objectives/o02-saas-organization-onboarding.md"
  boundary: "docs/workflow/boundaries/cis-b02-saas-organization-onboarding.md"
  interview: ""
  impact_report: ""
  upstream:
    - "docs/specs/sds.md"
    - "docs/specs/cas.md"
  primary: "docs/specs/sds.md"
  related:
    - "docs/specs/srs.md"
    - "docs/engineering/stack.md"
---

# Conceptual Implementation Specification (CIS)

> Generation Boundary: `docs/workflow/boundaries/cis-b02-saas-organization-onboarding.md`
> Objective: `docs/formulation/objectives/o02-saas-organization-onboarding.md`

---

## Change History

| Version | Date       | Author   | Description      |
| ------- | ---------- | -------- | ---------------- |
| 1.0     | 2026-08-13 | AI Model | Initial creation |

---

## 1. Introduction

### 1.1 Purpose

本文定義 SaaS Organization Onboarding 功能的概念性實作規格（CIS）。CIS 說明如何將 SDS 的抽象設計決定應用於 CAS 定義的編程架構中，提供概念層級的實作指導、決定映射、流程序列化和技術考慮。

CIS 為後續的程式碼結構規格（CSS）提供方向，但不進入詳細演算法或具體代碼實作。

### 1.2 Scope

* SDS 設計決定在 CAS 架構中的應用方式
* 認證、授權、多租戶隔離的實作指導
* 流程序列化（組織申請、成員邀請、密碼設定、停用）
* 技術模式和整合考慮
* 未決項目的明確記錄

### 1.3 Definitions, Acronyms, Abbreviations

| Term | Description |
| ---- | ----------- |
| SDS | System Design Specification（抽象設計） |
| CAS | Coding Architecture Specification（編程架構） |
| CSS | Code Structure and Conventions（程式碼結構） |
| Scope | 租戶隔離邊界（organization/product/user） |
| Token | 認證令牌（JWT 或 opaque） |
| Middleware | FastAPI 請求中間件 |
| Service | 業務邏輯層（不是 Web 服務） |
| Repository | 資料訪問層 |

### 1.4 References

* `docs/specs/sds.md` — 抽象設計（10 元件、4 流程）
* `docs/specs/cas.md` — 編程架構（15 模組、7 約束、10 介面）
* `docs/specs/srs.md` — 功能需求
* `docs/engineering/stack.md` — 技術棧

### 1.5 Document Overview

本文由以下章節組成：
- **第 2 章**：概念模型概覽
- **第 3 章**：認證和授權實作
- **第 4 章**：多租戶隔離實作
- **第 5 章**：流程實作（四個核心流程）
- **第 6 章**：資料模型和 Repository 實作
- **第 7 章**：錯誤處理和邊界情況
- **第 8 章**：未決項目和風險

---

## 2. Conceptual Model Overview

### 2.1 Conceptual Context

實作 SaaS Organization Onboarding 的核心概念模型涉及三個層級的隔離：

1. **Organization Boundary**：每個組織的資料完全隔離
2. **User Authorization**：基於 role（admin vs member）和 organization membership
3. **Request Context**：每個 HTTP 請求帶有經認證的 user context（user_id、organization_id、role）

實作應遵循層級化責任分工（Route → Service → Repository），每層確保 scope 和授權檢查。

### 2.2 Conceptual Approach

**Authentication-First Design**
- 在 Route Layer 使用 Middleware 提取和驗證 token
- 將 authenticated user context 傳入 handler
- 每個 handler 透過 context 確定 organization scope

**Authorization-Everywhere**
- Route Layer：檢查基本認證狀態（已登入）
- Service Layer：檢查業務規則（role、organization membership、配額）
- Repository Layer：檢查資料訪問（僅查詢 owned organization 的資料）

**Scope-by-Context-Not-Request**
- Organization scope 由 authenticated user context 決定，不信任前端傳入的 organization_id
- 前端可傳送 organization_id，但 server 驗證 user 是否屬於該 organization

### 2.3 Conceptual Patterns

**Multi-Tenant Query Pattern**：所有 Repository 查詢必須以 organization_id 篩選
```
SELECT * FROM users WHERE organization_id = ? AND [other conditions]
```

**Authorization Check Pattern**：Service Layer 在操作前檢查權限
```
if not authorized(user, action, resource):
    raise UnauthorizedException
do_action(resource)
```

**Transaction Boundary Pattern**：原子操作需要 database transaction（如組織建立 + admin user 建立）

---

## 3. Authentication and Authorization Implementation

### CIS-DECISION-AUTH-001: Token Format and Lifecycle

**標題**：Token 格式和生命週期

**描述**
選擇 token 格式（JWT vs opaque token）並定義其生命週期。

**實作方式**
根據特定實作選擇：
1. **JWT Option（無狀態）**：
   - Token 內容：user_id、organization_id、role、exp（過期時間）
   - 簽章：HS256 或 RS256（使用密鑰簽章）
   - 驗證：Server 收到 token，驗證簽章和過期時間
   - 優點：無需 server-side session storage，可水平擴展
   - 缺點：Token 簽發後無法立即撤銷（需另行實現黑名單）

2. **Opaque Token Option（有狀態）**：
   - Token：隨機字串，server 透過 Redis 或 database 儲存 session
   - 驗證：查詢 session store，檢查是否有效
   - 優點：易於撤銷和控制
   - 缺點：需要 server-side session storage，單機部署時足夠

**選擇建議**（待 CIS 確認）
MVP 階段可使用 opaque token + database session storage，便於測試和調試。正式部署時可升級至 JWT。

**設計到架構的映射**
- SDS: SDS-COMP-002（AuthenticationService）
- CAS: CAS-CONSTRAINT-007（Server-side authenticated context）、CAS-MODULE-BE-003（Authentication Service）

**技術考慮**
- Token 簽名密鑰安全儲存（環境變數，不入版本控制）
- Token 過期時間設定（建議 1 小時 access token，可選 refresh token）
- HTTPS only 傳輸（防止 token 在網路上暴露）

**追蹤**
- SRS: FR-AUTH-001（登入）、NFR-SEC-002（認證）
- CAS: CAS-CONSTRAINT-007

---

### CIS-DECISION-AUTH-002: Authentication Middleware

**標題**：認證 Middleware 設計

**描述**
在 FastAPI Route Layer 前置 Middleware，在每個請求上建立 authenticated user context。

**實作方式**
```
FastAPI Application
  ↓
Authentication Middleware
  ├─ Extract token from header (Authorization: Bearer <token>)
  ├─ Validate token (signature, expiry, format)
  ├─ Decode token → user_id, organization_id, role
  ├─ Build AuthenticatedUserContext
  └─ Attach context to request
  ↓
Route Handler
  ├─ Receive authenticated context
  ├─ Call Service Layer with context
  └─ Return response
```

**技術考慮**
- 某些公開路由（如組織申請 POST /auth/organizations）不需認證，middleware 應允許跳過
- 缺少 token 時的處理（回應 401 Unauthorized）
- Token 無效或過期時的處理（回應 401）
- Middleware 應設置在所有路由前執行

**追蹤**
- SRS: FR-AUTH-001
- CAS: CAS-MODULE-BE-001（FastAPI Route Layer）

---

### CIS-DECISION-AUTH-003: Authorization Decorator Pattern

**標題**：授權裝飾器模式

**描述**
使用 FastAPI 依賴注入或裝飾器檢查特定路由的授權要求。

**實作方式**
```python
# 檢查用戶已認證且是 admin
@app.post("/organizations/{org_id}/users")
async def invite_member(
    org_id: str,
    authenticated_user: AuthenticatedUserContext = Depends(require_auth),
):
    # authenticated_user 已由 middleware 驗證
    # Route handler 檢查額外的業務規則授權
    if authenticated_user.organization_id != org_id:
        raise ForbiddenException("Not authorized for this organization")
    if authenticated_user.role != "admin":
        raise ForbiddenException("Only admin can invite members")
    # 呼叫 service
    return user_service.invite_member(org_id, ...)
```

**技術考慮**
- 不同 route 可能有不同授權要求（admin only vs member accessible）
- Route handler 應驗證 path parameter 中的 organization_id 與 authenticated user 所屬 organization 相符
- 錯誤回應應一致（403 Forbidden for authorization failure）

**追蹤**
- SRS: NFR-SEC-003（RBAC）
- CAS: CAS-MODULE-BE-004（AuthorizationService）

---

## 4. Multi-Tenant Isolation Implementation

### CIS-PATTERN-ISOLATION-001: Query-Level Scope Filter

**標題**：查詢級別的 Scope 過濾

**描述**
所有 Repository 層的資料查詢必須包含 organization_id 過濾，確保租戶隔離。

**實作方式**
```python
# 成員列表查詢（Repository 層）
class UserRepository:
    def find_by_organization(self, organization_id: str, status_filter: str = None):
        query = self.db.query(User).filter(User.organization_id == organization_id)
        if status_filter:
            query = query.filter(User.status == status_filter)
        return query.all()
    
    # 反面示例（錯誤）：
    # def find_all_by_status(self, status):
    #     return self.db.query(User).filter(User.status == status).all()  # 跨租戶洩漏！
```

**技術考慮**
- 每個 Repository 方法簽名應包括 organization_id 參數
- Repository 層不應有 "全域查詢" 方法（除非明確標記為內部用途）
- 遺漏 organization_id 過濾是嚴重的安全漏洞，應在代碼審查時檢查

**測試覆蓋**
- STS-TC-E2E-005：多租戶隔離驗證（查詢 org A 的資料時確保看不到 org B 的資料）

**追蹤**
- SRS: NFR-SEC-004（資料隔離）
- CAS: CAS-CONSTRAINT-001（強制 Organization Scope）

---

### CIS-PATTERN-ISOLATION-002: Service Layer Authorization Gate

**標題**：Service Layer 授權閘

**描述**
Service Layer 在執行業務操作前檢查 user 是否有權限在該 organization 上進行操作。

**實作方式**
```python
class UserManagementService:
    def invite_member(self, organization_id: str, authenticated_user: AuthContext, email: str):
        # 閘 1：確認 user 屬於該 organization
        if authenticated_user.organization_id != organization_id:
            raise UnauthorizedException("User not in this organization")
        
        # 閘 2：確認 user 是 admin
        if authenticated_user.role != "admin":
            raise ForbiddenException("Only admin can invite members")
        
        # 閘 3：檢查配額
        active_count = self.user_repo.count_active_members(organization_id)
        if active_count >= 3:
            raise QuotaExceededException("Organization has reached member limit")
        
        # 閘 4：檢查 email 全域唯一性
        if self.user_repo.email_exists(email):
            raise DuplicateEmailException("Email already in use")
        
        # 操作
        new_user = self.user_repo.create(organization_id, email, "member", "invited")
        token = self.registration_service.generate_token(new_user.id)
        self.email_service.send_invitation(email, token)
        return new_user
```

**技術考慮**
- 每個 Service 方法的第一步應是檢查 scope 和授權
- 防禦式編程：多層檢查（不依賴單一點的檢查）
- Service 層拋出的例外應明確（UnauthorizedException vs ForbiddenException）

**追蹤**
- SRS: NFR-SEC-003（RBAC）
- CAS: CAS-MODULE-BE-004（AuthorizationService）

---

## 5. Core Flow Implementation

### CIS-FLOW-001: Organization Application Flow

**標題**：組織申請流程

**描述**
新組織建立流程，同時建立第一位 admin user。

**序列**
```
1. 前端 → POST /auth/organizations
   - 請求體：organization_name, first_user_email, password
   
2. Route Handler
   - 驗證請求（Pydantic）
   - 無需認證（公開路由）
   
3. OrganizationService.create_organization()
   - 檢查 email 全域唯一性（Repository.email_exists()）
   - 雜湊密碼（Password Service）
   - **Transaction Start**
     ├─ 建立 Organization 記錄
     ├─ 建立 User 記錄（role=admin, status=active）
     └─ **Transaction Commit**
   - 回傳組織信息
   
4. Route Handler → 回應 201 Created
```

**技術考慮**
- **Transaction 必要性**：組織建立和 admin user 建立必須原子操作（同時成功或同時失敗）
- **密碼雜湊**：使用 bcrypt（自動 salt，內建安全檢查）
- **Email 唯一性檢查點**：Repository 層 + Database unique index（雙重檢查）

**錯誤情況**
- Email 已存在 → 409 Conflict
- 驗證失敗（密碼弱、email 格式錯） → 400 Bad Request
- Database error → 500 Internal Server Error

**追蹤**
- SRS: FR-ORG-001、FR-AUTH-001
- SDS: SDS-FLOW-001（Organization Application Flow）
- CAS: CAS-CONSTRAINT-002（Email uniqueness）、CAS-CONSTRAINT-003（Single admin）

---

### CIS-FLOW-002: Member Invitation Flow

**標題**：成員邀請流程

**描述**
Admin 邀請新成員加入 organization。

**序列**
```
1. 前端（已認證） → POST /organizations/{org_id}/users
   - 請求體：email, role (hardcoded to 'member')
   - Header：Authorization: Bearer <token>
   
2. Route Handler
   - 驗證認證（Middleware 完成）
   - 驗證 org_id 與 authenticated_user.organization_id 相符
   
3. UserManagementService.invite_member(org_id, authenticated_user, email)
   - 檢查 user 是 admin（AuthorizationService）
   - 檢查配額（計算 active members，上限 3）
   - 檢查 email 全域唯一性
   - **Transaction Start**
     ├─ 建立 User 記錄（status=invited）
     ├─ 生成 Registration Token（7 天有效）
     └─ **Transaction Commit**
   - 呼叫 Email Service 發送邀請郵件
   
4. Route Handler → 回應 201 Created
```

**技術考慮**
- **配額檢查**：務必在 transaction 內檢查（防止 race condition）
- **Registration Token 生成**：
  - 使用加密安全隨機數（secrets.token_urlsafe()）
  - 長度至少 32 字元
  - 儲存在 RegistrationToken 表中，包含 expiry_at = now + 7 days
- **Email 發送**：異步發送或同步但帶重試（考慮在 STS 中測試）

**錯誤情況**
- 不是 admin → 403 Forbidden
- 配額已滿 → 409 Conflict（QuotaExceededException）
- Email 已存在 → 409 Conflict（DuplicateEmailException）

**追蹤**
- SRS: FR-USER-001、FR-USER-002
- SDS: SDS-FLOW-002（Member Invitation Flow）
- CAS: CAS-CONSTRAINT-004（Quota）、CAS-CONSTRAINT-002（Email uniqueness）

---

### CIS-FLOW-003: Password Setup Flow

**標題**：密碼設定流程

**描述**
成員透過電子郵件連結設定密碼，完成註冊。

**序列**
```
1. 使用者收到邀請郵件，點擊連結
   - URL: https://app.example.com/password-setup?token=<registration_token>
   - 前端提取 token 從 query parameter
   
2. 前端 → POST /auth/password-setup
   - 請求體：token, new_password
   - 無需認證（使用 token 作為認證）
   
3. RegistrationService.setup_password(token, new_password)
   - 查詢 RegistrationToken 表（Repository）
   - 驗證：
     ├─ Token 存在
     ├─ Token 未過期（current_time < expiry_at）
     ├─ Token 未已使用（used_at 為 null）
     └─ Token 未標記失效（is_invalid = false）
   - 雜湊新密碼
   - **Transaction Start**
     ├─ 更新 User 記錄：password_hash, status=active
     ├─ 標記 Token：used_at = now
     └─ **Transaction Commit**
   
4. Route Handler → 回應 200 OK
```

**技術考慮**
- **Token 驗證**：多重檢查（存在、有效期、已使用、是否失效）
- **密碼強度驗證**：前後端都驗證（min 8 chars, 大小寫、數字、特殊字元）
- **時間戳**：used_at 記錄使用時間（便於稽核）

**錯誤情況**
- Token 不存在 → 404 Not Found（TokenNotFoundException）
- Token 過期 → 401 Unauthorized（TokenExpiredException）
- Token 已使用 → 401 Unauthorized（TokenAlreadyUsedException）
- 密碼驗證失敗 → 400 Bad Request

**追蹤**
- SRS: FR-AUTH-002
- SDS: SDS-FLOW-003（Password Setup Flow）
- CAS: CAS-CONSTRAINT-005（7-day validity）

---

### CIS-FLOW-004: Member Deactivation Flow

**標題**：成員停用流程

**描述**
Admin 停用成員（軟刪除），釋放配額位置，以便邀請新成員。

**序列**
```
1. 前端（已認證 admin） → PATCH /organizations/{org_id}/users/{user_id}/deactivate
   
2. Route Handler
   - 驗證認證和 org_id
   
3. UserManagementService.deactivate_member(org_id, authenticated_user, user_id)
   - 檢查 user 是 admin
   - 檢查目標 user 屬於該 organization
   - 檢查目標 user 不是 admin（admin 無法停用自己或其他 admin）
   - 檢查目標 user 的 status 是 active（不能重複停用）
   - **Transaction Start**
     ├─ 更新 User 記錄：status=deactivated, deactivated_at=now
     └─ **Transaction Commit**
   
4. Route Handler → 回應 200 OK
```

**技術考慮**
- **軟刪除**：標記狀態而非實際刪除，保留資料供稽核
- **配額釋放**：自動，因為配額計算僅計算 status=active 的 member
- **新邀請**：Admin 停用成員後，可立即邀請新成員（同一 email 或不同 email）

**錯誤情況**
- 目標是 admin → 400 Bad Request
- 目標 user 不屬於該 org → 403 Forbidden
- 目標已停用 → 400 Bad Request

**追蹤**
- SRS: FR-USER-005
- SDS: SDS-FLOW-004
- CAS: CAS-CONSTRAINT-006（Soft delete）

---

## 6. Data Model and Repository Implementation

### CIS-PATTERN-DATA-001: User Status State Machine

**標題**：User 狀態流轉機制

**描述**
User 的 status 欄位在不同流程中的轉移規則。

**狀態流轉圖**
```
[invited] ──(password-setup)──> [active] ──(deactivate)──> [deactivated]
   ↑                                                              │
   └─────────(resend invitation)──────────────────────────────────┘
   (重新邀請同一 user，更新 token 但保持 invited 狀態)
```

**實作規則**
- **invited**: User 已建立，收到邀請，未設定密碼
- **active**: User 已設定密碼，可登入
- **deactivated**: User 已停用，無法登入，資料保留

**Service Layer 責任**
- 組織申請時：User → active（首位 admin）
- 邀請成員時：User → invited
- 密碼設定時：invited → active
- 停用成員時：active → deactivated

**Repository 層責任**
- 查詢時支援 status 篩選
- 禁止直接設定無效狀態（只允許預定的轉移）

**追蹤**
- SRS: FR-USER-*
- CAS: CAS-CONSTRAINT-005

---

### CIS-PATTERN-DATA-002: Email Uniqueness Strategy

**標題**：Email 全域唯一性保證

**描述**
確保 email 在全域範圍內唯一的實作策略（跨所有 organization）。

**多重防線**
```
1. 應用層檢查（Service）：
   Repository.email_exists(email) → 拒絕重複
   
2. 資料庫層檢查（SQL）：
   CREATE UNIQUE INDEX ON users(email)
   
3. 登入流程利用：
   User 登入時透過全域查詢 find_by_email(email) 決定 organization
```

**實作細節**
- Repository 應提供 `email_exists(email)` 方法
- Database schema 應在 email 列上加 UNIQUE constraint
- 應用層和資料庫層都應檢查（縱深防禦）

**邊界情況**
- User 刪除後能否重複使用 email？（目前規格中 deactivated 是軟刪除，仍佔用 email）
- Email 變更？（MVP 中不支援，待後續功能）

**追蹤**
- SRS: BA-EMAIL-001
- CAS: CAS-CONSTRAINT-002

---

## 7. Error Handling and Boundary Cases

### CIS-EXCEPTION-001: Exception Hierarchy and HTTP Mapping

**標題**：例外階層和 HTTP 狀態碼映射

**描述**
定義應用層例外類型和對應的 HTTP 回應。

**例外對應表**

| 例外類型 | HTTP Status | 說明 |
| -------- | ----------- | ---- |
| `ValidationException` | 400 Bad Request | 輸入驗證失敗 |
| `DuplicateEmailException` | 409 Conflict | Email 已存在 |
| `QuotaExceededException` | 409 Conflict | 配額已滿 |
| `UnauthorizedException` | 401 Unauthorized | 認證失敗或缺失 token |
| `ForbiddenException` | 403 Forbidden | 授權失敗（無權限） |
| `TokenExpiredException` | 401 Unauthorized | Registration token 過期 |
| `TokenAlreadyUsedException` | 401 Unauthorized | Registration token 已使用 |
| `InvalidTokenException` | 404 Not Found | Token 不存在 |
| `UserNotActiveException` | 401 Unauthorized | 使用者狀態非 active |
| `InvalidStateException` | 400 Bad Request | 操作與當前狀態衝突 |
| `DatabaseException` | 500 Internal Server Error | 資料庫錯誤 |
| `EmailServiceException` | 500 Internal Server Error | Email 服務失敗 |

**實作方式**
Route Layer 應捕捉 Service Layer 的例外，將其轉換為 HTTP 回應。

```python
@app.post("/organizations/{org_id}/users")
async def invite_member(...):
    try:
        result = user_service.invite_member(...)
        return result
    except UnauthorizedException:
        raise HTTPException(status_code=401, detail="Not authorized")
    except ForbiddenException:
        raise HTTPException(status_code=403, detail="Insufficient permission")
    except QuotaExceededException:
        raise HTTPException(status_code=409, detail="Member quota exceeded")
    except DuplicateEmailException:
        raise HTTPException(status_code=409, detail="Email already in use")
```

**追蹤**
- SRS: NFR-USA-001（清楚的錯誤訊息）

---

### CIS-BOUNDARY-001: Concurrent Operations and Race Conditions

**標題**：並發操作和競速條件

**描述**
在並發環境中可能發生的競速條件及緩解方式。

**潛在風險**
1. **配額檢查-邀請 Race**：
   - 檢查時有 2 個 active members，檢查通過
   - 另一個請求同時建立第 3 個 member
   - 現在有 4 個 active members（超過上限）
   
   **緩解**：使用 database transaction 和行級鎖
   ```python
   with db.transaction():
       active_count = db.query(User).filter(
           User.organization_id == org_id,
           User.status == 'active'
       ).count()  # SELECT ... FOR UPDATE
       if active_count >= 3:
           raise QuotaExceededException()
       db.create(User, ...)
   ```

2. **Email 唯一性 Race**：
   - 兩個請求同時建立相同 email 的 user
   - 應用層檢查都通過（都未發現重複）
   - Database unique constraint 攔截其中一個
   
   **緩解**：Database unique constraint 是最後防線

3. **Token 使用 Race**：
   - 兩個請求同時使用同一個 registration token
   - 應用層檢查都通過
   - Database 應記錄 used_at，後來的請求應失敗
   
   **緩解**：使用 transaction 確保 token 狀態更新的原子性

**追蹤**
- SRS: NFR-REL-001（資料一致性）

---

## 8. Unresolved Decisions and Risks

### CIS-UNRESOLVED-001: Email Service Selection

**狀態**：未決

**問題**
應使用何種 email 服務發送邀請郵件？

**選項**
1. **SendGrid / AWS SES**：託管服務，專業可靠
2. **內建 SMTP**：簡單，但部署環境需設定
3. **Mock Email Service（開發）**：為測試提供虛擬郵件

**建議**
- MVP 階段使用 mock 或內建 SMTP
- 正式部署時升級至 SendGrid 或 AWS SES

**影響**
- STS 中的 email 驗證方式
- 部署配置（環境變數）

---

### CIS-UNRESOLVED-002: Session Storage（Token Option）

**狀態**：未決

**問題**
若選擇 opaque token，應使用何種儲存？

**選項**
1. **Database（SQLite）**：簡單，MVP 足夠
2. **Redis**：高效，適合高並發
3. **In-Memory**：單機部署時簡單，但無法水平擴展

**建議**
- MVP 使用 database session 表
- 後續考慮 Redis

**影響**
- Database schema 設計
- Session 過期清理策略

---

### CIS-UNRESOLVED-003: Password Reset Flow

**狀態**：未決

**問題**
current spec 未覆蓋「忘記密碼」流程。後續需補充嗎？

**選項**
1. **支援**：新增 password reset 流程
2. **不支援**：初版不支援，使用者需聯繫 admin

**建議**
- MVP 不支援，避免增加複雜性
- 後續功能中補充

**影響**
- 使用者體驗
- 額外的 API 端點和 registration token 複用

---

### CIS-UNRESOLVED-004: Audit Logging

**狀態**：未決

**問題**
是否需要記錄所有 admin 操作（邀請、停用、編輯）供稽核？

**選項**
1. **詳細日誌**：所有操作記錄，包含時間戳、操作者、操作對象
2. **簡單日誌**：僅記錄關鍵事件
3. **不記錄**：MVP 不記錄，後續補充

**建議**
- MVP 中簡單記錄（可選）
- 後續功能補充完整稽核日誌

---

## 9. Implementation Sequencing

**優先順序順序**（建議分階段實作）

1. **第 1 階段：認證基礎**
   - Middleware 實現
   - Token 生成和驗證
   - Organization Application 流程

2. **第 2 階段：成員管理**
   - Registration Service（token 和密碼設定）
   - User Management Service（邀請、列表、停用）
   - Email Service 集成

3. **第 3 階段：授權和隔離**
   - Authorization Service（RBAC）
   - Repository 層 scope 過濾
   - 配額管理

4. **第 4 階段：測試和完善**
   - 單元測試
   - 集成測試
   - 端到端測試
   - 錯誤邊界情況

---

## 10. Traceability Summary

### 與 SDS 的對應

| SDS 決定 | CIS 實作指導 | 實現機制 |
| -------- | ---------- | ------ |
| SDS-COMP-001（Organization） | CIS-FLOW-001 | Organization Application 流程 |
| SDS-COMP-002（AuthenticationService） | CIS-DECISION-AUTH-001/002 | Token + Middleware |
| SDS-COMP-003（AuthorizationService） | CIS-DECISION-AUTH-003 | Decorator + scope check |
| SDS-XCUT-001（Data Isolation） | CIS-PATTERN-ISOLATION-001/002 | Query filter + service gate |
| SDS-XCUT-002（Email Uniqueness） | CIS-PATTERN-DATA-002 | Database unique constraint + app check |
| SDS-FLOW-001（Org Application） | CIS-FLOW-001 | Transaction + first admin |
| SDS-FLOW-002（Member Invitation） | CIS-FLOW-002 | Token generation + email |
| SDS-FLOW-003（Password Setup） | CIS-FLOW-003 | Token validation + status update |
| SDS-FLOW-004（Deactivation） | CIS-FLOW-004 | Soft delete + quota release |

### 與 CAS 的對應

| CAS 約束 | CIS 實作方式 |
| -------- | ---------- |
| CAS-CONSTRAINT-001 | CIS-PATTERN-ISOLATION-001（Query filter） |
| CAS-CONSTRAINT-002 | CIS-PATTERN-DATA-002（Email uniqueness） |
| CAS-CONSTRAINT-003 | CIS-FLOW-001（Single admin at org creation） |
| CAS-CONSTRAINT-004 | CIS-FLOW-002（Quota check before invite） |
| CAS-CONSTRAINT-005 | CIS-FLOW-003（Token validity check） |
| CAS-CONSTRAINT-006 | CIS-FLOW-004（Status = deactivated）  |
| CAS-CONSTRAINT-007 | CIS-DECISION-AUTH-002（Middleware context） |

---

## 11. Approval and Sign-Off

**文件擁有人**：Implementation Analyst

**狀態**：Draft（待審核）

**相關邊界**：`docs/workflow/boundaries/cis-b02-saas-organization-onboarding.md`

**相關目標**：`docs/formulation/objectives/o02-saas-organization-onboarding.md`

---

**文件生成日期**：2026-08-13  
**版本**：1.0（初稿）  
**下一階段**：CSS（Code Structure and Conventions）產生或開發任務分割
