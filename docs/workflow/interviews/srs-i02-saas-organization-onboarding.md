---
meta:
  type: interview
  id: "srs-i02-saas-organization-onboarding"
  title: "Interview: SRS Boundary - SaaS Organization Onboarding"
  category: "interview-srs"
  target: "boundary"
  track: "requirement"
  status: "clarified"
  source: "srs"
  author: human user
  generate: AI Model
  created: "2026-08-13"
  updated: "2026-08-13"
  owner_role: "system-analyst"
refs:
  target: "docs/workflow/boundaries/srs-b02-saas-organization-onboarding.md"
  boundary: "docs/workflow/boundaries/srs-b02-saas-organization-onboarding.md"
  primary: "docs/specs/srs.md"
  related:
    - "docs/formulation/objectives/o02-saas-organization-onboarding.md"
    - "docs/design/u02-saas-organization-onboarding.md"
relations:
  supersedes: []
  superseded_by: null
---

# Interview: SRS Boundary — SaaS Organization Onboarding

---

## 1. Goal Of This Interview

此訪談的目的是澄清 SRS Boundary 中的關鍵決定，確保 SRS 規格中的需求、制約和驗收準則準確反映產品需求。此訪談聚焦於 SRS 的目標、範圍、需求、制約和設計合規，不涉及系統設計或實作選擇。

---

## 2. Context

此訪談基於：
- 目標 o02：`docs/formulation/objectives/o02-saas-organization-onboarding.md`
- SRS Boundary：`docs/workflow/boundaries/srs-b02-saas-organization-onboarding.md`
- 初始 SRS：`docs/specs/srs.md`（已產生）

SRS 已涵蓋 14 項功能需求、9 項非功能需求、4 項業務規則和 8 項介面需求。此訪談聚焦於 5 個關鍵決定，以確保 SRS 的準確性和完整性。

---

## 3. Questions And Answers

### Q1: Admin 配額計算邏輯

**Question:** 組織最多可有多少個 active users——admin 是否計入「3 名成員」上限？

**Reason:** 決定成員配額計算規則對 FR-USER-004 和業務邏輯至關重要。

**Answer:** Admin 不計入成員上限。因此上限為：1 個 admin + 最多 3 個 active members = 最多 4 個 active users。

**Answered by:** user

**Status:** answered

**Impact:** 需要更新 SRS 中 FR-USER-004 和 BA-QUOTA-001 的表述。

---

### Q2: 待確認狀態名稱

**Question:** 待確認使用者的狀態名稱應為？

**Reason:** 此名稱應與系統設計、資料庫 schema 和 API 一致。

**Answer:** 使用 `invited` 而非 `pending_registration`。

**Answered by:** user

**Status:** answered

**Impact:** 需要在 SRS 中全面替換 `pending_registration` 為 `invited`，涉及 FR-USER-002、DI-USER-001、API 端點定義等。

---

### Q3: Registration URL 有效期限

**Question:** Registration URL 的有效期限應為多長？

**Reason:** 此決定影響安全性、UX 和支援流程。

**Answer:** 7 天（固定）。

**Answered by:** user

**Status:** answered

**Impact:** 更新 FR-USER-006 的有效期限說明，以及 DI-REG-001 的資料模型定義。

---

### Q4: 待確認使用者的 Admin 操作

**Question:** Admin 在使用者管理介面中對待確認和已 active 使用者應支援哪些操作？

**Reason:** 此決定影響 UI-USER-001 和後續 API 設計。

**Answer:** 
- **未確認者（invited 狀態）**: 可刪除，可編輯 email
- **Active 使用者**: 可停用（deactivate）
- **停用後**: Admin 可邀請新使用者使用該成員位置

**Answered by:** user

**Status:** answered

**Impact:** 
- 需添加新功能需求：刪除待確認使用者、編輯待確認 email、停用 active 使用者
- 需更新資料模型以支援停用狀態（或使用軟刪除）
- 需更新成員計數邏輯以排除已停用使用者

---

### Q5: UI 設計檔案策略

**Question:** 應如何處理 UI 設計——是否需要新的設計文件以支援此 SRS？

**Reason:** 目標中提到「需更新設計」。確認策略以確保設計與實作同步。

**Answer:** 建立新的 UI Design Requirement 文件 `docs/design/u02-saas-organization-onboarding.md`，涵蓋：
- 所有 UI 元件定義
- 用戶互動規範
- 格式應能讓 Claude Design 依據文件產生（UI 元件庫和設計系統兼容）

**Answered by:** user

**Status:** answered

**Impact:** 
- 建立新的 UI Design Requirement 文件作為本訪談的輸出
- SRS 應參考此設計文件
- UI-USER-001、UI-PROD-001 等 UI 需求應與設計文件同步

---

## 4. Confirmed Facts

- Admin 不計入成員上限；上限為 1 admin + 最多 3 active members
- 待確認使用者狀態名稱為 `invited`
- Registration URL 有效期限為 7 天
- Admin 可刪除 invited 使用者、編輯其 email
- Admin 可停用 active 使用者
- 停用後該成員位置可用於邀請新使用者
- 需建立新的 UI Design Requirement 文件 `docs/design/u02-saas-organization-onboarding.md`
- 設計文件應支援 Claude Design 產生（格式與工具兼容）

---

## 5. Remaining Unknowns

- 已停用使用者的資料是否應保留（軟刪除）或永久刪除（硬刪除）— 建議在 SDS 中決定
- 編輯 email 時，是否需要重新驗證（發送新的 registration email）— 建議在 SDS 中決定
- 停用使用者的操作是否需要確認對話或其他防誤觸措施 — 可在設計階段決定

---

## 6. Outcome

**Result:** ready_for_spec

此訪談已成功澄清 SRS Boundary 的 5 個關鍵決定。SRS 已準備進行修訂以反映這些澄清。主要工作：

1. **更新 SRS** (`docs/specs/srs.md`)：
   - 將 `pending_registration` 全面替換為 `invited`
   - 更新 FR-USER-004 和 BA-QUOTA-001 的配額計算邏輯（admin 不計入）
   - 添加新的功能需求：刪除 invited 使用者、編輯 email、停用 active 使用者
   - 更新 FR-USER-006 註冊 URL 有效期限為 7 天
   - 添加 DI-USER-001 資料模型中的停用狀態

2. **建立 UI Design Requirement 文件** (`docs/design/u02-saas-organization-onboarding.md`)：
   - 涵蓋組織申請、成員管理、產品建立等 UI 元件
   - 定義使用者互動和狀態流轉
   - 格式支援 Claude Design 產生

3. **下一步**：
   - 執行 `/adc-generate srs o02 --update` 更新 SRS（或手動編輯）
   - 建立 UI Design Requirement 文件
   - 執行 `/adc-generate sds o02` 產生系統設計

---

## 7. Notes

此訪談澄清了 SRS Boundary 中的關鍵業務規則、狀態定義和設計策略。所有澄清決定應在後續的 SDS、CIS、CSS 和實作中一致應用。特別注意：

- Admin 不計入成員配額——這簡化了配額計算邏輯（只需計算 role='member' 且 status='active'）
- 狀態名稱從 `pending_registration` 改為 `invited`——需要全面更新代碼和 API
- 新增的操作（刪除、編輯、停用）需要新的 API 端點和 UI 控制
- UI 設計文件應作為前端實作的單一真實來源，與 SRS 保持同步
