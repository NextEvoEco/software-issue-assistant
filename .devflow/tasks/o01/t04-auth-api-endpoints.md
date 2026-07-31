# 任務 ENDPOINTS：實現認證 API 端點

**目標**：O01 認證基礎設施實現  
**狀態**：進行中（功能完成，效能驗收待處理）
**優先級**：P0  
**依賴**：Objective O01 ✅

---

## 任務描述

實現 6 個核心認證 API 端點

---

## 工作詳情

## 任務範圍

### 端點實現

1. **POST /api/auth/login**
   - [x] 接受 email、password、rememberMe
   - [x] 檢查帳號鎖定狀態
   - [x] 驗證密碼
   - [x] 返回 accessToken 和用戶信息
   - [x] 設置 refreshToken cookie

2. **POST /api/auth/refresh**
   - [x] 從 cookie 讀取 refresh token
   - [x] 驗證並解碼
   - [x] 發送新的 access token
   - [x] 更新 refresh token cookie

3. **POST /api/auth/logout**
   - [x] 將令牌加入黑名單
   - [x] 清除 refresh token cookie
   - [x] 返回成功信息

4. **GET /api/auth/me**
   - [x] 需要認證
   - [x] 返回當前用戶信息

5. **POST /api/auth/change-password**
   - [x] 驗證當前密碼
   - [x] 驗證新密碼複雜度
   - [x] 檢查密碼重複
   - [x] 更新數據庫

6. **POST /api/auth/reset-password**
   - [x] 接受 email
   - [x] 生成一次性令牌（10 分鐘過期）
   - [x] 發送到郵箱（開發模式回傳 token，production 不洩漏）

### 錯誤處理
- [x] 401 Unauthorized — 無效令牌
- [x] 403 Forbidden — 無足夠權限
- [x] 422 Unprocessable Entity — 驗證失敗
- [x] 429 Too Many Requests — 速率限制
- [x] 500 Internal Server Error — 服務錯誤

### 日誌記錄
- [x] 每個端點記錄訪問（成功/失敗）
- [x] 敏感操作記錄（登入、登出、密碼變更）

## 驗收標準
- [x] 6 個端點功能正確
- [x] 錯誤處理完整
- [x] OpenAPI 文檔自動生成
- [x] 集成測試覆蓋所有端點（2026-07-31：21 passed）
- [ ] 響應時間 < 200ms（除郵件發送）；2026-07-31 本機 login 約 631ms

## 估計工作量
6-8 小時

---

## 進度追蹤

**開始日期**：2026-07-30
**預計完成**：待效能改善後確認
**實際完成**：待定

**簽核狀態**：功能範圍已驗證；效能驗收未通過

---

## 相關工件

- 目標：.devflow/objective/o01-authentication-setup.md
- Interview：.devflow/interview/g01-authentication-access-management.md
- 技術參考：.devflow/context/stack.md、.devflow/context/conventions.md

---

## 備註

- 實作證據：`.devflow/evidence/o01/e04-auth-api-endpoints.md`
- 2026-07-31 執行 `python -m pytest -q tests/integration`：21 passed。
- 2026-07-31 執行 local validation：6 個 OpenAPI auth paths 全部存在，
  但 login 約 631ms，未達本任務 `< 200ms` 標準。
- 完整測試結果為 49 passed、1 failed；失敗項為 bcrypt hash performance
  558ms 超過 500ms，與目前登入效能瓶頸一致。
