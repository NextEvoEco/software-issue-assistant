# 意圖 G01：登入及人員權限管理實現

**最後更新**：2026-07-29  
**版本**：0.1.0

---

## 概述

本文件澄清 Goal G01（登入及人員權限管理）的實現方向，基於 UI 設計規格和技術堆疊確認。

**相關文件**：
- Goal：`.devflow/goal/g01-authentication-access-management.md`
- Design：`.devflow/design/README.md`
- 技術堆疊：`.devflow/context/stack.md`

---

## 用戶需求確認

### 功能需求（來自 Goal G01）

1. **用戶認證**
   - 登入、登出、工作階段管理
   - 登入失敗狀態處理
   - 未驗證用戶導向 `/login`

2. **路由與授權**
   - 受保護的前端路由
   - 後端 API 授權檢查
   - 權限必須在後端強制執行

3. **人員管理**（管理員功能）
   - 檢視人員帳號列表
   - 人員帳號的建立、維護、啟用、停用、鎖定、解鎖
   - 角色指派與權限管理

4. **稽核與合規**
   - 登入嘗試記錄
   - 帳號狀態變更追蹤
   - 重要權限異動可追溯

### UI 規格確認（來自 Design）

1. **Login 頁面** (`/login`)
   - 郵箱 + 密碼輸入
   - 「記住我」複選框
   - 忘記密碼連結
   - 失敗狀態展示（警告橫幅 + 欄位錯誤）
   - 成功後導向 `/`

2. **Personal Settings 頁面** (`/settings`)
   - 帳號卡片（頭像、顯示名稱、郵箱）
   - 語言設定（繁體中文、English、日本語預留）
   - 主題設定（Light、Dark、System）
   - 保存/取消按鈕

3. **Sidebar Avatar Menu**
   - 個人設定導航
   - 登出功能

4. **色彩 Token 和設計系統**
   - 已確認的 light/dark 主題 token
   - 響應式設計指南

---

## 澄清檢查點

### 1. 認證方式

**問題**：Goal 中提到「驗證方式、工作階段機制、密碼策略」屬於 technical track 決策，但實現時需要明確：

**待確認項目**：
- [ ] 密碼策略（長度、複雜度、過期政策）
- [ ] 工作階段存儲方式（JWT、Session Cookie、其他）
- [ ] 工作階段過期時間
- [ ] 登入嘗試限制和帳號鎖定策略（失敗次數、鎖定時間）
- [ ] 是否需要雙因素認證（2FA）

### 2. 角色與權限模型

**問題**：Goal 中提到「至少要能區分一般使用者與管理人員」，但最終角色集合需確認

**待確認項目**：
- [ ] 角色定義（一般使用者、管理員、其他）
- [ ] 每個角色的權限矩陣
- [ ] 是否支持自定義角色
- [ ] 是否支持多角色分配

### 3. 人員管理界面

**問題**：Goal 中提到 User Management UI，但 Design 中尚未看到具體規格

**待確認項目**：
- [ ] User Management 頁面位置和路由
- [ ] 管理員看到的人員列表頁面設計
- [ ] 新增人員的流程（手動/CSV 導入/SSO）
- [ ] 帳號操作的確認流程（停用/鎖定是否需要確認）

### 4. SSO 和第三方登入

**問題**：Goal 中明確 「未經 technical track 確認的 SSO、身分供應商或目錄服務選型」不在範圍內

**決策**：
- [ ] 第一版本是否支持 SSO？（建議：否，作為後續目標）
- [ ] 是否需要預留 SSO 介面？

### 5. 工作階段與導航

**問題**：Design 中沒有顯示 User Management 頁面，但 Goal 中要求此功能

**待確認項目**：
- [ ] User Management 頁面的路由（例如 `/admin/users`）
- [ ] 誰可以訪問此頁面（僅管理員？）
- [ ] 頁面在 sidebar 中的位置

### 6. 前端路由保護

**問題**：實現方式和最佳實踐

**待確認項目**：
- [ ] React Router 中的路由保護方式
- [ ] 未驗證用戶訪問受保護路由時的行為（重定向到 `/login`）
- [ ] 會話過期後的處理（是否顯示提示）

### 7. 後端 API 設計

**問題**：認證和授權 API 端點設計

**待確認項目**：
- [ ] POST /api/auth/login 的請求/響應格式
- [ ] 工作階段令牌在哪裡儲存（HTTP-only cookie？Authorization 頭？）
- [ ] GET /api/auth/me 端點（獲取當前用戶信息）
- [ ] POST /api/auth/logout 實現
- [ ] GET /api/users （列表）和 PATCH /api/users/{id} （更新）的端點設計
- [ ] 權限檢查的實現方式（Middleware / Decorator / 其他）

---

## 技術棧考量

根據 A01 技術堆疊確認：

### 前端
- **React 18.x + TypeScript** — 使用 React Router 進行路由保護
- **狀態管理** — Zustand 存儲當前用戶信息和認證狀態
- **設計系統** — 已確認的 Design token 和 UI primitives

### 後端
- **FastAPI** — 實現認證 API 端點
- **SQLAlchemy ORM** — 用戶、角色、權限表管理
- **工作階段管理** — 需選擇實現方式（JWT / Session）

### 數據庫（SQLite）
- **users 表** — 郵箱、密碼雜湊、顯示名稱、頭像、狀態（active/locked）
- **roles 表** — 角色定義
- **permissions 表** — 權限定義
- **user_roles 表** — 用戶與角色的關聯
- **audit_log 表** — 登入嘗試、帳號狀態變更、權限異動記錄

---

## 成功條件映射

| Goal Success Condition        | 實現方式                       | 狀態     |
| ----------------------------- | ------------------------------ | -------- |
| 用戶可以完成登入              | Login 頁面按 Design 實現       | ⏳ 待實現 |
| 登出清除工作階段              | 後端 logout API + 前端清除狀態 | ⏳ 待實現 |
| 未驗證/權限不足的要求一致處理 | 路由保護 + API 授權中間件      | ⏳ 待實現 |
| 管理人員可以管理帳號          | User Management 頁面 + API     | ⏳ 待實現 |
| 角色與權限可被指派和強制執行  | 後端權限檢查 + API 端點        | ⏳ 待實現 |
| 具有稽核記錄                  | audit_log 表 + 日誌 API        | ⏳ 待實現 |
| UI 依循設計規格               | 按 Design README 實現          | ⏳ 待實現 |

---

## 建議的 Objective 分解

基於澄清結果，建議分為以下 Objective：

1. **O01-Auth-Setup** — 認證基礎設施
   - 密碼雜湊和驗證
   - 工作階段管理
   - 登入 API

2. **O02-Login-UI** — 登入頁面前端實現
   - Login 頁面組件
   - 狀態管理
   - 錯誤處理

3. **O03-Protected-Routes** — 路由保護
   - 前端路由衛士
   - 後端授權中間件
   - 未授權的錯誤處理

4. **O04-User-Management** — 人員管理
   - 角色與權限模型
   - User Management API
   - User Management UI

5. **O05-Audit-Logging** — 稽核日誌
   - 日誌記錄系統
   - 稽核 API

---

## 參考資料

### Design 規格位置
- 完整 UI 規格：`.devflow/design/README.md`
- Login 詳細設計：§5.1
- Personal Settings：§5.2
- 色彩 Token：§2.1-2.5
- 組件原型：§3.1-3.11
- 導航和路由：§6
- 無障礙要求：§8
- 驗收清單：§9

### 相關決策
- 技術堆疊：`.devflow/context/stack.md`
- 數據庫設計：`.devflow/context/database-schema.md`
- 後端架構：`.devflow/context/architecture.md`

---

## 下一步

1. **確認澄清項目** — 依照上述檢查點完成確認
2. **設計權限模型** — 確定角色和權限矩陣
3. **設計數據庫 Schema** — 補充 database-schema.md 中的認證部分
4. **設計 API 契約** — 確定認證和用戶管理 API 端點
5. **創建 O01 Objective** — 作為認證功能的第一個實現目標
