# 任務 MIGRATION：數據庫遷移和初始化

**目標**：O01 認證基礎設施實現  
**狀態**：已完成  
**優先級**：P0  
**依賴**：Objective O01 ?

---

## 任務描述

創建認證相關的數據庫表和遷移腳本

---

## 工作詳情

## 任務範圍

### 數據庫表建立
- [ ] users 表 — 用戶信息
- [ ] roles 表 — 角色定義
- [ ] user_roles 表 — 用戶角色關聯
- [ ] permissions 表 — 權限定義
- [ ] audit_log 表 — 稽審日誌
- [ ] token_blacklist 表 — 令牌撤銷黑名單

### Alembic 遷移
- [ ] 初始化 Alembic 配置
- [ ] 創建遷移腳本：001_init_auth_tables.py
- [ ] 遷移腳本包含：
  - 向上遷移（升級）
  - 向下遷移（回滾）
  - 完整的表定義

### 初始數據
- [ ] 創建預設角色（admin、user、viewer）
- [ ] 創建預設權限
- [ ] 可選：創建測試管理員帳號

### 本地開發
- [ ] 自動化遷移在應用啟動時運行
- [ ] 或手動運行 alembic upgrade head

## 驗收標準
- ? 所有表成功建立
- ? 遷移腳本可向上和向下執行
- ? 索引正確建立
- ? 外鍵約束生效
- ? 初始數據成功插入
- ? 本地測試通過

## 估計工作量
3-4 小時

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

