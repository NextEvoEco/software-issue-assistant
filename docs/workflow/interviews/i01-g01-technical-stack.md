---
meta:
  type: interview
  id: "i01-g01-technical-stack"
  title: "Goal Interview: G01 技術堆疊基線"
  category: "interview-goal"
  target: "goal"
  requirements_baseline: "not_applicable"
  track: "technical"
  status: "open"
  source: "file"
  author: human user
  generate: AI Model
  created: "2026-08-13"
  updated: "2026-08-13"
  owner_role: "requirements-facilitator"
refs:
  target: "docs/formulation/goals/g01-technical-stack.md"
  boundary: ""
  primary: "docs/formulation/goals/g01-technical-stack.md"
  related:
    - ".adc/templates/workflow/interview.md"
    - ".adc/skills/interview/goal.md"
    - "docs/engineering/stack.md"
    - "docs/engineering/architecture.md"
    - "docs/engineering/api.md"
    - "docs/design/README.md"
relations:
  supersedes: []
  superseded_by: null
---

# Interview: G01 技術堆疊基線

---

## 1. 本次訪談目標

釐清技術目標 `g01-technical-stack`，使其能作為試用 SaaS 平台的技術基線來源。此平台需支援 organization/product scope、BYOK，以及彼此隔離的 RAG 行為。

---

## 2. 背景

來源 goal 將 `Software Issue Assistant` 定義為可透過瀏覽器使用的試用 SaaS 平台，技術方向包含 React、TypeScript、Python 3.12、FastAPI、SQLite、ChromaDB 與 OpenAI API。

本次訪談釐清三個會實質改變技術基線的架構決策：

- SaaS scope 不能只有 per-user；必須支援 organization/product 層級邊界。
- BYOK 必須由前端在每次模型相關請求中帶入使用者 key；後端不得保存使用者 OpenAI API key。
- RAG 隔離在 MVP 中採用 per-user ChromaDB collection 或 namespace 作為基線。

相關 engineering 文件目前多為 scaffold，因此本訪談結果應作為後續更新 `docs/engineering/architecture.md`、`docs/engineering/stack.md` 與下游規格文件的輸入。

---

## 3. 問題與回答

### Q1: SaaS Identity Scope

**問題：** MVP 是否只使用個人註冊用戶隔離，或需要支援 organization/product 層級邊界？

**原因：** 此決策會影響下游資料模型、授權檢查、API contract，以及 RAG scoping 是只使用 `user_id`，還是包含 organization/product scope。

**回答：** 目標必須調整為 organization/product 層級。

**回答來源：** user

**狀態：** answered

---

### Q2: BYOK Key Handling

**問題：** 後端是否應加密並保存每位使用者的 OpenAI API key，或每次請求都由前端帶入 key？

**原因：** 此決策會改變 trust boundary、持久化模型、API 形狀、設定頁 UI 與 indexing workflow。

**回答：** 使用每次請求由前端帶 key。設定頁需要清楚說明此行為，以讓使用者安心。

**回答來源：** user

**狀態：** answered

---

### Q3: RAG Isolation Strategy

**問題：** MVP 是否使用 per-user collection/namespace，或使用 shared collection 加上強制 metadata filtering？

**原因：** 此決策會決定 ChromaDB 結構，以及防止跨使用者 retrieval 的安全邊界。

**回答：** 使用 per-user collection/namespace 作為 MVP 基線。

**回答來源：** user

**狀態：** answered

---

### Q4: Frontend Key Persistence

**問題：** 前端應只在目前 session 的記憶體中保存使用者 OpenAI API key，還是保存於 browser session storage、browser local storage，或要求使用者每次模型操作都重新貼上？

**原因：** 後端不保存 key，因此前端保存策略會決定使用便利性、瀏覽器端暴露風險，以及設定頁如何說明 BYOK 行為。

**回答：** pending

**回答來源：** user

**狀態：** open

---

## 4. 已確認事實

- `g01-technical-stack` 是試用 SaaS 平台的 technical goal。
- 平台 scope 必須包含 organization/product 層級邊界。
- 註冊用戶仍是 organization/product 授權 scope 內的 authenticated actor。
- BYOK 是必要需求。
- 使用者 OpenAI API key 由前端在每次模型相關請求中帶入。
- 後端不得持久化使用者 OpenAI API key。
- 設定頁必須用能讓使用者安心的方式說明 BYOK 行為。
- RAG 隔離採用 per-user ChromaDB collection 或 namespace 作為 MVP 基線。
- RAG 資料不得跨越未授權的 organization/product/user scope。

---

## 5. 剩餘未知

- 使用者 OpenAI API key 的前端保存策略尚未確認。
- 精確的 organization/product membership model 尚未定義。
- 前端傳遞 key 時使用的 API header 或 body 欄位尚未定義。

---

## 6. 結果

**Result:** needs_more_interview

此 goal 的主要技術方向已實質釐清，且 `docs/formulation/goals/g01-technical-stack.md` 已依確認決策更新。仍有一個 security/UX 問題需要釐清，才能將此 goal 視為可進入下游 intent 與 objective 產生：前端應如何保留或不保留使用者 OpenAI API key。

---

## 7. 備註

雖然此訪談屬於 technical track，但目前檔名已依使用者要求調整為 `i01-g01-technical-stack.md`。已確認決策後續應反映到 `docs/engineering/architecture.md`、`docs/engineering/stack.md`、`docs/guide/configuration.md` 與相關 specification artifacts。
