# 任務 LOGGING：實作稽核日誌記錄

**目標**：O01 認證基礎設施實作
**狀態**：進行中（核心功能完成，敏感資料與非阻塞驗收待補）
**優先級**：P0
**依賴**：Objective O01 ✅

---

## 任務描述

將所有認證相關事件記錄至結構化稽核日誌，提供安全的明細遮罩與查詢能力，
同時避免日誌寫入拖慢主要認證流程。

---

## 工作詳情

## 任務範圍

### 日誌事件類型

- [x] `login_success` — 成功登入
- [x] `login_failed` — 登入失敗
- [x] `login_locked` — 帳號鎖定
- [x] `login_unlocked` — 帳號解鎖
- [x] `password_changed` — 密碼變更
- [x] `password_reset_requested` — 密碼重設請求
- [x] `logout` — 登出
- [x] `token_refresh` — Token 更新

### 日誌資訊

- [x] `timestamp` — 事件時間
- [x] `action` — 事件類型
- [x] `user_id` — 使用者 ID
- [x] `target_user_id` — 被操作使用者（如適用）
- [x] `ip_address` — IP 位址
- [x] `user_agent` — User-Agent
- [x] `status` — success/failure
- [x] `details` — 額外資訊（JSON）

### 日誌記錄實作

- [x] `src/backend/app/services/audit_service.py`
- [x] `log_event(action, user_id, ...)` 記錄事件
- [x] 在認證相關操作後呼叫
- [ ] 非阻塞記錄，不影響主要 request 流程

### 敏感資訊保護

- [ ] 密碼在任何大小寫、命名形式及巢狀結構下皆不得記錄
- [ ] Token／Authorization 在任何大小寫、命名形式及巢狀結構下皆不得記錄
- [ ] Email 位址遮罩（可選；本版本尚未實作）

## 驗收標準

- [x] 所有指定認證事件皆已接入稽核記錄
- [x] 日誌欄位與事件內容可持久化並正確查詢
- [ ] 敏感資訊不洩漏；目前 sanitizer 僅處理固定、區分大小寫的頂層 key
- [ ] 日誌記錄不影響主要流程；目前 `log_event` 仍在 request transaction 中
      執行 `await db.flush()`
- [x] `list_events` 支援 action、user、limit 與 offset 查詢
- [x] Audit service/model 測試 coverage > 80%（2026-07-31：88%）

## 估計工作量

2-3 小時

---

## 進度追蹤

**開始日期**：2026-07-30
**預計完成**：待敏感資料遞迴遮罩及非阻塞寫入完成後確認
**實際完成**：待定

**簽核狀態**：核心事件、查詢與 coverage 已驗證；安全及效能條件未完成

---

## 相關工件

- 目標：`.devflow/objective/o01-authentication-setup.md`
- Interview：`.devflow/interview/g01-authentication-access-management.md`
- 技術參考：`.devflow/context/stack.md`、`.devflow/context/conventions.md`
- 實作證據：`.devflow/evidence/o01/e06-audit-logging.md`

---

## 備註

- 2026-07-31 執行 audit unit/integration tests：4 passed。
- 2026-07-31 針對 `audit_service` 與 `audit_log` 執行 coverage：88%。
- `AuditAction` 已包含 8 種指定事件，auth/admin flows 也已呼叫 `log_event`。
- `sanitize_details` 目前只移除固定、區分大小寫的頂層敏感 key，以及值以
  `Bearer ` 開頭的頂層字串；需補上大小寫正規化與巢狀資料遞迴清理。
- `schedule_audit_log` helper 已存在，但目前主要 auth flows 仍直接
  `await log_event`，因此尚未符合非阻塞驗收條件。
