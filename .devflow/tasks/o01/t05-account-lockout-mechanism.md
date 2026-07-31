# 任務 MECHANISM：實現帳號鎖定機制

**目標**：O01 認證基礎設施實現  
**狀態**：進行中（主要功能完成，失敗計數時間窗口待補）
**優先級**：P0  
**依賴**：Objective O01 ✅

---

## 任務描述

實現登入失敗限制和帳號自動鎖定

---

## 工作詳情

## 任務範圍

### 失敗追蹤
- [x] 追蹤每個帳號的登入失敗次數
- [x] 失敗時在稽審日誌中記錄
- [ ] 時間窗口：15 分鐘內

### 自動鎖定
- [x] 5 次失敗後鎖定帳號
- [x] 在 users 表中設置 locked=true、locked_until=當前+15分
- [x] 鎖定期間拒絕所有登入嘗試
- [x] 返回友好的錯誤消息（「帳號已鎖定，請於 X 分鐘後重試」）

### 自動解鎖
- [x] 15 分鐘後自動解鎖
- [x] 方案 1：查詢時檢查 locked_until 是否過期
- [x] 方案 2：定時任務（可選；本版本不需要）

### 管理員手動解鎖
- [x] API 端點：PATCH /api/admin/users/{id}/lock
- [x] 接受 locked: boolean
- [x] 立即生效

### 密碼正確時重置計數器
- [x] 登入成功時，重置失敗計數為 0

## 驗收標準
- [ ] 失敗計數正確追蹤；尚未實作 15 分鐘 failure window 過期重置
- [x] 5 次失敗後自動鎖定
- [x] 鎖定期間無法登入
- [x] 15 分鐘後自動解鎖
- [x] 手動解鎖正常工作
- [x] 稽審日誌記錄完整
- [ ] 單元測試 > 80%；現有測試通過，但尚無此任務的 coverage 報告

## 估計工作量
2-3 小時

---

## 進度追蹤

**開始日期**：2026-07-30
**預計完成**：待 failure window 與 coverage 驗收後確認
**實際完成**：待定

**簽核狀態**：主要功能已驗證；時間窗口與 coverage 驗收未完成

---

## 相關工件

- 目標：.devflow/objective/o01-authentication-setup.md
- Interview：.devflow/interview/g01-authentication-access-management.md
- 技術參考：.devflow/context/stack.md、.devflow/context/conventions.md

---

## 備註

- 實作證據：`.devflow/evidence/o01/e05-account-lockout-mechanism.md`
- 2026-07-31 執行 lock/unlock 相關 unit 與 integration tests：7 passed。
- `authenticate_user` 目前每次錯誤皆直接累加 `failed_login_attempts`；雖保存
  `last_failed_login_at`，但沒有在距離上次失敗超過 15 分鐘時先重置計數。
- `locked_until` 的 15 分鐘鎖定期限、自動解鎖、管理員 lock/unlock 與成功登入
  歸零均已實作並有測試。
