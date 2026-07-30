# 任務 ENDPOINTS：實現認證 API 端點

**目標**：O01 認證基礎設施實現  
**狀態**：待規劃  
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
   - [ ] 接受 email、password、rememberMe
   - [ ] 檢查帳號鎖定狀態
   - [ ] 驗證密碼
   - [ ] 返回 accessToken 和用戶信息
   - [ ] 設置 refreshToken cookie

2. **POST /api/auth/refresh**
   - [ ] 從 cookie 讀取 refresh token
   - [ ] 驗證並解碼
   - [ ] 發送新的 access token
   - [ ] 更新 refresh token cookie

3. **POST /api/auth/logout**
   - [ ] 將令牌加入黑名單
   - [ ] 清除 refresh token cookie
   - [ ] 返回成功信息

4. **GET /api/auth/me**
   - [ ] 需要認證
   - [ ] 返回當前用戶信息

5. **POST /api/auth/change-password**
   - [ ] 驗證當前密碼
   - [ ] 驗證新密碼複雜度
   - [ ] 檢查密碼重複
   - [ ] 更新數據庫

6. **POST /api/auth/reset-password**
   - [ ] 接受 email
   - [ ] 生成一次性令牌（10 分鐘過期）
   - [ ] 發送到郵箱（模擬或集成）

### 錯誤處理
- [ ] 401 Unauthorized — 無效令牌
- [ ] 403 Forbidden — 無足夠權限
- [ ] 422 Unprocessable Entity — 驗證失敗
- [ ] 429 Too Many Requests — 速率限制
- [ ] 500 Internal Server Error — 服務錯誤

### 日誌記錄
- [ ] 每個端點記錄訪問（成功/失敗）
- [ ] 敏感操作記錄（登入、登出、密碼變更）

## 驗收標準
- ✅ 6 個端點功能正確
- ✅ 錯誤處理完整
- ✅ OpenAPI 文檔自動生成
- ✅ 集成測試覆蓋所有端點
- ✅ 響應時間 < 200ms（除郵件發送）

## 估計工作量
6-8 小時

---

## 進度追蹤

**開始日期**：待定  
**預計完成**：待定  
**實際完成**：待定

**簽核狀態**：待規劃

---

## 相關工件

- 目標：.devflow/objective/o01-authentication-setup.md
- Interview：.devflow/interview/g01-authentication-access-management.md
- 技術參考：.devflow/context/stack.md、.devflow/context/conventions.md

---

## 備註

（待填充）
