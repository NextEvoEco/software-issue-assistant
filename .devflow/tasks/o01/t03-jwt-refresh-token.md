# 任務 TOKEN：實現 JWT 和刷新令牌邏輯

**目標**：O01 認證基礎設施實現  
**狀態**：待規劃  
**優先級**：P0  
**依賴**：Objective O01 ✅

---

## 任務描述

實現 JWT 訪問令牌和 HTTP-only 刷新令牌機制

---

## 工作詳情

## 任務範圍

### JWT 訪問令牌
- [ ] src/backend/app/core/security.py：
  - create_access_token(data: dict, expires_delta: timedelta) -> str — 生成 JWT
  - erify_token(token: str) -> dict — 驗證和解碼 JWT
  - 令牌中包含：user_id、email、roles
  - 簽名算法：HS256
  - 有效期：15 分鐘

### 刷新令牌
- [ ] 作為 HttpOnly 安全 Cookie 發送
- [ ] 有效期：7 天
- [ ] 存儲到 token_blacklist 表供撤銷

### 令牌依賴
- [ ] src/backend/app/api/dependencies.py：
  - get_current_user(token: str = Depends(oauth2_scheme)) — 從令牌提取用戶
  - 
equire_role(role: str) — 角色檢查依賴

### 令牌撤銷（登出）
- [ ] 將令牌加入 token_blacklist 表
- [ ] 刪除 refresh token cookie
- [ ] 清除前端令牌存儲

## 驗收標準
- ✅ JWT 生成、驗證正確
- ✅ Refresh token 作為 HttpOnly Cookie 發送
- ✅ 令牌過期自動拒絕
- ✅ 撤銷後令牌無法使用
- ✅ 單元測試 > 85%
- ✅ 性能：生成 < 50ms，驗證 < 10ms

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
