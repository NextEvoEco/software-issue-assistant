---
meta:
  type: interview
  id: "i02-o02-saas-organization-onboarding"
  title: "Interview: SaaS Organization Onboarding Objective"
  category: "objective"
  target: "objective"
  track: "requirement"
  status: "clarified"
  source: "intent"
  author: human user
  generate: AI Model
  created: "2026-08-13"
  updated: "2026-08-13"
  owner_role: "product-manager"
refs:
  target: "docs/formulation/objectives/o02-saas-organization-onboarding.md"
  primary: "docs/formulation/intents/i02-saas-organization-onboarding.md"
  related:
    - "docs/formulation/goals/g02-saas-organization-onboarding.md"
    - "docs/design/README.md"
    - "docs/design/user_management.html"
    - "docs/engineering/stack.md"
relations:
  supersedes: []
  superseded_by: null
---

# Interview: SaaS Organization Onboarding Objective

---

## 1. Goal Of This Interview

此訪談的目的是澄清 SaaS 組織上線目標的邊界、制約和成功準則，使其準備進行規格產生。

---

## 2. Context

此訪談基於意圖工件 `i02-saas-organization-onboarding`（草稿狀態）和目標工件 `g02-saas-organization-onboarding`（草稿狀態）。意圖已定義組織申請、第一位 admin 建立、成員管理和產品建立的基本邊界。

---

## 3. Questions And Answers

### Q1: 跨組織使用者成員資格

**Question:** 一個使用者是否可以屬於多個組織？

**Reason:** 此決定影響驗證架構、資料隔離和使用者識別方式。

**Answer:** 不可以。單一使用者只能屬於一個組織。因此 email 必須作為全域唯一識別符（跨所有組織檢查）。使用者透過 email 登入時即可確認其組織歸屬。

**Answered by:** user

**Status:** answered

---

### Q2: 待確認使用者與成員配額

**Question:** 3 名成員上限計算中，是否包含尚未完成密碼設定（待確認狀態）的使用者？

**Reason:** 此決定影響配額強制執行邏輯、使用者體驗和資料模型設計。

**Answer:** 3 名成員上限 **僅計算** `status = active` 的使用者。確認密碼之前的狀態不是 `active`，需要定義另外一個狀態（例如 `pending_registration`）。待確認使用者不計入配額上限。

**Answered by:** user

**Status:** answered

---

### Q3: 註冊 URL 有效期和重新寄送

**Question:** 註冊 URL 是否需要有效期限？是否支援重新寄送？

**Reason:** 此決定影響電子郵件服務設計、安全性和使用者支援流程。

**Answer:** 是的，註冊 URL 需要有效期限。組織 admin 可在使用者管理介面中重新寄送註冊電子郵件。重新寄送時，舊的 URL 必須標註失效，即使其有效期限尚未過期。

**Answered by:** user

**Status:** answered

---

## 4. Confirmed Facts

- 單一使用者不可跨組織
- Email 作為全域唯一識別符（跨組織檢查）
- 使用者透過 email 登入即可確認組織歸屬
- 成員數上限（3 名）僅計算狀態為 `active` 的使用者
- 確認密碼前的使用者狀態不是 `active`，需定義待確認狀態（例如 `pending_registration`）
- 待確認使用者不計入成員配額
- 註冊 URL 需要有效期限
- Admin 可透過使用者管理介面重新寄送註冊電子郵件
- 重新寄送時，舊 URL 必須標註失效（即使未過期）
- 目標屬於 requirement 軌道
- 目標綁定到目標 g02 和意圖 i02

---

## 5. Remaining Unknowns

- 待確認狀態的具體名稱（例如 `pending_registration` 或 `invited` 等）— 建議在目標產生時確定
- 待確認使用者的資料可見性（例如 admin 在使用者管理中是否應看到待確認使用者）— 可延遲到 SRS
- 設計檔案的權威性（哪些 `docs/design/` 檔案是此目標的標準來源）— 延遲到 SRS 訪談

---

## 6. Outcome

**Result:** ready_for_objective

此訪談已成功澄清目標邊界、三個關鍵制約（使用者組織綁定、成員配額計算、URL 有效期管理）和成功準則的基礎。目標已準備進行產生。

---

## 7. Notes

訪談已聚焦於可驗證的 SaaS 組織上線行為。待確認狀態的具體名稱（如 `pending_registration`）將在目標工件中建議並可由後續規格調整。設計參考權威性決定已延遲到 SRS 訪談，此時將明確指定 UI 需求的設計來源。
