---
meta:
  type: intent
  id: "i02-saas-organization-onboarding"
  title: "SaaS Organization Onboarding"
  track: "requirement"
  status: "draft"
  author: human user
  generate: AI Model
  owner_role: "product-manager"
  source: "goal"
  created: "2026-08-13"
  updated: "2026-08-13"
refs:
  goal: "docs/formulation/goals/g02-saas-organization-onboarding.md"
  interview: "docs/workflow/interviews/i02-g02-saas-organization-onboarding.md"
  objective: "docs/formulation/objectives/o02-saas-organization-onboarding.md"
  design:
    - "docs/design/README.md"
    - "docs/design/user_management.html"
  tech:
    - "docs/engineering/stack.md"
relations:
  supersedes: []
  superseded_by: null
---

# Intent: SaaS Organization Onboarding

---

## 1. Original Request

> What did the user ask for?

使用者要求建立一個試用 SaaS 平台的 organization onboarding intent：使用者可以申請 organization；系統建立該 organization 與第一位使用者；第一位使用者預設為該 organization 的 admin；admin 可新增同 organization 的 users；organization 具有 products，且 product 只能由該 organization 的 admin 建立。

---

## 2. Motivation

> Why does this request matter?

此 intent 讓試用 SaaS 平台具備最小可展示的多租戶入口。平台不只是單一個人帳號工具，而是能以 organization 作為業務邊界，支援 admin 建立 team members、建立 products，並讓後續文件、RAG、BYOK 與授權設計可追溯到 organization/product/user scope。

---

## 3. Known Constraints

> List any constraints already known before interview or planning.

- 此 intent 屬於 requirement track。
- 此 intent 必須隸屬於單一 goal：`docs/formulation/goals/g02-saas-organization-onboarding.md`。
- 此 intent 預期只對應單一 objective：`docs/formulation/objectives/o02-saas-organization-onboarding.md`。
- 平台需要支援 SaaS organization application 或 creation flow。
- Organization 建立成功時，系統需同步建立該 organization 的第一位 user。
- 第一位 user 預設為該 organization 的 admin。
- 每個 organization 只能有一個 admin account。
- MVP roles 只有 `admin` 與 `member`。
- 每個 organization 最多允許三個 member accounts。
- Organization admin 可以直接新增同 organization 的 user account。
- Admin 新增的 user 必須透過註冊信 URL 自行設定密碼，完成後才算完成註冊。
- Organization application flow 不需要同步建立第一個 product。
- Product 只能由該 organization 的 admin 建立。
- Organization 具有 product 邊界；product 必須隸屬於某個 organization。
- `docs/design/README.md` 目前的 UI spec 將 sign-up 標示為 out of scope；後續 UI 設計需要配合此 intent 調整 organization application、admin onboarding、user management、pending registration 與 product creation 入口。
- `docs/design/user_management.html` 是 user management 相關 UI 的既有設計參考，但仍需補齊 organization/admin/member/pending 狀態。
- `docs/engineering/stack.md` 已確認 organization/product/user scope、BYOK、per-user RAG collection 或 namespace 等技術基線；本 requirement intent 不重新決定技術實作細節。

---

## 4. Unknowns

> What still needs clarification before objective definition?

- 一個 user 是否允許屬於多個 organizations。
- Admin 建立但尚未完成密碼設定的 pending users，是否計入三個 member 上限。
- 註冊信 URL 是否需要有效期限與重新寄送行為。
- 後續 UI 調整時，`docs/design/README.md` 與各 HTML mockup 哪些檔案應作為權威來源，哪些需要被修訂以支援 organization onboarding。

---

## 5. Notes

此 intent 保留 goal 的產品語意，不展開 objective、SFR、SDS、STS 或實作任務。下游 objective 應聚焦於可驗證的 SaaS organization onboarding 行為，至少涵蓋 organization creation、single-admin enforcement、three-member limit、admin-created member pending registration、admin-only product creation，以及 organization application 不自動建立 product。
