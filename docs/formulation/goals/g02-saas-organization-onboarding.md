---
meta:
  type: goal
  id: "g02-saas-organization-onboarding"
  title: "SaaS Organization 申請與第一位 Admin 建立"
  track: "requirement"
  status: "draft"
  author: human user
  generate: AI Model
  owner_role: "project-manager"
  source: "prompt"
  created: "2026-08-13"
  updated: "2026-08-13"
refs:
  intent: "docs/formulation/intents/{intent-id}.md"
  objective: "docs/formulation/objectives/{objective-id}.md"
  primary: "User prompt: SaaS 申請 organization，建立該 organization 的第一個使用者，預設為 organization admin；admin 可自行新增 organization users；organization 有 products。"
  related:
    - "docs/formulation/goals/g01-technical-stack.md"
    - "docs/workflow/interviews/i02-g02-saas-organization-onboarding.md"
    - "docs/design/README.md"
    - "docs/design/user_management.html"
relations:
  supersedes: []
  superseded_by: null
---

# Goal: SaaS Organization 申請與第一位 Admin 建立

---

## 1. Purpose

本目標定義試用 SaaS 平台的 organization onboarding 基線：使用者可以申請建立 organization，系統需同時建立該 organization 的第一位使用者，並將該使用者預設為 organization admin。此 admin 之後可以在該 organization 內新增使用者，且 organization 需要具備 product 邊界以支援後續文件、RAG 與授權 scope。

MVP 限制為每個 organization 只能有一個 admin 帳號，member 最多三個帳號。Organization 申請時不需要事先建立第一個 product；product 只能由該 organization 的 admin 建立。

---

## 2. Scope

### Covers

* SaaS organization 申請流程。
* 建立 organization 時同步建立第一位使用者。
* 第一位使用者預設為該 organization 的 admin。
* organization admin 可以新增同 organization 的 user。
* admin 新增 user 時會直接建立帳號，但密碼需由 user 收到註冊信後開啟 URL 自行設定，完成後才算註冊完成。
* 每個 organization 只能有一個 admin 帳號。
* 每個 organization 最多允許三個 member 帳號。
* organization 具有 product 資料邊界。
* organization 申請流程不需要事先建立第一個 product。
* product 只能由該 organization 的 admin 建立。
* 後續 intent 與 objective 需能將此 goal 拆成可驗證的 onboarding、user management 與 product scope 行為。

### Does Not Cover

* 計費、付款、訂閱方案或用量限制。
* 完整企業級 RBAC、audit log、SLA 或 compliance。
* 跨 organization 的使用者共享、合併或搬移。
* 正式 production tenant lifecycle，例如停用、刪除、資料保留與法遵封存。
* product 內的 RAG indexing、retrieval 或 BYOK 詳細流程；這些仍由相關 technical 與 downstream specification 處理。

---

## 3. Confirmed Decisions

* 平台需要 SaaS organization 申請流程。
* organization 申請成功時，需要建立該 organization。
* organization 申請成功時，需要建立該 organization 的第一位 user。
* 第一位 user 預設是該 organization 的 admin。
* 一個 organization 只能有一個 admin 帳號。
* organization admin 可以自行新增該 organization 的 user。
* admin 新增 user 採「直接建立帳號 + 使用者透過註冊信設定密碼」流程。
* 被新增的 user 在開啟註冊信 URL 並完成密碼設定前，不算完成註冊。
* MVP 角色只有 `admin` 與 `member`。
* 每個 organization 最多三個 member 帳號。
* organization 具有 product 邊界。
* 新 organization 申請時，不需要同步建立第一個 product。
* product 只能由該 organization 的 admin 建立。
* 此 goal 屬於 requirement track，應產生一條 goal -> intent -> objective 的需求鏈。

---

## 4. Artifact Chain

| Stage         | Artifact                    | Path or Status                                                     |
| ------------- | --------------------------- | ------------------------------------------------------------------ |
| Formulation   | Goal                        | `docs/formulation/goals/g02-saas-organization-onboarding.md`       |
| Formulation   | Interview                   | `docs/workflow/interviews/i02-g02-saas-organization-onboarding.md` |
| Formulation   | Intent                      | Pending generation                                                 |
| Formulation   | Objective                   | Pending generation                                                 |
| Specification | Functional Requirements     | `docs/specs/sfr.md`                                                |
| Specification | Non-Functional Requirements | `docs/specs/snfr.md`                                               |
| Specification | Business Analysis           | `docs/specs/sba.md`                                                |
| Specification | SDS                         | `docs/specs/sds.md`                                                |
| Specification | STS                         | `docs/specs/sts.md`                                                |
| Execution     | Tasks                       | Pending generation                                                 |
| Execution     | Source Code                 | Pending implementation                                             |
| Execution     | Test Code                   | Pending implementation                                             |
| Verification  | Test Run                    | Pending verification                                               |

---

## 5. Success Condition

* [ ] Goal 文件明確定義 organization 申請、第一位 admin 建立、admin 新增 users、organization products 的邊界。
* [ ] 相關 interview record 已保存已確認事實與未決問題。
* [ ] 後續 intent 能以此 goal 產生單一明確的 product onboarding intent。
* [ ] 後續 objective 能定義可驗證的 SaaS organization onboarding 行為。
* [ ] UI 與 specification 後續可追溯到此 goal。

---

## 6. Open Questions

* 是否允許一個 user 屬於多個 organization？
* 被 admin 新增但尚未完成密碼設定的 user 是否計入三個 member 上限？
* 註冊信 URL 是否需要有效期限與重新寄送流程？

---

## 7. Notes

此 goal 依據 prompt 與後續 interview 回答建立為 draft。產品建立、角色模型與新增 user 流程已釐清；剩餘 open questions 應在 intent/objective 或 SFR 前確認。
