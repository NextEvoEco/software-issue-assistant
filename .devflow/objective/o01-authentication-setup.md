# 目標 O01：認證基礎設施實現

**狀態**：待規劃  
**優先級**：P0（關鍵路徑）  
**依賴**：Goal G01 ✅、Interview G01 ✅  
**目標期限**：待定

---

## 目標陳述

實現 Software Issue Assistant 的核心認證基礎設施，使系統能夠：
- 使用 bcrypt 安全地存儲和驗證密碼
- 使用 JWT + Refresh Token 管理工作階段
- 提供完整的認證 API 端點
- 支持令牌刷新和登出機制

---

## 目標範圍

此目標的成功意味著：

1. ✅ **密碼安全**
   - 使用 bcrypt（10-12 輪次）進行密碼雜湊
   - 驗證邏輯正確實現
   - 密碼永遠不以明文存儲

2. ✅ **JWT 工作階段**
   - 訪問令牌（15 分鐘有效期）
   - 刷新令牌（7 天有效期，HTTP-only cookie）
   - 令牌刷新端點
   - 令牌簽名和驗證

3. ✅ **認證 API 端點**
   - POST /api/auth/login
   - POST /api/auth/refresh
   - POST /api/auth/logout
   - GET /api/auth/me
   - POST /api/auth/change-password
   - POST /api/auth/reset-password

4. ✅ **登入限制與帳號鎖定**
   - 追蹤登入失敗次數
   - 5 次失敗後鎖定帳號 15 分鐘
   - 鎖定期間無法登入
   - 記錄到稽審日誌

5. ✅ **密碼策略實施**
   - 最小長度：12 字符
   - 複雜度檢查（大小寫、數字、特殊字符）
   - 防止重複密碼（最近 5 次）

6. ✅ **數據庫基礎設施**
   - users 表完整實現
   - audit_log 表用於記錄認證事件
   - token_blacklist 表用於登出管理

7. ✅ **安全措施**
   - HTTPS 強制
   - CORS 配置
   - CSRF 保護（SameSite cookie）
   - 速率限制（登入端點）
   - 安全的 HTTP-only cookie 設定

---

## 不包含在此目標中

- UI 實現（屬於 O02）
- 路由保護（屬於 O03）
- 用戶管理介面（屬於 O04）
- 稽審日誌查詢界面（屬於 O05）
- SSO 或第三方登入
- 2FA 實現（延後到 O06）

---

## 預期交付物

### 後端代碼結構

```
src/backend/app/
├── core/
│   ├── security.py              # JWT、bcrypt、密碼驗證
│   └── config.py                # 認證配置常數
├── models/
│   ├── user.py                  # User SQLAlchemy 模型
│   ├── audit_log.py             # AuditLog 模型
│   └── token_blacklist.py        # TokenBlacklist 模型
├── schemas/
│   ├── auth.py                  # Pydantic 認證模型
│   └── user.py                  # Pydantic 用戶模型
├── api/
│   └── v1/
│       ├── endpoints/
│       │   └── auth.py          # 認證路由
│       └── dependencies.py      # 認證依賴
└── services/
    └── auth_service.py          # 認證業務邏輯
```

### 數據庫遷移

- Alembic 遷移腳本
- users 表建立
- audit_log 表建立
- token_blacklist 表建立
- 初始化預設角色

### 環境配置

- `.env.example` 更新（JWT 密鑰、過期時間）
- 配置類定義（安全、令牌設定）

### API 文檔

- OpenAPI 規格更新
- 認證端點文檔

---

## 成功條件

此目標成功完成當以下條件全部滿足時：

1. **密碼管理**
   - ✅ 用戶註冊時密碼正確雜湊
   - ✅ 登入時密碼驗證正確
   - ✅ 密碼變更時新密碼正確存儲
   - ✅ 密碼不符合政策時拒絕（長度、複雜度、重複檢查）

2. **令牌管理**
   - ✅ JWT 訪問令牌生成正確
   - ✅ 刷新令牌作為 HTTP-only cookie 發送
   - ✅ 令牌驗證正確檢查簽名和過期
   - ✅ 刷新端點正常工作
   - ✅ 登出時令牌加入黑名單

3. **API 功能**
   - ✅ 登入成功返回令牌和用戶信息
   - ✅ 登入失敗返回正確錯誤
   - ✅ 無效令牌被拒絕（401）
   - ✅ /api/auth/me 返回當前用戶信息
   - ✅ 密碼修改正常工作
   - ✅ 密碼重置流程可用

4. **帳號鎖定**
   - ✅ 5 次登入失敗後鎖定
   - ✅ 鎖定期間（15 分鐘）無法登入
   - ✅ 15 分鐘後自動解鎖
   - ✅ 鎖定事件記錄到 audit_log

5. **稽審**
   - ✅ 所有登入嘗試（成功/失敗）記錄
   - ✅ 帳號鎖定/解鎖記錄
   - ✅ 密碼變更記錄
   - ✅ 包含 IP 地址、User-Agent

6. **安全**
   - ✅ 刷新令牌設置 Secure 和 HttpOnly
   - ✅ CORS 正確配置
   - ✅ 登入端點有速率限制
   - ✅ 密碼從不在日誌中出現
   - ✅ 令牌簽名密鑰安全存儲

7. **性能**
   - ✅ 登入請求 < 500ms（不含網絡）
   - ✅ 令牌驗證 < 10ms
   - ✅ 刷新令牌 < 100ms

8. **測試**
   - ✅ 單元測試覆蓋核心安全功能（> 80%）
   - ✅ 集成測試涵蓋完整登入流程
   - ✅ 異常場景測試（失敗登入、過期令牌等）

---

## 相關工件

**來源**：
- Goal：`.devflow/goal/g01-authentication-access-management.md`
- Intent：`.devflow/intent/g01-authentication-access-management.md`
- Interview：`.devflow/interview/g01-authentication-access-management.md`

**技術參考**：
- 技術堆疊：`.devflow/context/stack.md`
- 數據庫設計：`.devflow/context/database-schema.md`（需更新認證部分）

---

## 後續目標

此目標完成後，將進入以下目標序列：

1. **O02：Login UI** — 實現前端登入頁面
2. **O03：受保護路由** — 實現路由保護和授權檢查
3. **O04：用戶管理** — 實現用戶管理 API 和界面
4. **O05：稽審日誌** — 實現稽審日誌查詢和展示

---

## 估計工作量

**總計**：約 20-30 小時開發時間

- 密碼和令牌邏輯：4-6 小時
- 認證 API 端點：6-8 小時
- 數據庫表和遷移：3-4 小時
- 帳號鎖定邏輯：2-3 小時
- 稽審日誌記錄：2-3 小時
- 安全配置和測試：3-5 小時

---

## 風險與注意事項

### 風險 1：令牌洩漏
**描述**：JWT 令牌若洩漏可被任何人使用  
**緩解**：
- 短期訪問令牌（15 分鐘）
- 長期刷新令牌安全存儲
- 監控異常令牌使用

### 風險 2：密碼暴力破解
**描述**：簡單密碼容易被破解  
**緩解**：
- 強密碼政策（12 字符、複雜度）
- 登入限制和帳號鎖定
- 速率限制
- 未來考慮 2FA

### 風險 3：工作階段管理複雜性
**描述**：JWT + Refresh Token 實現較複雜  
**緩解**：
- 使用成熟的 PyJWT 庫
- 充分的單元測試
- 清晰的文檔和代碼註釋

---

## 簽核與追蹤

**創建日期**：2026-07-29  
**狀態**：待規劃  
**相關決策**：Interview G01 決策 ✅

---

## 相關任務

待創建的任務（`.devflow/tasks/o01/`）：
- [ ] T01：設置項目依賴和環保配置
- [ ] T02：實現密碼雜湊和驗證
- [ ] T03：實現 JWT 和刷新令牌邏輯
- [ ] T04：實現認證 API 端點
- [ ] T05：實現帳號鎖定機制
- [ ] T06：實現稽審日誌記錄
- [ ] T07：實現安全配置（CORS、速率限制等）
- [ ] T08：編寫測試（單元 + 集成）
- [ ] T09：數據庫遷移和初始化
- [ ] T10：本地測試和驗證
