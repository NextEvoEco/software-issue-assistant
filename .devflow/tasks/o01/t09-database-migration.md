# 任務 MIGRATION：資料庫遷移與初始化

**目標**：O01 認證基礎設施實作
**狀態**：進行中（migration 主流程完成，SQLite FK enforcement 待補）
**優先級**：P0
**依賴**：Objective O01 ✅

---

## 任務描述

建立認證相關資料表、indexes、foreign keys、seed data 與可逆的 Alembic
migration，使本機及後續環境能以一致方式建立資料庫。

---

## 工作詳情

## 任務範圍

### 資料表建立

- [x] `users` — 使用者資訊
- [x] `roles` — 角色定義
- [x] `user_roles` — 使用者角色關聯
- [x] `permissions` — 權限定義
- [x] `role_permissions` — 角色權限關聯
- [x] `audit_log` — 稽核日誌
- [x] `token_blacklist` — Token 撤銷清單
- [x] `password_reset_tokens` — 一次性密碼重設 token

### Alembic Migration

- [x] 初始化 Alembic 設定
- [x] 建立 `001_init_auth_tables.py`
- [x] `upgrade()` 包含完整 tables、indexes、foreign keys 與 seed data
- [x] `downgrade()` 可移除本 migration 建立的所有業務 tables

### 初始資料

- [x] 建立預設 roles：`admin`、`user`、`viewer`
- [x] 建立 5 個預設 permissions
- [x] 建立預設 role-permission mappings
- [x] 測試管理員帳號（可選；由 local app seed 提供，不放入 migration）

### 本機開發

- [ ] 應用啟動時自動執行 Alembic（本版本未採用）
- [x] 可手動執行 `alembic upgrade head`

## 驗收標準

- [x] `upgrade head` 成功建立全部 8 個 auth tables
- [x] `upgrade → downgrade base → upgrade` 可重複執行
- [x] 11 個非 SQLite internal indexes 成功建立
- [ ] SQLite foreign-key constraints 實際生效；目前 `PRAGMA foreign_keys=0`，
      無效 `user_roles` reference 仍可插入
- [x] 3 個 roles、5 個 permissions 與 role mappings 成功 seed
- [ ] 自動化 migration regression test；目前只有 evidence 與本次手動驗證

## 估計工作量

3-4 小時

---

## 進度追蹤

**開始日期**：2026-07-30
**預計完成**：待 SQLite FK enforcement 與 migration regression test 後確認
**實際完成**：待定

**簽核狀態**：upgrade/downgrade/schema/seed 已驗證；FK runtime enforcement 未完成

---

## 相關工件

- 目標：`.devflow/objective/o01-authentication-setup.md`
- Interview：`.devflow/interview/g01-authentication-access-management.md`
- 技術參考：`.devflow/context/stack.md`、`.devflow/context/conventions.md`
- 實作證據：`.devflow/evidence/o01/e09-database-migration.md`

---

## 備註

- 2026-07-31 使用獨立 SQLite database 執行
  `upgrade → inspect → downgrade → inspect → upgrade`，三個 Alembic 操作皆成功。
- Upgrade 後存在 `users`、`roles`、`user_roles`、`permissions`、
  `role_permissions`、`audit_log`、`token_blacklist`、
  `password_reset_tokens`。
- Seed 驗證：roles 為 admin/user/viewer；permissions 共 5 個。
- Schema 可查到 `user_roles` 的 2 個 FK definitions，但 SQLite connection
  未啟用 foreign-key enforcement；實際 invalid reference insert 被接受。
- App lifespan 目前仍使用 SQLAlchemy `create_all` 作為本機 safety net，
  並未自動呼叫 Alembic；手動 migration 路徑可正常使用。
