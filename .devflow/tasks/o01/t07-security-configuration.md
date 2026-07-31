# 任務 CONFIGURATION：實作安全設定

**目標**：O01 認證基礎設施實作
**狀態**：進行中（核心設定完成，production cookie 與整合驗收待補）
**優先級**：P0
**依賴**：Objective O01 ✅

---

## 任務描述

設定 CORS、CSRF cookie 防護、rate limiting、security headers、HTTPS 與敏感
environment validation，建立可由環境調整且具安全預設的認證邊界。

---

## 工作詳情

## 任務範圍

### CORS 設定

- [x] 在 FastAPI 設定 `CORSMiddleware`
- [x] 允許來源由 `CORS_ORIGINS` 環境變數設定；預設包含本機 frontend
- [x] 允許 `GET`、`POST`、`PATCH`、`DELETE` 與 preflight `OPTIONS`
- [x] 允許 `Authorization`、`Content-Type`
- [x] 允許 credentials（供 refresh cookie 使用）

### CSRF Cookie 防護

- [x] refresh cookie 使用 `SameSite=Strict`
- [ ] Production 強制 refresh cookie 使用 `Secure`
- [x] refresh cookie 使用 `HttpOnly`

### Rate Limiting

- [x] Login endpoint：5 次／15 分鐘
- [x] Password reset endpoint：3 次／小時
- [x] General API：100 次／分鐘（可選；已有設定值，本版本未套用）
- [x] 使用自訂 in-memory rate limiter

### Security Headers

- [x] `X-Content-Type-Options: nosniff`
- [x] `X-Frame-Options: DENY`
- [x] `X-XSS-Protection: 1; mode=block`
- [x] `Strict-Transport-Security`（啟用 `FORCE_HTTPS` 時）
- [x] `Referrer-Policy: no-referrer`

### HTTPS 與環境設定

- [x] 可透過 `FORCE_HTTPS` 強制 HTTPS，development 可停用
- [x] JWT secret 至少 32 字元
- [x] 非 development 環境拒絕 `change-me`／`dev-only` JWT secret
- [x] 使用 Pydantic Settings 驗證環境變數

## 驗收標準

- [x] CORS middleware、允許來源、方法、headers 與 credentials 已設定
- [ ] Refresh cookie 在所有 production 設定下皆保證 `Secure`；目前仍依
      `COOKIE_SECURE` 值決定
- [x] Login/reset rate-limit dependency 與 limiter threshold 已實作
- [x] Security headers、optional HTTPS redirect 與 HSTS 已實作
- [ ] Integration tests 完整驗證 CORS preflight、HTTPS redirect、HSTS、
      production weak-secret rejection、login/reset endpoint rate limits

## 估計工作量

3-5 小時

---

## 進度追蹤

**開始日期**：2026-07-30
**預計完成**：待 production cookie enforcement 與完整 integration tests 後確認
**實際完成**：待定

**簽核狀態**：核心安全設定已驗證；production invariant 與整合覆蓋未完成

---

## 相關工件

- 目標：`.devflow/objective/o01-authentication-setup.md`
- Interview：`.devflow/interview/g01-authentication-access-management.md`
- 技術參考：`.devflow/context/stack.md`、`.devflow/context/conventions.md`
- 實作證據：`.devflow/evidence/o01/e07-security-configuration.md`

---

## 備註

- 2026-07-31 執行 rate limit、config、cookie 與 security-header targeted tests：
  6 passed。
- `configure_security` 已掛載 CORS、security headers 與 optional HTTPS redirect。
- Login 與 password reset endpoints 已分別套用 `5/15minutes`、`3/hour`。
- `general_rate_limit` 目前僅存在設定值；因原任務標示為 optional，不視為阻擋。
- `cookie_secure` 預設為 false 且 production 沒有強制驗證，因此尚不能宣稱
  production refresh cookie 一定安全。
- 現有 integration test 僅直接檢查 `X-Content-Type-Options` 與
  `X-Frame-Options`；其餘安全邊界仍需補測。
