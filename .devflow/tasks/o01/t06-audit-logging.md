# 任務 LOGGING：實現稽審日誌記錄

**目標**：O01 認證基礎設施實現  
**狀態**：待規劃  
**優先級**：P0  
**依賴**：Objective O01 ✅

---

## 任務描述

記錄所有認證相關事件到稽審日誌

---

## 工作詳情

## 任務範圍

### 日誌事件類型
- [ ] login_success — 成功登入
- [ ] login_failed — 登入失敗
- [ ] login_locked — 帳號鎖定
- [ ] login_unlocked — 帳號解鎖
- [ ] password_changed — 密碼變更
- [ ] password_reset_requested — 密碼重置請求
- [ ] logout — 登出
- [ ] token_refresh — 令牌刷新

### 日誌信息
- [ ] timestamp — 事件時間
- [ ] action — 事件類型
- [ ] user_id — 用戶 ID
- [ ] target_user_id — 被操作用戶（如適用）
- [ ] ip_address — IP 地址
- [ ] user_agent — User-Agent
- [ ] status — success/failure
- [ ] details — 額外信息（JSON）

### 日誌記錄實現
- [ ] src/backend/app/services/audit_service.py
- [ ] log_event(action, user_id, ...) — 記錄事件
- [ ] 在認證相關操作後調用
- [ ] 性能：異步記錄，不阻塞主流程

### 敏感信息保護
- [ ] 密碼從不記錄
- [ ] 令牌從不記錄
- [ ] 郵箱地址脫敏（可選）

## 驗收標準
- ✅ 所有認證事件記錄完整
- ✅ 日誌信息準確
- ✅ 敏感信息不洩露
- ✅ 異步記錄不影響性能
- ✅ 日誌查詢功能可用
- ✅ 單元測試 > 80%

## 估計工作量
2-3 小時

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
