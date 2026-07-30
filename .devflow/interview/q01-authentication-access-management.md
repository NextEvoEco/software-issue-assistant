# Interview G01：登入及人員權限管理技術決策

**日期**：2026-07-29  
**參與者**：Claude Code + 用戶（Spark Tsai）  
**目的**：確認認證、授權、人員管理的技術方案

---

## 背景

基於 Intent G01 的 7 個澄清檢查點，本 Interview 進行技術決策討論。

**相關文件**：
- Goal：`.devflow/goal/g01-authentication-access-management.md`
- Intent：`.devflow/intent/g01-authentication-access-management.md`
- Design：`.devflow/design/README.md`
- 技術堆疊：`.devflow/context/stack.md`

---

## 決策記錄

### 1. 認證方式

#### 1.1 密碼存儲和驗證

**方案選擇**：
```
使用 bcrypt 進行密碼雜湊存儲
```

**理由**：
- 安全性高，抗彩虹表攻擊
- Python 標準庫支持（passlib）
- 工作因子可調整以應對算力提升

**決策**：✅ 使用 bcrypt（10-12 輪次）

#### 1.2 工作階段機制

**選項比較**：

| 方案                   | 優點                     | 缺點                       | 建議     |
| ---------------------- | ------------------------ | -------------------------- | -------- |
| JWT                    | 無狀態、易擴展、跨域友善 | 撤銷困難、令牌大、時鐘同步 | ⭐ 推薦   |
| Session Cookie         | 伺服器控制、易撤銷       | 狀態存儲、集群難           | 次選     |
| 混合（JWT + 刷新令牌） | 折中方案                 | 實現複雜                   | 進階用例 |

**決策**：✅ JWT 基于访问令牌 + HTTP-only refresh token cookie（混合方案）
- 訪問令牌（JWT）：15 分鐘有效期，放在 Memory
- 刷新令牌（Secure HTTP-only Cookie）：7 天有效期，伺服器白名單管理
- 理由：兼顧安全性和用戶體驗

#### 1.3 密碼政策

**決策**：✅ 以下政策
- 最小長度：12 字符
- 複雜度：至少包含大寫、小寫、數字、特殊字符
- 過期政策：無期限（可在 O06 中考慮強制更換）
- 重複禁止：不允許最近 5 次使用過的密碼

#### 1.4 登入嘗試限制

**決策**：✅ 以下限制
- 5 次失敗後鎖定帳號 15 分鐘
- 鎖定期間無法登入（顯示倒計時）
- 鎖定狀態在 audit_log 中記錄
- 管理員可手動解鎖

#### 1.5 雙因素認證（2FA）

**決策**：⏳ 延後到 O06（未來目標）
- 第一版本不實現
- 在 user_profile 表預留 2fa_enabled 欄位
- 為未來擴展預留 API 端點設計

---

### 2. 角色與權限模型

#### 2.1 角色定義

**決策**：✅ 以下角色（v1 版本）
```
- admin     : 管理員，完全存取
- user      : 一般用戶，查詢和提交問題
- viewer    : 檢視者，唯讀存取（可選）
```

**對應權限**：

| 資源         | Admin | User | Viewer |
| ------------ | ----- | ---- | ------ |
| 查詢問題     | ✅     | ✅    | ✅      |
| 提交問題     | ✅     | ✅    | ❌      |
| 上傳文件     | ✅     | ✅    | ❌      |
| 管理用戶     | ✅     | ❌    | ❌      |
| 管理角色     | ✅     | ❌    | ❌      |
| 查看稽核日誌 | ✅     | ❌    | ❌      |

#### 2.2 自定義角色

**決策**：⏳ 延後到 O07（企業功能）
- v1 不支持
- 在 roles 表設計時預留 custom_role 欄位

#### 2.3 多角色支持

**決策**：✅ 支持單個用戶多角色
- user_roles 表為 many-to-many
- 權限為所有角色的並集
- 例：user 可同時有 admin 和 viewer 角色

---

### 3. 人員管理界面

#### 3.1 User Management 頁面設計

**決策**：✅ 在 Design README 基礎上擴展
- 頁面路由：`/admin/users`
- 側邊欄：新增「管理」分組，包含 Users、Roles（未來）、Audit Log
- 訪問控制：僅 admin 角色可訪問

**頁面內容**：
- 用戶列表（表格）：姓名、郵箱、角色、狀態、最後登入時間
- 快速操作：啟用/停用、鎖定/解鎖、編輯、刪除
- 新增用戶按鈕 → 模態表單
- 篩選和搜尋功能

#### 3.2 新增人員流程

**決策**：✅ 支持以下方式
- **手動新增**：表單輸入郵箱、姓名、初始角色
- **CSV 匯入**：（延後到 O08）

**初始密碼**：
- 系統生成臨時密碼（12 字符）
- 郵件發送到用戶
- 用戶首次登入時必須修改

#### 3.3 帳號操作確認

**決策**：✅ 以下操作需要確認
- 刪除用戶：「警告」模態，要求輸入用戶郵箱確認
- 停用用戶：「確認」對話
- 鎖定用戶：「確認」對話
- 重置密碼：「確認」對話，並通知用戶

---

### 4. SSO 和第三方登入

**決策**：✅ 第一版本不實現 SSO
- 推遲到 O09（企業特性）
- 在 user_profile 表預留 sso_provider 欄位
- 認證流程設計時預留 SSO 擴展點

**理由**：
- 簡化初期實現複雜度
- 聚焦核心認證功能
- 可於後續版本添加

---

### 5. 工作階段與導航

#### 5.1 User Management 頁面位置

**決策**：✅ 路由和導航
- 路由：`/admin/users`
- Sidebar：新增「Admin」分組（僅 admin 可見）
  - Users → `/admin/users`
  - Audit Log → `/admin/audit-log`
  - Roles（未來）→ `/admin/roles`
- 訪問控制：由後端和前端路由衛士雙重檢查

#### 5.2 Admin Sidebar 視見性

**決策**：✅ 條件式顯示
```
- 邏輯：currentUser.roles 包含 'admin'
- 位置：在「Issue Trace Search」和「Files」下方
- 標籤：「Admin」分組
- Icon：gear icon（與 Personal Settings 區別）
```

---

### 6. 前端路由保護

#### 6.1 路由保護策略

**決策**：✅ 使用 React Router 受保護路由
```typescript
// 前端保護
<ProtectedRoute 
  path="/admin/users" 
  requiredRole="admin"
/>

// 後端授權檢查（雙重防御）
GET /api/users → 401 if not authenticated, 403 if not admin
```

#### 6.2 未驗證用戶處理

**決策**：✅ 以下行為
- 訪問受保護路由 → 重定向到 `/login`
- 登入頁帶 `redirectTo` 參數，登入成功後回到原頁面
- 例：訪問 `/admin/users` 未登入 → 重定向 `/login?redirectTo=/admin/users`

#### 6.3 會話過期處理

**決策**：✅ 自動刷新 + 提示
- JWT 訪問令牌過期：自動使用 refresh token 刷新
- 刷新令牌過期：顯示提示，要求重新登入
- 在後台靜默刷新，無打擾（可選 toast 提示）

---

### 7. 後端 API 設計

#### 7.1 認證端點

**決策**：✅ 以下 API

```http
# 登入
POST /api/auth/login
Body: { email: string, password: string, rememberMe?: boolean }
Response: { accessToken: string, user: {id, email, displayName, roles[]} }
Cookie: refreshToken (Secure, HttpOnly)

# 刷新令牌
POST /api/auth/refresh
Response: { accessToken: string }

# 登出
POST /api/auth/logout
Response: { success: boolean }

# 當前用戶
GET /api/auth/me
Response: { id, email, displayName, roles[], locale, theme, avatarUrl }

# 修改密碼
POST /api/auth/change-password
Body: { currentPassword: string, newPassword: string }
Response: { success: boolean }

# 重置密碼（管理員/用戶自助）
POST /api/auth/reset-password
Body: { email: string }
Response: { success: boolean, message: "Check your email" }
```

#### 7.2 用戶管理端點

**決策**：✅ 以下 API

```http
# 列出用戶（需 admin）
GET /api/admin/users?page=1&limit=20&search=keyword&status=active
Response: { users: [...], total: number, page: number }

# 獲取用戶詳情（需 admin）
GET /api/admin/users/{userId}
Response: { id, email, displayName, roles[], status, lastLoginAt, ... }

# 建立用戶（需 admin）
POST /api/admin/users
Body: { email: string, displayName: string, roles: string[] }
Response: { id, email, tempPassword: string (一次性) }

# 更新用戶（需 admin）
PATCH /api/admin/users/{userId}
Body: { displayName?: string, roles?: string[] }
Response: { id, email, displayName, roles[] }

# 刪除用戶（需 admin）
DELETE /api/admin/users/{userId}
Response: { success: boolean }

# 停用/啟用用戶（需 admin）
PATCH /api/admin/users/{userId}/status
Body: { status: 'active' | 'inactive' }
Response: { id, status }

# 鎖定/解鎖用戶（需 admin）
PATCH /api/admin/users/{userId}/lock
Body: { locked: boolean }
Response: { id, locked, lockedUntil?: timestamp }

# 重置用戶密碼（需 admin）
POST /api/admin/users/{userId}/reset-password
Response: { tempPassword: string }
```

#### 7.3 稽核日誌端點

**決策**：✅ 以下 API

```http
# 列出稽核日誌（需 admin）
GET /api/admin/audit-log?page=1&limit=50&action=login&userId=xxx
Response: { logs: [...], total: number }

# 日誌條目結構
{
  id: string,
  timestamp: ISO8601,
  action: 'login' | 'logout' | 'create_user' | 'delete_user' | 'lock_user' | 'unlock_user' | 'permission_change',
  userId: string,
  targetUserId?: string,  // 如果操作作用於另一個用戶
  ipAddress: string,
  userAgent: string,
  status: 'success' | 'failure',
  details: object  // 根據 action 包含額外信息
}
```

#### 7.4 權限檢查實現

**決策**：✅ 使用中間件 + 裝飾器

```python
# FastAPI 中間件方式
@app.middleware("http")
async def auth_middleware(request, call_next):
    token = request.headers.get("Authorization")
    if token:
        user = verify_token(token)
        request.state.user = user

# 路由保護裝飾器
@router.get("/admin/users")
@require_auth
@require_role("admin")
async def list_users():
    pass

# 或在端點內部檢查
@router.get("/admin/users")
async def list_users(request: Request):
    if not request.state.user:
        raise HTTPException(401, "Unauthorized")
    if "admin" not in request.state.user.roles:
        raise HTTPException(403, "Forbidden")
    pass
```

---

## 數據庫設計

### 新增表

```sql
-- 用戶表
CREATE TABLE users (
    id TEXT PRIMARY KEY,
    email TEXT UNIQUE NOT NULL,
    password_hash TEXT NOT NULL,
    display_name TEXT,
    avatar_url TEXT,
    status TEXT DEFAULT 'active',  -- active, inactive, locked
    locked_until TIMESTAMP,
    locale TEXT DEFAULT 'zh-Hant',
    theme TEXT DEFAULT 'light',
    sso_provider TEXT,  -- 預留用於未來 SSO
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    last_login_at TIMESTAMP,
    INDEX idx_email (email),
    INDEX idx_status (status)
);

-- 角色表
CREATE TABLE roles (
    id TEXT PRIMARY KEY,
    name TEXT UNIQUE NOT NULL,  -- admin, user, viewer
    description TEXT,
    custom_role BOOLEAN DEFAULT FALSE,  -- 預留用於自定義角色
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- 用戶角色關聯
CREATE TABLE user_roles (
    id TEXT PRIMARY KEY,
    user_id TEXT NOT NULL,
    role_id TEXT NOT NULL,
    assigned_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE,
    FOREIGN KEY (role_id) REFERENCES roles(id),
    UNIQUE(user_id, role_id),
    INDEX idx_user_id (user_id)
);

-- 權限表
CREATE TABLE permissions (
    id TEXT PRIMARY KEY,
    role_id TEXT NOT NULL,
    resource TEXT NOT NULL,  -- users, audit_log, etc.
    action TEXT NOT NULL,    -- read, write, delete
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (role_id) REFERENCES roles(id) ON DELETE CASCADE,
    UNIQUE(role_id, resource, action)
);

-- 稽核日誌表
CREATE TABLE audit_log (
    id TEXT PRIMARY KEY,
    timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    action TEXT NOT NULL,  -- login, logout, create_user, etc.
    user_id TEXT,
    target_user_id TEXT,  -- 如果操作作用於另一個用戶
    ip_address TEXT,
    user_agent TEXT,
    status TEXT DEFAULT 'success',  -- success, failure
    details JSON,
    INDEX idx_timestamp (timestamp),
    INDEX idx_user_id (user_id),
    INDEX idx_action (action)
);

-- 刷新令牌黑名單（用於登出）
CREATE TABLE token_blacklist (
    id TEXT PRIMARY KEY,
    user_id TEXT NOT NULL,
    token_jti TEXT UNIQUE NOT NULL,
    expires_at TIMESTAMP NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(id),
    INDEX idx_expires_at (expires_at)
);
```

---

## 前端狀態管理

**使用 Zustand**：

```typescript
interface AuthStore {
  currentUser: User | null;
  accessToken: string | null;
  isAuthenticated: boolean;
  
  login: (email, password) => Promise<void>;
  logout: () => Promise<void>;
  refreshToken: () => Promise<void>;
  setCurrentUser: (user: User | null) => void;
}

interface User {
  id: string;
  email: string;
  displayName: string;
  roles: string[];
  locale: string;
  theme: string;
  avatarUrl?: string;
}
```

---

## 安全考慮

1. **HTTPS Only** — 所有認證通信必須 HTTPS
2. **CORS 配置** — 限制允許的來源
3. **CSRF 保護** — 使用 SameSite cookie 屬性
4. **速率限制** — 登入端點限制（5 次/15 分鐘）
5. **日誌敏感信息** — 不記錄密碼或敏感令牌
6. **令牌過期** — 訪問令牌短期（15 分），刷新令牌長期（7 天）
7. **密碼重置** — 使用一次性令牌（10 分鐘過期）

---

## 下一步

1. **技術決策確認** — 簽核上述決策
2. **數據庫遷移** — 創建 users、roles、permissions、audit_log 表
3. **API 實現** — 實現認證端點（O01）
4. **前端路由** — 實現路由保護（O03）
5. **User Management UI** — 實現管理界面（O04）
6. **稽核日誌** — 實現日誌記錄（O05）

---

## 相關文件更新

需要更新的文件：
- `.devflow/context/database-schema.md` — 添加認證表定義
- `.devflow/context/api-design.md` — 添加認證和用戶管理 API 端點
- O01-O05 Objective 文件（基於本決策）
