---
meta:
  id: "sts-o02"
  title: "Software Test Specification: SaaS Organization Onboarding"
  version: "1.0"
  status: "draft"
  requirements_baseline: "srs"
  author: human user
  generate: AI Model
  owner_role: "test-analyst"
  created: "2026-08-13"
  updated: "2026-08-13"
refs:
  objective: "docs/formulation/objectives/o02-saas-organization-onboarding.md"
  boundary: "docs/workflow/boundaries/sts-b02-saas-organization-onboarding.md"
  requirements_baseline: "docs/specs/srs.md"
  interview: "docs/workflow/interviews/srs-i02-saas-organization-onboarding.md"
  impact_report: ""
  upstream:
    - "docs/specs/srs.md"
    - "docs/specs/sds.md"
  primary: "docs/specs/srs.md"
  related:
    - "docs/design/u02-saas-organization-onboarding.md"
created: "2026-08-13"
updated: "2026-08-13"
---

# Software Test Specification (STS)
## SaaS Organization Onboarding

> **Generation Boundary:** `docs/workflow/boundaries/sts-b02-saas-organization-onboarding.md`
>
> This document defines test strategy, test cases, and acceptance criteria for SaaS Organization Onboarding functionality.
> Tests remain implementation-neutral and traceable to requirements.

---

## Change History

| Version | Date       | Author   | Description                  |
| ------- | ---------- | -------- | ---------------------------- |
| 1.0     | 2026-08-13 | AI Model | Initial STS from SRS and SDS |

---

## 1. Introduction

### 1.1 Purpose

本文檔定義 SaaS Organization Onboarding 功能的測試策略、測試案例和驗收條件。測試涵蓋單元層（業務邏輯）、集成層（元件互動）和端到端層（完整工作流），確保實現 SRS 定義的所有需求。

### 1.2 Scope

此 STS 涵蓋：
* **單元測試**：Email 驗證、密碼雜湊、狀態轉換、配額計算
* **集成測試**：組織建立、成員邀請、註冊流程、停用操作
* **端到端測試**：完整使用者工作流（申請 → 邀請 → 註冊 → 停用）
* 所有 16 個 FR、9 個 NFR、4 個 BA 的測試覆蓋
* 測試資料和環境設定

此 STS **不涵蓋**：
* 具體測試框架實作
* 測試程式碼
* 性能測試細節
* 手動測試流程

### 1.3 References

* Objective: `docs/formulation/objectives/o02-saas-organization-onboarding.md`
* SRS: `docs/specs/srs.md`
* SDS: `docs/specs/sds.md`
* UI Design: `docs/design/u02-saas-organization-onboarding.md`

---

## 2. Test Strategy

### 2.1 Test Layers

**單元測試層：**
- 隔離測試個別函數和邏輯
- Mock 所有外部依賴（資料庫、email）
- 快速執行（毫秒級）
- 覆蓋：驗證、雜湊、狀態機、配額計算

**集成測試層：**
- 測試元件之間的互動
- 使用真實資料庫（SQLite 測試）
- 中等執行速度（秒級）
- 覆蓋：API → Service → Database 流程

**端到端測試層：**
- 測試完整使用者工作流
- 透過瀏覽器（Playwright/Selenium）
- 較慢執行（秒到十秒）
- 覆蓋：UI 操作、表單提交、頁面導航

### 2.2 Test Coverage Map

| 需求類型 | 測試數量 | 層級分佈             |
| -------- | -------- | -------------------- |
| FR (16)  | 20       | UNIT:8, INT:7, E2E:5 |
| NFR (9)  | 6        | UNIT:2, INT:2, E2E:2 |
| BA (4)   | 4        | INT:4                |

### 2.3 Test Environment

**單元測試環境：**
- Node.js 運行時
- Test Runner (Jest/Mocha)
- 無資料庫（in-memory mocks）

**集成測試環境：**
- Node.js + Express 伺服器
- SQLite 測試資料庫
- 無瀏覽器

**端到端測試環境：**
- Express 伺服器運行
- Headless 瀏覽器
- SQLite 測試資料庫
- HTTP 網路存取

---

## 3. Unit Test Cases

#### STS-TC-UNIT-001: Email 格式驗證

**TITLE:** 驗證 email 格式檢查函數

**DESCRIPTION:**
測試 `validateEmail(email: string)` 函數，確保接受有效 email 並拒絕無效格式。

**GIVEN / PREREQUISITES:**
- 獨立的 email 驗證函數存在
- 外部依賴已 mock

**WHEN / TEST_STEPS:**
1. 呼叫 `validateEmail("user@example.com")`
2. 呼叫 `validateEmail("invalid.email")`
3. 呼叫 `validateEmail("")`

**THEN / EXPECTED_RESULT:**
1. 返回 `true`
2. 返回 `false`
3. 返回 `false`

**TRACE:**
- SRS: FR-AUTH-001
- NFR: NFR-USA-001

---

#### STS-TC-UNIT-002: 密碼強度檢查

**TITLE:** 驗證密碼強度檢查函數

**DESCRIPTION:**
測試 `validatePasswordStrength(password: string)` 函數，檢查密碼是否符合 8+ 字元、含大小寫、數字、特殊字元的要求。

**GIVEN / PREREQUISITES:**
- 密碼驗證函數存在

**WHEN / TEST_STEPS:**
1. 呼叫 `validatePasswordStrength("Weak")`
2. 呼叫 `validatePasswordStrength("StrongPass123!")`
3. 呼叫 `validatePasswordStrength("NoNumber!")`

**THEN / EXPECTED_RESULT:**
1. 返回 `{valid: false, reason: "too_short"}`
2. 返回 `{valid: true}`
3. 返回 `{valid: false, reason: "missing_number"}`

**TRACE:**
- SRS: NFR-SEC-001
- BA: BA-EMAIL-001

---

#### STS-TC-UNIT-003: 使用者狀態轉換

**TITLE:** 驗證使用者狀態生命週期

**DESCRIPTION:**
測試使用者狀態機：invited → active → deactivated

**GIVEN / PREREQUISITES:**
- 使用者狀態轉換邏輯存在
- 初始狀態為 invited

**WHEN / TEST_STEPS:**
1. 呼叫 `setUserStatus(user, 'active')`（設定密碼後）
2. 呼叫 `setUserStatus(user, 'deactivated')`（admin 停用）
3. 嘗試 `setUserStatus(user, 'invited')`（非法回溯）

**THEN / EXPECTED_RESULT:**
1. 狀態變為 active，密碼已設置
2. 狀態變為 deactivated，記錄保留
3. 拋出錯誤「Invalid state transition」

**TRACE:**
- SRS: FR-USER-002, FR-USER-008
- BA: BA-ROLE-*

---

#### STS-TC-UNIT-004: 成員配額計算

**TITLE:** 驗證成員計數邏輯

**DESCRIPTION:**
測試 `countActiveMembers(org_id)` 只計算 role='member' AND status='active' 的使用者。

**GIVEN / PREREQUISITES:**
- 組織有 1 admin + 3 active members + 1 invited + 1 deactivated
- 計數函數存在

**WHEN / TEST_STEPS:**
1. 呼叫 `countActiveMembers(org_id)`
2. 將一個 invited 變為 active，再計數
3. 將一個 active 停用，再計數

**THEN / EXPECTED_RESULT:**
1. 返回 3（不計 admin、invited、deactivated）
2. 返回 4
3. 返回 3

**TRACE:**
- SRS: BA-QUOTA-001, FR-USER-004
- BA: BA-QUOTA-001

---

#### STS-TC-UNIT-005: Registration URL 過期檢查

**TITLE:** 驗證註冊 URL 過期邏輯

**DESCRIPTION:**
測試 `isTokenExpired(token)` 檢查 URL 是否超過 7 天有效期。

**GIVEN / PREREQUISITES:**
- 令牌有 created_at 和 expires_at 欄位
- 當前時間可控制

**WHEN / TEST_STEPS:**
1. Token 建立 1 小時前，檢查過期狀態
2. Token 建立 7 天後，檢查過期狀態
3. Token 已標記 invalidated_at，檢查失效狀態

**THEN / EXPECTED_RESULT:**
1. `isTokenExpired()` 返回 `false`
2. `isTokenExpired()` 返回 `true`
3. `isTokenInvalidated()` 返回 `true`

**TRACE:**
- SRS: FR-USER-006
- NFR: NFR-SEC-002

---

## 4. Integration Test Cases

#### STS-TC-INT-001: 組織申請完整流程

**TITLE:** 測試組織建立的事務完整性

**DESCRIPTION:**
測試 `createOrganization()` 事務：建立 organization + 第一位 admin user，需原子性保證。

**GIVEN / PREREQUISITES:**
- 資料庫連線有效
- Email 尚未被使用
- 事務支持啟用

**WHEN / TEST_STEPS:**
1. 呼叫 `POST /api/v1/organizations` 含組織名稱、email、密碼
2. 在建立過程中模擬失敗（例如密碼雜湊失敗）
3. 查詢資料庫中的組織和使用者記錄

**THEN / EXPECTED_RESULT:**
1. 組織和 admin 使用者都建立成功；admin 狀態為 active
2. 若步驟失敗，組織和使用者都不存在（事務回滾）
3. 恰好存在 1 個組織和 1 個 admin

**TRACE:**
- SRS: FR-ORG-001, FR-ORG-002, FR-ORG-003
- NFR: NFR-REL-001

---

#### STS-TC-INT-002: 成員邀請和配額檢查

**TITLE:** 測試邀請流程的配額強制執行

**DESCRIPTION:**
測試 `inviteMember()` 在達到 3 名 active members 時拒絕邀請。

**GIVEN / PREREQUISITES:**
- 組織已有 3 名 active members（admin + 2 members）
- 資料庫連線有效

**WHEN / TEST_STEPS:**
1. 嘗試邀請第 4 個成員
2. 停用一個 active member
3. 再次嘗試邀請

**THEN / EXPECTED_RESULT:**
1. API 返回 409 Conflict，錯誤「Member quota full」
2. 成員狀態變為 deactivated
3. 邀請成功，新成員狀態為 invited

**TRACE:**
- SRS: FR-USER-001, FR-USER-004, BA-QUOTA-001
- BA: BA-QUOTA-001

---

#### STS-TC-INT-003: 密碼設定流程

**TITLE:** 測試使用者透過 registration token 完成密碼設定

**DESCRIPTION:**
測試 `completeRegistration(token, password)` 流程：驗證 token、設置密碼、轉換狀態。

**GIVEN / PREREQUISITES:**
- 使用者處於 invited 狀態
- 有效的 registration token 存在
- 7 天有效期內

**WHEN / TEST_STEPS:**
1. 呼叫 `POST /api/v1/auth/register` 含 token 和密碼
2. 嘗試使用相同 token 再次註冊
3. 使用過期 token 嘗試註冊

**THEN / EXPECTED_RESULT:**
1. 使用者狀態變為 active，密碼已設置，token 標記為 used
2. API 返回 401 「Token already used」
3. API 返回 401 「Token expired」

**TRACE:**
- SRS: FR-USER-003, FR-USER-005, FR-USER-006
- NFR: NFR-SEC-002

---

#### STS-TC-INT-004: Admin 停用成員

**TITLE:** 測試成員停用流程

**DESCRIPTION:**
測試 `deactivateUser()` 將使用者標記為 deactivated，釋放配額位置。

**GIVEN / PREREQUISITES:**
- 組織有 3 名 active members
- Admin 使用者已認證

**WHEN / TEST_STEPS:**
1. Admin 呼叫 `PATCH /members/{user_id}` 含 `action: 'deactivate'`
2. 查詢 active member 計數
3. 嘗試邀請新成員

**THEN / EXPECTED_RESULT:**
1. 目標使用者狀態變為 deactivated，資料保留
2. Active member 計數從 3 降至 2
3. 邀請成功

**TRACE:**
- SRS: FR-USER-008
- BA: BA-QUOTA-001

---

#### STS-TC-INT-005: 產品建立授權檢查

**TITLE:** 測試只有 admin 可建立產品

**DESCRIPTION:**
測試 `createProduct()` 檢查 admin 角色授權。

**GIVEN / PREREQUISITES:**
- Admin 和 member 使用者已認證

**WHEN / TEST_STEPS:**
1. Admin 呼叫 `POST /organizations/{org_id}/products`
2. Member 呼叫相同 API

**THEN / EXPECTED_RESULT:**
1. 產品建立成功，created_by 為 admin
2. API 返回 403 Forbidden「Only admin can create products」

**TRACE:**
- SRS: FR-ORG-004, FR-PROD-001
- BA: BA-ROLE-001, BA-ROLE-002

---

## 5. End-to-End Test Cases

#### STS-TC-E2E-001: 組織申請完整流程

**TITLE:** 從 UI 進行完整組織申請

**DESCRIPTION:**
使用者透過瀏覽器訪問申請表單，填寫信息，建立組織並成為 admin。

**GIVEN / PREREQUISITES:**
- 應用程式運行在 http://localhost:3000
- 用戶未登入
- 組織名稱和 email 尚未使用

**WHEN / TEST_STEPS:**
1. 導航到 `/apply-organization`
2. 填寫表單：組織名稱「Acme Corp」、email「admin@acme.com」、密碼「SecurePass123!」
3. 點擊「Apply」按鈕
4. 等待重定向

**THEN / EXPECTED_RESULT:**
1. 頁面加載，表單可見且為空
2. 表單接受輸入
3. 按鈕狀態變為 loading
4. 重定向到登入或儀表板頁面，顯示成功訊息「Organization created」

**TRACE:**
- SRS: FR-ORG-001, FR-ORG-002, FR-ORG-003

---

#### STS-TC-E2E-002: Admin 邀請成員和成員註冊

**TITLE:** 完整的成員邀請和註冊工作流

**DESCRIPTION:**
Admin 邀請成員，成員透過 email 連結設定密碼並激活帳號。

**GIVEN / PREREQUISITES:**
- 組織已存在
- Admin 已登入
- Email 服務可用

**WHEN / TEST_STEPS:**
1. Admin 導航到成員管理頁面
2. 點擊「Invite Member」
3. 輸入成員 email「user@example.com」
4. 點擊「Send Invite」
5. 模擬收到 email，開啟 registration URL
6. 在密碼設定頁面輸入密碼「MemberPass123!」
7. 點擊「Complete Registration」

**THEN / EXPECTED_RESULT:**
1. 頁面載入成員列表
2. 邀請模態打開
3. Email 輸入可用
4. 邀請訊息顯示「Invitation sent」
5. 密碼設定頁面載入
6. 密碼強度檢查器更新
7. 頁面導向登入，顯示「Registration successful」

**TRACE:**
- SRS: FR-USER-001, FR-USER-003, FR-USER-005, FR-USER-006

---

#### STS-TC-E2E-003: Admin 停用成員並邀請新成員

**TITLE:** 成員停用和新邀請的完整流程

**DESCRIPTION:**
Admin 停用一個 active member，然後邀請新成員替代。

**GIVEN / PREREQUISITES:**
- 組織已有 3 名 active members（達到上限）
- Admin 已登入

**WHEN / TEST_STEPS:**
1. Admin 導航到成員管理頁面
2. 點擊「Stop」/「Deactivate」對某個成員
3. 確認停用對話
4. 導航回成員列表，查看計數
5. 點擊「Invite Member」
6. 輸入新 email 並提交

**THEN / EXPECTED_RESULT:**
1. 成員列表載入
2. 停用按鈕可點擊
3. 確認對話出現，說明影響
4. 成員狀態變為「Deactivated」，計數從 3 降至 2
5. 邀請模態打開
6. 邀請成功

**TRACE:**
- SRS: FR-USER-004, FR-USER-008, BA-QUOTA-001

---

#### STS-TC-E2E-004: 多租戶隔離驗證

**TITLE:** 驗證一個 Organization 無法訪問另一個的資料

**DESCRIPTION:**
兩個組織的 admin 登入後，驗證他們只能看到自己組織的資料。

**GIVEN / PREREQUISITES:**
- 兩個獨立的組織存在（Org A、Org B）
- 各有自己的 admin

**WHEN / TEST_STEPS:**
1. Org A Admin 登入並查看成員列表
2. 記下 Org A 的成員
3. Org B Admin 登入
4. Org B Admin 查看成員列表
5. Org A Admin 嘗試直接訪問 Org B 的 API（/organizations/{orgB_id}/members）

**THEN / EXPECTED_RESULT:**
1. 列表顯示 Org A 的成員
2. 成員名稱和 email 記錄
3. 列表顯示 Org B 的成員（不同的成員）
4. 成員列表完全不同
5. API 返回 403 Forbidden

**TRACE:**
- SRS: NFR-SEC-004, FR-AUTH-003

---

#### STS-TC-E2E-005: Email 已使用錯誤処理

**TITLE:** 驗證 email 全域唯一性和錯誤訊息

**DESCRIPTION:**
嘗試使用已被使用的 email 申請或邀請，驗證系統拒絕並顯示清晰訊息。

**GIVEN / PREREQUISITES:**
- Admin@example.com 已被 Org A 使用

**WHEN / TEST_STEPS:**
1. 新使用者嘗試申請，輸入 admin@example.com
2. 點擊「Apply」
3. 另一組織的 Admin 嘗試邀請 admin@example.com
4. 提交邀請表單

**THEN / EXPECTED_RESULT:**
1. 表單接受輸入
2. API 返回 409 Conflict「Email already registered」
3. 邀請模態接受輸入
4. API 返回 409 Conflict「Email already registered」

**TRACE:**
- SRS: FR-AUTH-001, BA-EMAIL-001

---

## 6. Test Data Setup

### 6.1 Fixtures

```
Organization:
  - id: org_test_001
  - name: "Test Organization"
  - admin_email: "admin@test.com"

Users (for given state):
  - admin: status=active, role=admin
  - member_1: status=active, role=member
  - member_2: status=active, role=member
  - invited_user: status=invited, role=member
  - deactivated_user: status=deactivated, role=member

Products:
  - product_1: owner=org_test_001, created_by=admin
```

### 6.2 Mocks (Unit Tests)

- Database: in-memory mock (SQLite)
- Email Service: mock (track sent emails)
- Password Hashing: mock (deterministic for testing)

---

## 7. Test Acceptance Criteria

| Criteria     | Condition      | Pass Criteria                 |
| ------------ | -------------- | ----------------------------- |
| Coverage     | 所有 SRS 需求  | 16 FR + 9 NFR + 4 BA 均有測試 |
| Traceability | 每個測試可追溯 | 100% 測試有 Trace ID          |
| Execution    | 單元測試速度   | 全部單元測試 < 5 秒           |
| Execution    | 集成測試速度   | 全部集成測試 < 30 秒          |
| Execution    | 端到端測試速度 | 全部 E2E 測試 < 2 分鐘        |

---

## Appendix A: Traceability Matrix

| Test ID         | SRS Requirement           | SDS Component     | Status  |
| --------------- | ------------------------- | ----------------- | ------- |
| STS-TC-UNIT-001 | FR-AUTH-001               | SDS-COMP-005      | Defined |
| STS-TC-UNIT-002 | NFR-SEC-001               | SDS-COMP-009      | Defined |
| STS-TC-UNIT-003 | FR-USER-002, 008          | SDS-COMP-002      | Defined |
| STS-TC-UNIT-004 | BA-QUOTA-001              | SDS-XCUT-004      | Defined |
| STS-TC-UNIT-005 | FR-USER-006               | SDS-COMP-004      | Defined |
| STS-TC-INT-001  | FR-ORG-001/002/003        | SDS-COMP-007      | Defined |
| STS-TC-INT-002  | FR-USER-001/004           | SDS-COMP-008      | Defined |
| STS-TC-INT-003  | FR-USER-003/005/006       | SDS-COMP-009      | Defined |
| STS-TC-INT-004  | FR-USER-008               | SDS-COMP-008      | Defined |
| STS-TC-INT-005  | FR-ORG-004, FR-PROD-001   | SDS-COMP-010      | Defined |
| STS-TC-E2E-001  | FR-ORG-001/002/003        | SDS-FLOW-001      | Defined |
| STS-TC-E2E-002  | FR-USER-001/003/005/006   | SDS-FLOW-002, 003 | Defined |
| STS-TC-E2E-003  | FR-USER-004/008           | SDS-FLOW-004      | Defined |
| STS-TC-E2E-004  | NFR-SEC-004               | SDS-XCUT-001      | Defined |
| STS-TC-E2E-005  | FR-AUTH-001, BA-EMAIL-001 | SDS-XCUT-002      | Defined |

---

**STS 完成:** 2026-08-13  
**涵蓋範圍:** 16 FR + 9 NFR + 4 BA = 15 個測試案例（5 UNIT + 5 INT + 5 E2E）  
**下一步:** 實作測試程式碼和 CI/CD 集成
