---
meta:
  id: "css-o02-saas-organization-onboarding"
  type: "specification"
  title: "SaaS Organization Onboarding - Coding Structure Specification"
  status: "draft"
  phase: "specification"
  owner_role: "structure-designer"
  created: "2026-08-13"
  updated: "2026-08-13"
version:
  version: "1.0"
  status: "draft"
  date: "2026-08-13"
  author: "AI Model"
refs:
  objective: "docs/formulation/objectives/o02-saas-organization-onboarding.md"
  boundary: "docs/workflow/boundaries/css-b02-saas-organization-onboarding.md"
  interview: ""
  impact_report: ""
  upstream:
    - "docs/specs/cas.md"
    - "docs/specs/cis.md"
  primary: "docs/specs/cas.md"
  related:
    - "docs/specs/srs.md"
    - "docs/engineering/stack.md"
---

# Coding Structure Specification (CSS)

> Generation Boundary: `docs/workflow/boundaries/css-b02-saas-organization-onboarding.md`
> Objective: `docs/formulation/objectives/o02-saas-organization-onboarding.md`

---

## Change History

| Version | Date       | Author   | Description      |
| ------- | ---------- | -------- | ---------------- |
| 1.0     | 2026-08-13 | AI Model | Initial creation |

---

## 1. Introduction

### 1.1 Purpose

本文定義 SaaS Organization Onboarding 功能的程式碼結構規格（CSS）。CSS 定義實現 CAS 架構和 CIS 實作指導所需的具體程式碼結構，包括檔案組織、模組、類別、函數簽名和責任邊界。

### 1.2 Scope

* 前端目錄和檔案結構（React、TypeScript）
* 後端目錄和檔案結構（FastAPI、Python）
* 資料模型和 SQLAlchemy ORM 結構
* 服務層和 Repository 層組織
* 類別和函數簽名

### 1.3 Definitions

| Term | Description |
| ---- | ----------- |
| Package | Python 或 JavaScript 的模組集合 |
| Module | 功能單位（組織 service、repository） |
| Class | 結構化數據或責任單位 |
| Interface | 類別或模組的公開簽名 |

### 1.4 References

* `docs/specs/cas.md` — 15 模組架構
* `docs/specs/cis.md` — 實作指導
* `docs/engineering/stack.md` — 技術棧

### 1.5 Document Overview

- **第 2 章**：結構概覽
- **第 3 章**：前端結構
- **第 4 章**：後端結構
- **第 5 章**：資料模型
- **第 6 章**：結構責任映射

---

## 2. Structure Overview

### 2.1 Structural Context

SaaS Organization Onboarding 的程式碼結構分為前後端兩部分：

**前端**：React SPA，按功能模塊組織（pages、components、hooks、services）
**後端**：FastAPI 應用，按層級組織（routes、services、repositories、models）

### 2.2 Structural Responsibilities

- **前端**：表單、列表、認證狀態管理、API 調用
- **後端**：HTTP 路由、業務邏輯、資料訪問、認證
- **資料模型**：User、Organization、Product、RegistrationToken ORM 定義

### 2.3 Structural Hierarchy

```
frontend/
├── src/
│   ├── pages/           # 頁面級組件
│   ├── components/      # 可重用組件
│   ├── hooks/           # React hooks
│   ├── services/        # API 客戶端
│   ├── types/           # TypeScript 類型
│   └── main.tsx         # 進入點

backend/
├── app/
│   ├── main.py          # FastAPI 進入點
│   ├── routes/          # API 路由
│   ├── services/        # 業務邏輯
│   ├── repositories/    # 資料訪問
│   ├── models/          # SQLAlchemy models
│   ├── schemas/         # Pydantic schemas
│   ├── middleware/      # 認證、授權
│   └── exceptions/      # 自定義異常
```

---

## 3. Frontend Structure

### CSS-PKG-FE-001: Frontend Package

**責任**
React TypeScript SPA 的根包，組織所有前端代碼。

**目錄結構**
```
frontend/
├── src/
│   ├── pages/                  # 頁面級組件
│   │   ├── OrgApplicationPage.tsx
│   │   ├── DashboardPage.tsx
│   │   ├── PasswordSetupPage.tsx
│   │   └── ProductManagementPage.tsx
│   ├── components/             # 可重用組件
│   │   ├── OrgApplicationForm.tsx
│   │   ├── MemberManagementPanel.tsx
│   │   ├── MemberListTable.tsx
│   │   ├── MemberActionDropdown.tsx
│   │   ├── PasswordSetupForm.tsx
│   │   ├── ProductCreationForm.tsx
│   │   └── ErrorMessage.tsx
│   ├── hooks/                  # React hooks
│   │   ├── useAuth.ts
│   │   ├── useOrganization.ts
│   │   ├── useMemberList.ts
│   │   └── useForm.ts
│   ├── services/               # API 客戶端
│   │   ├── api.ts
│   │   ├── authService.ts
│   │   ├── organizationService.ts
│   │   ├── userService.ts
│   │   └── productService.ts
│   ├── types/                  # TypeScript 類型定義
│   │   ├── auth.ts
│   │   ├── organization.ts
│   │   ├── user.ts
│   │   └── product.ts
│   ├── main.tsx                # React 進入點
│   └── App.tsx                 # 根組件
├── package.json
├── tsconfig.json
└── vite.config.ts
```

**追蹤**
- CAS: CAS-MODULE-FE-001 ~ CAS-MODULE-FE-004（4 前端模組）

---

### CSS-MOD-FE-AUTH-001: Authentication Module

**責任**
管理認證狀態、token 儲存和登入/登出邏輯。

**檔案**
- `hooks/useAuth.ts` — React hook 提供認證上下文
- `services/authService.ts` — 登入、登出、token 管理
- `types/auth.ts` — AuthToken、User 類型

**公開介面**

```typescript
// useAuth.ts
function useAuth(): {
  isAuthenticated: boolean
  user: User | null
  login(email: string, password: string): Promise<void>
  logout(): void
  token: string | null
}

// authService.ts
class AuthService {
  login(email: string, password: string, organizationId?: string): Promise<AuthToken>
  logout(): void
  validateToken(token: string): boolean
  getStoredToken(): string | null
}
```

**追蹤**
- CAS: CAS-MODULE-FE-001（Organization Application）
- CIS: CIS-DECISION-AUTH-002（Middleware 概念）

---

### CSS-MOD-FE-FORM-001: Form Management Module

**責任**
表單驗證、狀態管理和提交邏輯。

**檔案**
- `hooks/useForm.ts` — 通用表單 hook
- `components/OrgApplicationForm.tsx` — 組織申請表單
- `components/PasswordSetupForm.tsx` — 密碼設定表單

**簽名示例**

```typescript
// useForm.ts
interface FormState {
  values: Record<string, any>
  errors: Record<string, string>
  touched: Record<string, boolean>
  isSubmitting: boolean
}

function useForm<T>(initialValues: T, onSubmit: (values: T) => Promise<void>) {
  return {
    values: T
    errors: Record<string, string>
    touched: Record<string, boolean>
    setFieldValue(name: string, value: any): void
    setFieldTouched(name: string): void
    handleSubmit(): Promise<void>
    reset(): void
  }
}
```

**追蹤**
- CAS: CAS-MODULE-FE-002、FE-003（Member Management、Password Setup）

---

### CSS-MOD-FE-API-001: API Client Module

**責任**
HTTP 請求、錯誤處理、token 附加。

**檔案**
- `services/api.ts` — HTTP 客戶端基類
- `services/authService.ts` — 認證 API
- `services/organizationService.ts` — 組織 API
- `services/userService.ts` — 成員管理 API

**簽名示例**

```typescript
// api.ts
class APIClient {
  constructor(baseURL: string)
  setToken(token: string): void
  async get<T>(url: string): Promise<T>
  async post<T>(url: string, data: any): Promise<T>
  async patch<T>(url: string, data: any): Promise<T>
}

// organizationService.ts
class OrganizationService {
  constructor(client: APIClient)
  async createOrganization(data: OrgApplicationRequest): Promise<Organization>
  async getOrganization(orgId: string): Promise<Organization>
}

// userService.ts
class UserService {
  constructor(client: APIClient)
  async listMembers(orgId: string, statusFilter?: string): Promise<User[]>
  async inviteMember(orgId: string, email: string): Promise<User>
  async deactivateMember(orgId: string, userId: string): Promise<void>
}
```

**追蹤**
- CAS: CAS-MODULE-FE-002、CAS-MODULE-FE-003、CAS-MODULE-FE-004
- CIS: CIS-FLOW-002、CIS-FLOW-003

---

## 4. Backend Structure

### CSS-PKG-BE-001: Backend Package

**責任**
FastAPI 應用根包，組織所有後端代碼。

**目錄結構**
```
backend/
├── app/
│   ├── main.py                 # FastAPI app、路由掛載
│   ├── routes/                 # API 路由（按功能分組）
│   │   ├── auth.py             # /auth 路由
│   │   ├── organizations.py    # /organizations 路由
│   │   ├── users.py            # /organizations/{org_id}/users 路由
│   │   └── products.py         # /organizations/{org_id}/products 路由
│   ├── services/               # 業務邏輯層
│   │   ├── auth_service.py
│   │   ├── organization_service.py
│   │   ├── user_management_service.py
│   │   ├── registration_service.py
│   │   └── product_service.py
│   ├── repositories/           # 資料訪問層
│   │   ├── base_repository.py
│   │   ├── organization_repository.py
│   │   ├── user_repository.py
│   │   ├── product_repository.py
│   │   └── registration_token_repository.py
│   ├── models/                 # SQLAlchemy ORM models
│   │   ├── organization.py
│   │   ├── user.py
│   │   ├── product.py
│   │   └── registration_token.py
│   ├── schemas/                # Pydantic request/response models
│   │   ├── organization.py
│   │   ├── user.py
│   │   ├── product.py
│   │   └── auth.py
│   ├── middleware/             # 中間件
│   │   ├── auth_middleware.py
│   │   └── error_handler.py
│   ├── exceptions/             # 自定義異常
│   │   └── app_exceptions.py
│   ├── utils/                  # 工具函數
│   │   ├── password_utils.py
│   │   ├── token_utils.py
│   │   └── email_utils.py
│   ├── config.py               # 設定
│   └── database.py             # 資料庫連接
├── requirements.txt
└── main.sh
```

**追蹤**
- CAS: CAS-MODULE-BE-001 ~ CAS-MODULE-BE-007（7 後端服務）

---

### CSS-MOD-BE-AUTH-001: Authentication Module

**責任**
Token 驗證、密碼雜湊、認證邏輯。

**檔案**
- `middleware/auth_middleware.py` — 認證 middleware
- `services/auth_service.py` — 認證業務邏輯
- `utils/password_utils.py` — 密碼雜湊
- `utils/token_utils.py` — Token 生成和驗證

**公開介面**

```python
# middleware/auth_middleware.py
class AuthenticatedUserContext:
    user_id: UUID
    organization_id: UUID
    role: str  # 'admin' | 'member'
    token: str

async def authenticate_middleware(request: Request, call_next: Callable) -> Response:
    # 提取 token，驗證，建立 context
    ...

# services/auth_service.py
class AuthenticationService:
    def login(self, email: str, password: str, organization_id: str = None) -> AuthToken:
        """驗證 email/password，回傳 token"""
        ...
    
    def validate_token(self, token: str) -> AuthenticatedUserContext:
        """驗證 token，回傳認證上下文"""
        ...

# utils/password_utils.py
class PasswordService:
    @staticmethod
    def hash_password(password: str) -> str:
        """使用 bcrypt 雜湊密碼"""
        ...
    
    @staticmethod
    def verify_password(plain: str, hashed: str) -> bool:
        """驗證密碼"""
        ...
```

**追蹤**
- CAS: CAS-MODULE-BE-003（AuthenticationService）、CAS-CONSTRAINT-007
- CIS: CIS-DECISION-AUTH-001/002

---

### CSS-MOD-BE-SERVICE-001: Organization Service

**責任**
組織建立、查詢、管理。

**檔案**
- `services/organization_service.py`
- `repositories/organization_repository.py`

**簽名示例**

```python
class OrganizationService:
    def __init__(self, org_repo: OrganizationRepository, user_service: UserManagementService):
        ...
    
    def create_organization(
        self, 
        name: str, 
        first_user_email: str, 
        password: str
    ) -> Organization:
        """建立組織和首位 admin user，使用 transaction"""
        ...
    
    def get_organization(self, org_id: UUID, user_context: AuthenticatedUserContext) -> Organization:
        """取得組織詳情（檢查 scope）"""
        ...

class OrganizationRepository:
    def create(self, name: str, owner_user_id: UUID) -> Organization:
        """建立 organization 記錄"""
        ...
    
    def find_by_id(self, org_id: UUID) -> Organization | None:
        """依 ID 查詢"""
        ...
```

**追蹤**
- CAS: CAS-MODULE-BE-002、CAS-CONSTRAINT-001/003
- CIS: CIS-FLOW-001

---

### CSS-MOD-BE-SERVICE-002: User Management Service

**責任**
成員邀請、列表、編輯、停用。

**檔案**
- `services/user_management_service.py`
- `services/registration_service.py`
- `repositories/user_repository.py`
- `repositories/registration_token_repository.py`

**簽名示例**

```python
class UserManagementService:
    def invite_member(
        self,
        org_id: UUID,
        email: str,
        authenticated_user: AuthenticatedUserContext
    ) -> User:
        """邀請成員（檢查 quota、email 唯一性）"""
        ...
    
    def list_members(
        self,
        org_id: UUID,
        authenticated_user: AuthenticatedUserContext,
        status_filter: str = None
    ) -> List[User]:
        """列出成員（scope 檢查）"""
        ...
    
    def deactivate_member(
        self,
        org_id: UUID,
        user_id: UUID,
        authenticated_user: AuthenticatedUserContext
    ) -> User:
        """停用成員（軟刪除）"""
        ...

class RegistrationService:
    def generate_token(self, user_id: UUID, org_id: UUID) -> RegistrationToken:
        """生成 7 天有效的 registration token"""
        ...
    
    def setup_password(self, token: str, password: str) -> User:
        """驗證 token，設定密碼，狀態轉移"""
        ...

class UserRepository:
    def create(
        self,
        org_id: UUID,
        email: str,
        password_hash: str,
        role: str,
        status: str
    ) -> User:
        """建立 user 記錄"""
        ...
    
    def find_by_email(self, email: str) -> User | None:
        """全域 email 查詢（唯一性檢查）"""
        ...
    
    def count_active_members(self, org_id: UUID) -> int:
        """計算 active members（配額檢查）"""
        ...
```

**追蹤**
- CAS: CAS-MODULE-BE-005、CAS-MODULE-BE-006
- CAS: CAS-CONSTRAINT-002/004/005
- CIS: CIS-FLOW-002/003/004

---

### CSS-MOD-BE-SERVICE-003: Product Service

**責任**
產品建立、列表。

**檔案**
- `services/product_service.py`
- `repositories/product_repository.py`

**簽名示例**

```python
class ProductService:
    def create_product(
        self,
        org_id: UUID,
        name: str,
        description: str,
        authenticated_user: AuthenticatedUserContext
    ) -> Product:
        """建立產品（admin only，scope 檢查）"""
        ...
    
    def list_products(
        self,
        org_id: UUID,
        authenticated_user: AuthenticatedUserContext
    ) -> List[Product]:
        """列出組織產品"""
        ...
```

**追蹤**
- CAS: CAS-MODULE-BE-007
- CIS: (no specific flow, simple operation)

---

## 5. Data Models

### CSS-CLASS-DATA-001: User Model

**責任**
User 資料結構和資料庫映射。

**檔案**
- `models/user.py` — SQLAlchemy ORM model

**結構定義**

```python
from sqlalchemy import Column, String, Enum
from datetime import datetime
from uuid import UUID

class User(Base):
    __tablename__ = "users"
    
    # 欄位定義（不涉及行為邏輯）
    id: UUID = Column(UUID(as_uuid=True), primary_key=True)
    organization_id: UUID = Column(UUID(as_uuid=True), ForeignKey("organizations.id"))
    email: str = Column(String(255), unique=True, nullable=False, index=True)
    password_hash: str = Column(String(255), nullable=False)
    role: str = Column(Enum("admin", "member"), nullable=False)
    status: str = Column(Enum("invited", "active", "deactivated"), nullable=False)
    created_at: datetime = Column(DateTime, default=datetime.utcnow)
    updated_at: datetime = Column(DateTime, default=datetime.utcnow)
    last_login_at: datetime = Column(DateTime, nullable=True)
    
    # 關係定義
    organization = relationship("Organization", back_populates="users")
```

**追蹤**
- CAS: CAS-MODULE-BE-001（FastAPI Route Layer）
- CIS: CIS-PATTERN-DATA-001（State machine）

---

### CSS-CLASS-DATA-002: Organization Model

```python
class Organization(Base):
    __tablename__ = "organizations"
    
    id: UUID = Column(UUID(as_uuid=True), primary_key=True)
    name: str = Column(String(255), nullable=False)
    created_at: datetime = Column(DateTime, default=datetime.utcnow)
    updated_at: datetime = Column(DateTime, default=datetime.utcnow)
    
    # 關係
    users = relationship("User", back_populates="organization")
    products = relationship("Product", back_populates="organization")
```

---

### CSS-CLASS-DATA-003: RegistrationToken Model

```python
class RegistrationToken(Base):
    __tablename__ = "registration_tokens"
    
    id: UUID = Column(UUID(as_uuid=True), primary_key=True)
    token_string: str = Column(String(255), unique=True, index=True)
    user_id: UUID = Column(UUID(as_uuid=True), ForeignKey("users.id"))
    organization_id: UUID = Column(UUID(as_uuid=True), ForeignKey("organizations.id"))
    issued_at: datetime = Column(DateTime, default=datetime.utcnow)
    expiry_at: datetime = Column(DateTime)
    is_invalid: bool = Column(Boolean, default=False)
    used_at: datetime = Column(DateTime, nullable=True)
    created_at: datetime = Column(DateTime, default=datetime.utcnow)
```

---

### CSS-CLASS-DATA-004: Product Model

```python
class Product(Base):
    __tablename__ = "products"
    
    id: UUID = Column(UUID(as_uuid=True), primary_key=True)
    organization_id: UUID = Column(UUID(as_uuid=True), ForeignKey("organizations.id"))
    name: str = Column(String(255), nullable=False)
    description: str = Column(String(1000), nullable=True)
    created_at: datetime = Column(DateTime, default=datetime.utcnow)
    updated_at: datetime = Column(DateTime, default=datetime.utcnow)
    created_by: UUID = Column(UUID(as_uuid=True), ForeignKey("users.id"))
    
    organization = relationship("Organization", back_populates="products")
```

---

## 6. Structure Responsibility Mapping

| CAS 模組 | CSS 檔案 | 責任 |
| -------- | -------- | ---- |
| CAS-MODULE-FE-001 | `components/OrgApplicationForm.tsx` | 組織申請表單 UI |
| CAS-MODULE-FE-002 | `components/MemberManagementPanel.tsx` | 成員管理 UI |
| CAS-MODULE-FE-003 | `components/PasswordSetupForm.tsx` | 密碼設定表單 UI |
| CAS-MODULE-FE-004 | `components/ProductCreationForm.tsx` | 產品建立表單 UI |
| CAS-MODULE-BE-001 | `routes/auth.py, organizations.py, users.py` | FastAPI 路由 |
| CAS-MODULE-BE-002 | `services/organization_service.py` | 組織業務邏輯 |
| CAS-MODULE-BE-003 | `services/auth_service.py` | 認證邏輯 |
| CAS-MODULE-BE-004 | `middleware/auth_middleware.py` | 授權檢查 |
| CAS-MODULE-BE-005 | `services/user_management_service.py` | 成員管理邏輯 |
| CAS-MODULE-BE-006 | `services/registration_service.py` | Registration token 和密碼設定 |
| CAS-MODULE-BE-007 | `services/product_service.py` | 產品管理邏輯 |
| CAS-MODULE-DA-001 | `repositories/organization_repository.py` | Organization 資料訪問 |
| CAS-MODULE-DA-002 | `repositories/user_repository.py` | User 資料訪問 |
| CAS-MODULE-DA-003 | `repositories/product_repository.py` | Product 資料訪問 |
| CAS-MODULE-DA-004 | `repositories/registration_token_repository.py` | Registration token 資料訪問 |

---

## 7. Structural Conventions

### 命名慣例

**Python**：
- 類別：PascalCase（UserService）
- 函數：snake_case（create_user）
- 常數：UPPER_SNAKE_CASE（MAX_MEMBERS）
- 檔案：snake_case（auth_service.py）

**TypeScript/React**：
- 組件：PascalCase（UserForm.tsx）
- Hook：camelCase 前綴 use（useAuth.ts）
- 類型：PascalCase（User）
- 函數：camelCase（getUserList）
- 檔案：camelCase 或 PascalCase（authService.ts 或 AuthService.ts）

### 模組責任規則

- 每個模組一個明確責任
- Repository 層：無業務邏輯，純資料訪問
- Service 層：業務邏輯，呼叫 Repository 和其他 Service
- Route 層：HTTP 協議處理，呼叫 Service

### 錯誤處理結構

```python
# exceptions/app_exceptions.py
class AppException(Exception):
    http_status: int
    error_code: str
    message: str

class ValidationException(AppException):
    http_status = 400

class UnauthorizedException(AppException):
    http_status = 401

class ForbiddenException(AppException):
    http_status = 403

class QuotaExceededException(AppException):
    http_status = 409

class DuplicateEmailException(AppException):
    http_status = 409
```

---

## 8. Approval and Sign-Off

**文件擁有人**：Structure Designer

**狀態**：Draft（待審核）

**相關邊界**：`docs/workflow/boundaries/css-b02-saas-organization-onboarding.md`

---

**文件生成日期**：2026-08-13  
**版本**：1.0（初稿）  
**下一階段**：CSS 審核或開發任務分割
