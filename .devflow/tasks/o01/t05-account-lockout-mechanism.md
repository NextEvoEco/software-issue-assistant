# 任務 MECHANISM：實現帳號鎖定機制

**目標**：O01 認證基礎設施實現  
**狀態**：待規劃  
**優先級**：P0  
**依賴**：Objective O01 ✅

---

## 任務描述

實現登入失敗限制和帳號自動鎖定

---

## 工作詳情

## 任務範圍

### 失敗追蹤
- [ ] 追蹤每個帳號的登入失敗次數
- [ ] 失敗時在稽審日誌中記錄
- [ ] 時間窗口：15 分鐘內

### 自動鎖定
- [ ] 5 次失敗後鎖定帳號
- [ ] 在 users 表中設置 locked=true、locked_until=當前+15分
- [ ] 鎖定期間拒絕所有登入嘗試
- [ ] 返回友好的錯誤消息（「帳號已鎖定，請於 X 分鐘後重試」）

### 自動解鎖
- [ ] 15 分鐘後自動解鎖
- [ ] 方案 1：查詢時檢查 locked_until 是否過期
- [ ] 方案 2：定時任務（可選）

### 管理員手動解鎖
- [ ] API 端點：PATCH /api/admin/users/{id}/lock
- [ ] 接受 locked: boolean
- [ ] 立即生效

### 密碼正確時重置計數器
- [ ] 登入成功時，重置失敗計數為 0

## 驗收標準
- ✅ 失敗計數正確追蹤
- ✅ 5 次失敗後自動鎖定
- ✅ 鎖定期間無法登入
- ✅ 15 分鐘後自動解鎖
- ✅ 手動解鎖正常工作
- ✅ 稽審日誌記錄完整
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
