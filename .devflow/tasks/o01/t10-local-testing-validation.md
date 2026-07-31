# 任務 VALIDATION：本地測試和驗證

**目標**：O01 認證基礎設施實現  
**狀態**：進行中（基礎流程完成，整體驗收未通過）
**優先級**：P0  
**依賴**：Objective O01 ✅

---

## 任務描述

完整的本地集成測試和功能驗證

---

## 工作詳情

## 任務範圍

### 本地環境設置
- [x] 複製 .env.example 到 .env
- [x] 設置有效的 JWT_SECRET_KEY
- [x] 確認數據庫配置

### 後端啟動
- [x] 運行 python -m uvicorn app.main:app --reload
- [x] 驗證 OpenAPI 文檔：http://localhost:8000/docs
- [x] 所有認證端點顯示在文檔中

### 手動測試（使用 Postman 或 curl）

#### 基本流程
- [x] 1. POST /api/auth/login → 獲取 accessToken
- [x] 2. GET /api/auth/me → 驗證令牌有效
- [x] 3. POST /api/auth/refresh → 刷新令牌
- [x] 4. POST /api/auth/logout → 登出
- [x] 5. GET /api/auth/me（登出後）→ 驗證被拒

#### 邊界情況
- [x] 錯誤的密碼 → 登入失敗
- [x] 連續 5 次失敗 → 帳號鎖定
- [x] 等待 15 分鐘 → 帳號自動解鎖（整合測試以時間位移驗證，未實際等待 15 分鐘）
- [x] 過期令牌 → 被拒
- [x] 無效令牌 → 被拒

#### 安全驗證
- [x] 刷新令牌為 HttpOnly Cookie
- [x] 無法從 JavaScript 訪問
- [ ] CORS 配置正確
- [ ] 速率限制生效

### 性能測試
- [ ] 登入時間 < 500ms
- [x] 令牌驗證 < 10ms
- [ ] 100 個並發登入請求 < 5 秒

### 日誌驗證
- [x] 稽審日誌記錄所有操作
- [ ] 敏感信息未洩露

## 驗收標準
- [x] 所有端點功能正確
- [ ] 邊界情況處理正確
- [ ] 性能滿足要求
- [ ] 安全措施有效
- [ ] 日誌記錄完整
- [ ] 無未預期的錯誤

## 估計工作量
3-4 小時

---

## 進度追蹤

**開始日期**：2026-07-30
**預計完成**：待定  
**實際完成**：待定

**簽核狀態**：未通過

---

## 相關工件

- 目標：.devflow/objective/o01-authentication-setup.md
- Interview：.devflow/interview/g01-authentication-access-management.md
- 技術參考：.devflow/context/stack.md、.devflow/context/conventions.md

---

## 備註

- 既有證據顯示 ASGI 與實際 Uvicorn 啟動、OpenAPI 文件及基本認證流程均已驗證。
- 本次執行 `validate_auth_local.py` 時登入耗時約 631.4ms，未符合 `< 500ms` 驗收門檻。
- JWT 效能單元測試通過（1 passed），令牌建立及驗證符合既有測試門檻。
- 驗證腳本目前只測試 20 個並行失敗登入請求，尚未驗證「100 個並發登入請求 < 5 秒」。
- 速率限制目前僅有單元測試，尚缺實際端點驗證；CORS 也尚未完成完整整合驗證。
- 稽審事件已有覆蓋，但敏感欄位清理仍有巢狀資料與大小寫鍵名缺口，因此不能確認敏感資訊完全未洩露。
- 15 分鐘自動解鎖透過時間位移測試確認，未進行實際等待 15 分鐘的人工驗證。
