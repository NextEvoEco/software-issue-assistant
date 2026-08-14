---
meta:
  type: interview
  id: "i03-o02-saas-organization-onboarding"
  title: "Objective Interview: SaaS Organization Onboarding"
  category: "interview-objective"
  target: "objective"
  requirements_baseline: "not_applicable"
  track: "requirement"
  status: "open"
  source: "intent"
  author: human user
  generate: AI Model
  created: "2026-08-13"
  updated: "2026-08-13"
  owner_role: "product-manager"
refs:
  target: "docs/formulation/objectives/o02-saas-organization-onboarding.md"
  boundary: null
  primary: "docs/formulation/intents/i02-saas-organization-onboarding.md"
  related:
    - "docs/formulation/goals/g02-saas-organization-onboarding.md"
    - "docs/workflow/interviews/i02-g02-saas-organization-onboarding.md"
    - "docs/design/README.md"
    - "docs/design/user_management.html"
    - "docs/engineering/stack.md"
relations:
  supersedes: []
  superseded_by: null
---

# Interview: Objective Interview: SaaS Organization Onboarding

---

## 1. Goal Of This Interview

釐清 `i02-saas-organization-onboarding` 是否已足以產生單一 objective：`o02-saas-organization-onboarding`。本訪談聚焦 objective 的交付邊界、成功條件、限制與 confirmation state，不產生 task、specification、source code、test code 或 evidence。

---

## 2. Context

此 objective 來自 requirement-track intent `i02-saas-organization-onboarding`，上游 goal 為 `g02-saas-organization-onboarding`。

預期 artifact chain：

`docs/formulation/goals/g02-saas-organization-onboarding.md` -> `docs/formulation/intents/i02-saas-organization-onboarding.md` -> `docs/formulation/objectives/o02-saas-organization-onboarding.md`

建議 objective title：

`SaaS Organization Onboarding`

建議 objective goal statement：

建立試用 SaaS 平台的 organization onboarding 能力，使使用者可以建立 organization 與第一位 admin；admin 可以在同 organization 內建立 member 帳號與 product；系統需強制 single-admin、member 上限、pending registration，以及 admin-only product creation 的行為邊界。

已知 UI 影響：`docs/design/README.md` 目前將 sign-up 標示為 out of scope，因此後續 objective 若確認包含可操作 UI，需要求調整 login/onboarding/user management/product creation 相關畫面。

已知 technical 約束：`docs/engineering/stack.md` 已確認 organization/product/user scope、server-side authorization、BYOK 不保存 key，以及 per-user ChromaDB collection 或 namespace；本 objective 不重新決定技術實作細節，但需保留這些行為約束。

---

## 3. Questions And Answers

### Q1: User 是否可加入多個 Organization

**Recommendation:** MVP 先限制一個 user 只能屬於一個 organization。

**Rationale:** 這能保持 objective 聚焦於單一 organization context，避免加入 organization switcher、跨 organization membership、跨組織授權與資料 scope 切換。

**Impact Assessment:** 若採用此限制，objective success criteria 可直接驗證 authenticated user 只有一個 organization context；多 organization membership 可延後為後續 goal。

**Question:** `o02` 的 MVP 是否限制一個 user 只能屬於一個 organization？

**Reason:** 這會影響 objective 的資料模型、授權規則、UI 導航與 specification boundary。

**Answer:** pending

**Answered by:** user

**Status:** open

### Q2: Pending User 是否計入 Member 上限

**Recommendation:** pending member 計入三個 member 上限。

**Rationale:** 這能避免 admin 透過大量 pending accounts 繞過 member 上限，也讓 user management UI 的 quota 顯示更直觀。

**Impact Assessment:** 若採用此規則，objective success criteria 需覆蓋「三個 active/pending member 後不可再新增 member」。

**Question:** admin 建立但尚未完成密碼設定的 pending user，是否計入三個 member 上限？

**Reason:** 這會影響 quota、pending registration state、錯誤訊息與測試案例。

**Answer:** pending

**Answered by:** user

**Status:** open

### Q3: 註冊信 URL 是否需要有效期限與重寄流程

**Recommendation:** 註冊信 URL 需要有效期限，且 admin 可以重新寄送。

**Rationale:** 有效期限是基本帳號安全控制；重新寄送能避免 user 錯過信件後無法完成 onboarding。

**Impact Assessment:** 若採用此規則，objective success criteria 需涵蓋 token expiry、expired link error、resend action 與 pending user 狀態更新。

**Question:** member 設定密碼用的註冊信 URL，是否需要有效期限與重新寄送流程？

**Reason:** 這會影響帳號生命週期、email token 行為、UI state 與 specification/test coverage。

**Answer:** pending

**Answered by:** user

**Status:** open

### Q4: UI 調整是否納入本 Objective

**Recommendation:** 納入本 objective，並要求後續 specification/design update 覆蓋 organization application、first admin setup、user management pending state 與 admin-only product creation 入口。

**Rationale:** 這是一個可展示、可試用的 SaaS 平台；若只有後端行為而沒有 UI 入口，objective 無法完整支援展示試用。

**Impact Assessment:** 若採用此規則，objective success criteria 需包含 UI route/state/interaction 與既有 `docs/design/README.md` 的 explicit deviation，尤其是移除 sign-up out-of-scope 的衝突。

**Question:** `o02` 是否包含必要 UI 調整，讓使用者與 admin 可以從介面完成 organization onboarding、member 管理與 product 建立？

**Reason:** 這會決定 objective 是否只描述產品行為，或同時要求下游 UI/spec artifacts 明確更新。

**Answer:** pending

**Answered by:** user

**Status:** open

---

## 4. Confirmed Facts

- `o02` 屬於 requirement track。
- `o02` 應隸屬於 goal `docs/formulation/goals/g02-saas-organization-onboarding.md`。
- `o02` 應隸屬於 intent `docs/formulation/intents/i02-saas-organization-onboarding.md`。
- `o02` 應是此 artifact chain 的單一 objective。
- 平台需要支援 SaaS organization application 或 creation flow。
- Organization 建立成功時，需要同步建立該 organization 的第一位 user。
- 第一位 user 預設為該 organization 的 admin。
- 每個 organization 只能有一個 admin account。
- MVP roles 只有 `admin` 與 `member`。
- 每個 organization 最多允許三個 member accounts。
- Admin 可以直接新增同 organization 的 member account。
- Admin 新增的 member 必須透過註冊信 URL 自行設定密碼，完成後才算完成註冊。
- Organization application flow 不需要同步建立第一個 product。
- Product 只能由該 organization 的 admin 建立。
- Organization/product/user scope 與 server-side authorization 是技術基線約束。
- BYOK 與 per-user RAG collection/namespace 屬於技術基線；本 objective 只需保留 scope 約束，不重新設計 RAG 實作。

---

## 5. Remaining Unknowns

- 一個 user 是否只能屬於一個 organization。
- Pending member 是否計入三個 member 上限。
- 註冊信 URL 是否需要有效期限與重新寄送流程。
- UI 調整是否明確納入此 objective 的成功條件。
- `docs/design/README.md` 與 `docs/design/user_management.html` 在本 objective 下是否仍為權威設計來源，或需要先由後續 UI prompt/spec 修訂。

---

## 6. Outcome

**Result:** needs_more_interview

此 objective 的核心交付方向已清楚，但仍有四個會影響 objective success criteria 與 specification boundary 的問題需要使用者確認。確認後可將本訪談狀態更新為 `clarified`，再交由 `adc-generate objective` 建立 `docs/formulation/objectives/o02-saas-organization-onboarding.md`。

---

## 7. Notes

使用者命令為：

```text
/adc-interview objective --intent docs/formulation/intents/i02-saas-organization-onboarding.md --id o02 --track requirement
```

命令未提供 `--source`，但提供的 `--intent` 已可作為 objective interview 的主要來源。本紀錄以該 intent 作為 `refs.primary`，並保留 goal、goal interview、design 與 engineering references。
