---
meta:
  type: objective
  id: "o02-saas-organization-onboarding"
  title: "SaaS Organization Onboarding"
  track: "requirement"
  status: "draft"
  author: human user
  generate: AI Model
  owner_role: "product-manager"
  source: "intent"
  created: "2026-08-13"
  updated: "2026-08-13"
refs:
  goal: "docs/formulation/goals/g02-saas-organization-onboarding.md"
  intent: "docs/formulation/intents/i02-saas-organization-onboarding.md"
  interview: "docs/workflow/interviews/i02-o02-saas-organization-onboarding.md"
  primary: "docs/formulation/intents/i02-saas-organization-onboarding.md"
  related:
    - "docs/design/README.md"
    - "docs/design/user_management.html"
    - "docs/engineering/stack.md"
relations:
  supersedes: []
  superseded_by: null
---

# Objective: SaaS Organization Onboarding

---

## 1. Goal

建立試用 SaaS 平台的組織上線能力。使用者可以申請建立組織，系統同時建立該組織的第一位使用者並指派其為 admin。Admin 可邀請其他使用者加入組織，且組織支援 product 邊界以實現後續的文件、RAG 和授權功能。此目標為多租戶試用平台提供最小化但完整的上線流程。

---

## 2. Background

此目標源自於用戶對試用 SaaS 平台多租戶功能的需求。平台不只是單一帳號工具，而需要以組織作為業務邊界，支援 admin 管理團隊成員和產品。此目標聚焦於組織申請、第一位 admin 建立、成員管理和產品範圍，並為後續的授權、RAG 和計費功能奠定基礎。

相關意圖檔案已定義組織申請、admin 角色、成員邀請和產品建立的初步邊界。此訪談澄清了使用者組織綁定、成員配額計算和註冊流程的關鍵決定。

---

## 3. Scope

### In Scope

* 組織申請流程，允許新建組織
* 組織建立時同時建立第一位使用者並指派為 admin
* 單一 admin 強制執行（每個組織最多一個 admin 帳號）
* Admin 可邀請成員加入組織（最多 3 名成員）
* 成員邀請流程：admin 建立帳號，成員透過電子郵件連結設定密碼
* 成員計數限制：僅計算 `status = active` 的使用者，待確認使用者不計入上限
* 待確認狀態（例如 `pending_registration`），用於尚未完成密碼設定的使用者
* 註冊電子郵件和 URL：支援有效期限，admin 可重新寄送，重新寄送時舊 URL 標註失效
* 組織層級的產品邊界：product 必須屬於某個組織
* Admin 專屬的產品建立功能
* Email 作為全域唯一識別符（跨組織檢查），用戶透過 email 登入確認組織歸屬

### Out of Scope

* 計費、付款方案或使用量限制
* 企業級 RBAC（僅 MVP `admin` 和 `member` 角色）
* 稽核日誌、合規性或 SLA 功能
* 跨組織使用者遷移或合併
* 組織停用、刪除或資料封存的正式生命週期管理
* RAG 索引、檢索或 BYOK 的技術實作細節
* Sign-up 功能（已在設計中標示為 out-of-scope）

---

## 4. Constraints

| Type          | Constraint                                                                                              |
| ------------- | ------------------------------------------------------------------------------------------------------- |
| Business      | 每個組織只能有一個 admin 帳號                                                                           |
| Business      | 每個組織最多允許 3 個 member 帳號（僅計算 active 狀態）                                                 |
| Business      | MVP 角色限制為 `admin` 和 `member`                                                                      |
| Technical     | Email 全域唯一（跨組織），用於登入和身分識別                                                           |
| Technical     | 待確認使用者需定義明確狀態（例如 `pending_registration`），不計入成員配額                              |
| Technical     | 註冊 URL 需要有效期限和版本追蹤機制（重新寄送時舊 URL 失效）                                           |
| Product       | 組織申請不需自動建立第一個 product                                                                     |
| Product       | Product 建立限制為 organization admin                                                                  |
| Design        | 需更新 `docs/design/README.md` 和相關 HTML mockup 以支援組織申請、admin 上線、成員管理、待確認狀態 UI |
| Engineering   | 技術基線（org/product/user scope、auth 架構）已在 `docs/engineering/stack.md` 確認                    |

---

## 5. Success Criteria

> 如何驗證此目標已完成？

* [ ] 組織申請流程實現並可端到端測試
* [ ] 組織建立時自動建立第一位使用者並指派為 admin
* [ ] 資料模型強制執行每個組織只能有一個 admin（透過唯一性約束或業務邏輯檢查）
* [ ] Admin 可邀請使用者，系統建立帳號並發送註冊電子郵件
* [ ] 受邀使用者可透過電子郵件連結設定密碼並完成註冊
* [ ] 成員計數限制在 3 名 active 使用者（待確認使用者不計入）
* [ ] Admin 無法超過 3 名成員上限（如果嘗試第 4 次邀請，系統拒絕）
* [ ] 待確認使用者在設定密碼前狀態不是 `active`
* [ ] 註冊 URL 包含有效期限（可配置），過期後無法使用
* [ ] Admin 可在使用者管理介面重新寄送註冊電子郵件，舊 URL 標註失效
* [ ] Email 登入時確認使用者組織歸屬（每個 email 只屬於一個組織）
* [ ] 產品建立限制為 organization admin（非 member 無法建立產品）
* [ ] 產品必須屬於某個組織（無孤立產品）
* [ ] 組織、使用者、產品之間的資料邊界正確隔離並透過自動化測試驗證

---

## 6. Open Questions

| #   | Question                                         | Owner        | Status   |
| --- | ------------------------------------------------ | ------------ | -------- |
| 1   | 待確認狀態名稱及其具體定義（如 `pending_registration`、`invited` 等）— 建議在規格產生時確定 | AI / Spec    | open     |
| 2   | 待確認使用者在 admin 管理介面中的可見性和操作（如刪除、重新寄送）           | Product / SRS | deferred |
| 3   | 設計檔案的權威性（哪些 `docs/design/` 檔案應為此目標的標準設計來源）        | Design / SRS | deferred |

---

## 7. Confirmation

**Status:** draft

此目標已根據訪談結果填充核心內容，SRS 規格已產生。待審核並確認後，目標可標記為 `confirmed`。

**Recommended next steps:**
1. 審核 SRS（`docs/specs/srs.md`）的需求完整性
2. 確認開放問題的答案，特別是待確認狀態名稱、admin 配額計算、URL 有效期限
3. 設計審核和 UI 設計確認（聯繫設計團隊更新 `docs/design/` 工件）
4. SRS 確認後，執行 `/adc-generate sds o02` 進行系統設計
