# 任務 TESTING：編寫單元和集成測試

**目標**：O01 認證基礎設施實現  
**狀態**：已完成  
**優先級**：P0  
**依賴**：Objective O01 ?

---

## 任務描述

編寫認證功能的完整測試套件

---

## 工作詳情

## 任務範圍

### 單元測試（src/backend/tests/unit/）

#### 密碼測試
- [ ] test_hash_password — 密碼雜湊
- [ ] test_verify_password — 密碼驗證
- [ ] test_password_strength — 複雜度檢查
- [ ] test_password_reuse — 重複檢查

#### JWT 測試
- [ ] test_create_access_token — 令牌生成
- [ ] test_verify_token — 令牌驗證
- [ ] test_expired_token — 過期令牌拒絕
- [ ] test_invalid_token — 無效令牌拒絕

#### 帳號鎖定測試
- [ ] test_failed_login_count — 失敗計數
- [ ] test_account_lockout — 自動鎖定
- [ ] test_lockout_unlock — 自動解鎖

### 集成測試（src/backend/tests/integration/）

#### 登入流程
- [ ] test_login_success — 成功登入
- [ ] test_login_wrong_password — 錯誤密碼
- [ ] test_login_nonexistent_user — 非存在用戶
- [ ] test_login_locked_account — 鎖定帳號

#### 令牌管理
- [ ] test_refresh_token — 刷新令牌
- [ ] test_logout — 登出
- [ ] test_access_protected_resource — 訪問受保護資源

#### 密碼操作
- [ ] test_change_password — 變更密碼
- [ ] test_reset_password — 重置密碼

### 測試工具
- [ ] 使用 pytest 框架
- [ ] 使用 pytest-asyncio 測試異步代碼
- [ ] Mock 數據庫和外部服務
- [ ] Fixture 設置測試數據

### 覆蓋率要求
- [ ] 總體覆蓋率 > 80%
- [ ] 核心安全函數覆蓋率 > 90%

## 驗收標準
- ? 50+ 個測試用例
- ? 覆蓋率 > 80%
- ? 所有測試通過
- ? 測試執行時間 < 30 秒
- ? 測試文檔清晰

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

