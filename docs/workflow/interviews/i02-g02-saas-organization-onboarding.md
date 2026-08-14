---
meta:
  type: interview
  id: "i02-g02-saas-organization-onboarding"
  title: "Goal Interview: G02 SaaS Organization Onboarding"
  category: "interview-goal"
  target: "goal"
  requirements_baseline: "not_applicable"
  track: "requirement"
  status: "open"
  source: "prompt"
  author: human user
  generate: AI Model
  created: "2026-08-13"
  updated: "2026-08-13"
  owner_role: "requirements-facilitator"
refs:
  target: "docs/formulation/goals/g02-saas-organization-onboarding.md"
  boundary: ""
  primary: "User prompt: SaaS 申請 organization，建立該 organization 的第一個使用者，預設為 organization admin；admin 可自行新增 organization users；organization 有 products。"
  related:
    - ".adc/skills/interview/goal.md"
    - ".adc/templates/workflow/interview.md"
    - ".adc/roles/requirements-facilitator.md"
    - "docs/formulation/goals/g01-technical-stack.md"
    - "docs/design/README.md"
    - "docs/design/user_management.html"
relations:
  supersedes: []
  superseded_by: null
---

# Interview: G02 SaaS Organization Onboarding

---

## 1. 本次訪談目標

釐清 prompt 來源的 `g02` goal：SaaS organization 申請、第一位 admin 建立、organization user 管理，以及 product scoping。

---

## 2. 背景

來源 prompt 定義一個 SaaS onboarding goal：

- 使用者可以申請或建立 organization。
- 系統會為該 organization 建立第一位使用者。
- 第一位使用者預設為 organization admin。
- Admin 可以在該 organization 下新增使用者。
- Organization 具有 products。
- 新 organization 申請時不需要同步建立 product。
- 每個 organization 只能有一個 admin account。
- 只有該 organization 的 admin 可以建立 products。
- Admin 建立的使用者必須透過註冊信 URL 完成密碼設定，才算完成註冊。
- MVP role 僅限 `admin` 與 `member`。
- 每個 organization 最多允許三個 member accounts。

此 goal 與 `g01-technical-stack.md` 對齊；該技術基線要求 SaaS 資料邊界具備 organization/product/user scope。

目前設計文件中已有 `user_management.html`，但更完整的 onboarding flow 與 product-scope 行為仍需要反映到後續 UI 與 specification artifacts。

---

## 3. 問題與回答

### Q1: Goal Identity

**問題：** 這是否是一個新的 SaaS organization onboarding requirement goal？

**原因：** ADC workflow 需要一條 one goal -> one intent -> one objective 的鏈。此判斷會決定這個需求應建立新的 requirement-track artifact，而不是更新 technical-stack。

**回答：** 是。使用者要求建立 `g02`，範圍包含 SaaS organization application、first user/admin creation、admin-managed users 與 organization products。

**回答來源：** source document

**狀態：** answered

---

### Q2: First User Role

**問題：** Organization 建立時，第一位使用者應取得什麼 role？

**原因：** 這會控制初始授權模型與後續 user management 行為。

**回答：** 第一位使用者是該 organization 的預設 admin。

**回答來源：** user

**狀態：** answered

---

### Q3: Admin User Management

**問題：** Organization admin 是否可以新增同 organization 的 users？

**原因：** 這會建立 organization scope 內最小必要的 user management 能力。

**回答：** 可以。Organization admin 可以在該 organization 下新增 users。

**回答來源：** user

**狀態：** answered

---

### Q4: Product Boundary

**問題：** Organization 是否具有 products？

**原因：** Product scope 是 technical baseline 中 SaaS data boundary 的一部分，會影響後續 file、RAG 與 authorization behavior。

**回答：** 是。Organization 有 products。

**回答來源：** user

**狀態：** answered

---

### Q5: Product Creation Timing

**問題：** 第一個 product 是否應在 organization application flow 中建立，或由 admin 在 organization 建立後再建立 products？

**原因：** 這會決定 organization onboarding 是單一整合流程，還是 organization setup 與 product setup 分離的兩步流程。

**回答：** Organization 申請時不需要事先建立第一個 product。Product 只能由該 organization 的 admin 建立。

**回答來源：** user

**狀態：** answered

---

### Q6: Add User Mechanism

**問題：** Admin 新增 user 時，是直接建立 users，還是寄出 invitation 讓 users 接受並完成自己的 accounts？

**原因：** 直接建立與邀請流程在 UI、email、安全與驗證需求上不同。

**回答：** Admin 直接建立 user account，但密碼必須由 user 收到註冊信後開啟 URL 自行設定。User 在完成密碼設定前不算完成註冊。

**回答來源：** user

**狀態：** answered

---

### Q7: MVP Role Model

**問題：** MVP role model 是否只包含 `admin` 與 `member`？

**原因：** 更多 roles 會提高 specification 與 authorization 複雜度。兩種 role 的 MVP 更容易被測試。

**回答：** 是。MVP role 為 `admin` 與 `member`。每個 organization 只有一個 admin account，且最多允許三個 member accounts。

**回答來源：** user

**狀態：** answered

---

## 4. 已確認事實

- `g02` 是 requirement-track goal。
- 此 goal 建立 SaaS organization onboarding 基線。
- 系統必須支援 organization application 或 creation。
- 建立 organization 時會建立該 organization 的第一位 user。
- 第一位 user 預設成為該 organization 的 admin。
- 每個 organization 只能有一個 admin account。
- Organization admin 可以新增該 organization 的 users。
- Admin 建立的 users 必須透過註冊信 URL 自行設定密碼，才算完成註冊。
- MVP roles 僅限 `admin` 與 `member`。
- 每個 organization 最多允許三個 member accounts。
- Organization 有 products。
- Organization application 時不會自動建立 product。
- Products 只能由該 organization 的 admin 建立。
- 此 goal 後續應產生一個 intent 與一個 objective，再進入 specification 與 implementation。

---

## 5. 剩餘未知

- 一個 user 是否允許屬於多個 organizations。
- Admin 建立但尚未完成密碼設定的 pending users，是否計入三個 member 上限。
- 註冊信 URL 是否需要有效期限與重新寄送行為。

---

## 6. 結果

**Result:** ready_for_intent

此 goal 已有足夠明確的 confirmed scope，可產生聚焦於 SaaS organization onboarding 的 intent。剩餘問題屬於 implementation-relevant details，應在 SFR/objective refinement 前或過程中解決。

---

## 7. 備註

建議採用窄版 MVP 基線：organization application 只建立 organization 與第一位 admin；admin 之後再建立 products，並直接建立 member accounts。Member accounts 只有在使用者透過 email URL 完成密碼設定後才算 active。

理由：此方向符合使用者已確認的回答，同時讓 trial SaaS onboarding 保持小而可測試。

影響評估：下游 UI、SFR、SDS 與 STS 應測試 single-admin enforcement、three-member limit、admin-only product creation、pending user registration，以及 organization application 不自動建立 product 的行為。
