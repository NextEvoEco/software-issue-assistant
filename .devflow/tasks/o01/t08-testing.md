# 任務 TESTING：編寫單元與整合測試

**目標**：O01 認證基礎設施實作
**狀態**：進行中（測試案例完成，coverage 與穩定效能待改善）
**優先級**：P0
**依賴**：Objective O01 ✅

---

## 任務描述

建立認證功能的完整自動化測試套件，涵蓋密碼、JWT、帳號鎖定、audit、
rate limit、configuration 與 auth API flows。

---

## 工作詳情

## 任務範圍

### 單元測試（`src/backend/tests/unit/`）

#### 密碼測試

- [x] 密碼 hash
- [x] 密碼驗證
- [x] 密碼複雜度檢查
- [x] 密碼重複使用檢查

#### JWT 測試

- [x] Access token 產生
- [x] Token 驗證與 claims
- [x] 過期 token 拒絕
- [x] 無效 token 拒絕

#### 帳號鎖定測試

- [x] 登入失敗計數與鎖定欄位
- [x] 五次失敗後自動鎖定
- [x] 鎖定到期後自動解鎖
- [x] 管理員手動鎖定／解鎖

#### 其他安全測試

- [x] Audit actions 與敏感欄位基本清理
- [x] Rate-limit parsing 與 threshold
- [x] Authentication settings defaults

### 整合測試（`src/backend/tests/integration/`）

#### Login 流程

- [x] 成功登入
- [x] 錯誤密碼
- [x] 不存在的使用者
- [x] 鎖定帳號
- [x] 停用帳號與鎖定到期

#### Token 管理

- [x] Refresh token
- [x] Logout 與 token revoke
- [x] 存取受保護資源
- [x] 無效／過期 token 拒絕

#### 密碼與管理操作

- [x] 變更密碼
- [x] 弱密碼拒絕
- [x] Password reset request
- [x] 管理員角色限制與 lock/unlock

### 測試工具

- [x] 使用 pytest
- [x] 使用 pytest-asyncio 測試 async code
- [x] 使用 isolated in-memory SQLite 與 dependency overrides
- [x] 以 fixtures 建立 users、roles、database session 與 API client

### Coverage 要求

- [ ] Overall coverage > 80%（2026-07-31：78%）
- [x] 核心 `app/core/security.py` coverage > 90%（2026-07-31：97%）

## 驗收標準

- [x] 至少 50 個測試案例（目前 50）
- [ ] Overall coverage > 80%（目前 78%）
- [ ] 所有測試可穩定通過；2026-07-31 首次執行有一筆 bcrypt performance
      failure，重跑後 50 passed
- [ ] 同一次完整驗證執行時間 < 30 秒；coverage run 為 39.57 秒，
      普通 run 曾為 26.79 秒但包含一筆 failure
- [x] 測試依 unit/integration 分類，具清楚名稱、fixtures 與 docstrings

## 估計工作量

3-5 小時

---

## 進度追蹤

**開始日期**：2026-07-30
**預計完成**：待 coverage、performance threshold 與測試穩定性改善後確認
**實際完成**：待定

**簽核狀態**：案例範圍已完成；coverage 與穩定效能驗收未通過

---

## 相關工件

- 目標：`.devflow/objective/o01-authentication-setup.md`
- Interview：`.devflow/interview/g01-authentication-access-management.md`
- 技術參考：`.devflow/context/stack.md`、`.devflow/context/conventions.md`
- 實作證據：`.devflow/evidence/o01/e08-testing.md`

---

## 備註

- 2026-07-31 第一次執行 `python -m pytest -q`：49 passed、1 failed，
  26.79 秒；bcrypt hash 約 558ms，超過測試門檻 500ms。
- 2026-07-31 執行
  `python -m pytest -q --cov=app --cov-report=term`：50 passed、overall 78%、
  `security.py` 97%，39.57 秒。
- 原 evidence 的 50 passed／約 78% coverage 與目前結果一致，但將 task
  標為 completed 不符合原訂 overall >80% 驗收標準。
- 後續需補 `auth_service`、app lifespan、admin/error branches 等 coverage，
  並將 bcrypt performance 測試改為較不受執行環境抖動影響的驗證方式。
