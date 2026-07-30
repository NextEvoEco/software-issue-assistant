# 任務 CONFIGURATION：實現安全配置

**目標**：O01 認證基礎設施實現  
**狀態**：待規劃  
**優先級**：P0  
**依賴**：Objective O01 ✅

---

## 任務描述

配置 CORS、CSRF、速率限制等安全措施

---

## 工作詳情

## 任務範圍

### CORS 配置
- [ ] 在 FastAPI 中設置 CORSMiddleware
- [ ] 允許的來源：localhost:3000（開發），生產 URL
- [ ] 允許的方法：GET、POST、PATCH、DELETE
- [ ] 允許的頭：Authorization、Content-Type
- [ ] 允許 credentials（用於 Cookie）

### CSRF 保護
- [ ] 使用 SameSite=Strict 設置 Cookie
- [ ] Secure 標誌（HTTPS only）
- [ ] HttpOnly 標誌（無 JavaScript 訪問）

### 速率限制
- [ ] 登入端點：5 次/15 分鐘
- [ ] 密碼重置：3 次/小時
- [ ] 通用 API：100 次/分鐘（可選）
- [ ] 使用 slowapi 庫或自定義實現

### 安全頭
- [ ] X-Content-Type-Options: nosniff
- [ ] X-Frame-Options: DENY
- [ ] X-XSS-Protection: 1; mode=block
- [ ] Strict-Transport-Security（HTTPS）

### 密碼策略配置
- [ ] 強制 HTTPS（可在開發環境禁用）
- [ ] 令牌簽名密鑰安全性檢查
- [ ] 環保變數驗證

## 驗收標準
- ✅ CORS 配置正確
- ✅ 令牌 Cookie 設置安全
- ✅ 速率限制生效
- ✅ 安全頭設置完整
- [ ✅ 集成測試驗證安全措施

## 估計工作量
3-5 小時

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
