# A02 UI Prompt: 調整設計以符合 A01 技術需求

> **語言：** zh-Hant
> **用途：** 提供給 Claude Design，用來調整 `docs/design/` 內的 UI 設計。
> **主要依據：** `docs/formulation/goals/a01-technical-stack.md`
> **輸出目標：** 更新既有設計並補齊缺少畫面，使 UI 支援試用 SaaS、BYOK、organization/product scope、per-user RAG 隔離。

---

## 1. 背景

請依據 `docs/formulation/goals/a01-technical-stack.md` 調整 `Software Issue Assistant` 的 UI 設計。

目前 `docs/design/` 已有以下畫面：

- `login.html`
- `personal_settings.html`
- `user_management.html`
- `file_upload.html`
- `file_list.html`
- `issue_trace_search.html`
- `README.md`

這些畫面涵蓋登入、個人設定、使用者管理、文件上傳、文件列表與問題追蹤搜尋，但尚未完整符合 A01 的新技術基線。

A01 已確認以下技術需求：

- 平台是可展示、可試用的 SaaS。
- 平台需要註冊與登入能力。
- SaaS 資料邊界是 `organization/product/user`。
- 註冊用戶使用 BYOK。
- OpenAI API key 由前端在每次模型相關請求中帶入。
- 後端不保存使用者 OpenAI API key。
- 設定頁必須向使用者清楚說明 key 的用途、傳送時機、平台不代管 key、風險與移除方式。
- RAG MVP 使用 per-user ChromaDB collection 或 namespace。
- UI 必須讓使用者理解目前所處的 organization/product scope，避免誤把資料上傳或查詢到錯誤 scope。

---

## 2. 現有 UI 缺口

請先檢查並補齊下列缺口。

### 2.1 Login 缺少註冊入口

目前 login 設計偏向既有帳號登入，且原設計曾將 sign-up 設為 out of scope。

A01 已確認試用 SaaS 需要註冊用戶，因此需要新增或調整：

- 登入畫面需提供明確的 `Create account` 或 `Start trial` 入口。
- 新增註冊畫面或註冊狀態。
- 註冊流程至少需要 email、password、display name。
- 註冊後需要建立或加入 organization/product scope 的下一步。

### 2.2 缺少 organization/product scope 選擇與顯示

A01 要求資料以 organization/product 作為 SaaS 業務邊界。

目前既有畫面沒有明確顯示：

- 使用者目前在哪個 organization。
- 使用者目前在哪個 product。
- 上傳文件、檢索問答、文件列表會作用在哪個 scope。

需要補齊：

- App shell header 或 sidebar 中的 organization/product context selector。
- 如果 MVP 只允許一個 organization/product，也要以 read-only context pill 顯示目前 scope。
- File Upload、File List、Issue Trace Search 需要顯示目前作用的 organization/product。
- 若可切換 product，切換時需要提醒使用者文件列表與 RAG 查詢會跟著 scope 改變。

### 2.3 Personal Settings 缺少 BYOK 設定

A01 要求 BYOK，且後端不保存使用者 OpenAI API key。

目前 personal settings 偏向 account、language、appearance，缺少：

- OpenAI API key 輸入區。
- 明確說明 key 只會在模型相關請求中傳送。
- 明確說明後端不保存 key。
- key 的本機保存策略說明。
- 移除 key 或停止使用 key 的操作。
- key 未設定、無效、quota 不足時的 UI 狀態。

請新增 `AI Key` 或 `Model Access` 設定卡。

### 2.4 缺少 BYOK 安心說明

使用者需要知道平台如何使用 key。

請在設定頁補充溫和、清楚、非行銷式的說明：

- "Your key is used only for requests you initiate."
- "The server does not store your OpenAI API key."
- "Your key is sent with chat and indexing requests that require model access."
- "Remove it anytime to stop model requests from this browser."

說明文字應該短、具體、可掃讀，不要用大段法律文字。

### 2.5 RAG scope 缺少可見提示

A01 要求 per-user collection/namespace，並保留 organization/product metadata。

UI 不需要暴露 ChromaDB 技術細節，但需要讓使用者理解：

- 上傳的文件屬於目前 organization/product。
- 使用者自己的 RAG collection/namespace 與其他使用者隔離。
- 查詢結果只來自目前 scope 中自己可存取的資料。

需要補齊：

- File Upload drop zone 附近顯示目前 organization/product。
- File List header 顯示目前 organization/product。
- Issue Trace Search composer 或 header 顯示目前 scope。
- 空狀態與 no results 狀態要提到目前 scope 可能沒有已索引文件。

### 2.6 User Management 需對齊 organization/product

如果保留 `user_management.html`，請調整成 organization/product scope 下的使用者管理，而不是全域使用者管理。

需要顯示：

- Current organization
- Current product
- 使用者在此 scope 中的角色或權限
- Invite user 或管理成員若不屬於 MVP，標成 disabled 或 future，不要讓畫面暗示已完整支援企業管理。

---

## 3. 需要新增或調整的畫面

請更新 `docs/design/README.md`，並視需要新增或調整下列 HTML 設計檔。

### 3.1 Registration / Trial Start

新增建議檔名：

`docs/design/register.html`

目的：

- 支援試用 SaaS 註冊。
- 建立初始使用者。
- 引導使用者建立或選擇 organization/product。

必要 UI：

- Email
- Password
- Display name
- Organization name
- Product name
- Primary action: `Create trial account`
- Secondary action: `Already have an account? Sign in`

狀態：

- idle
- submitting
- validation error
- account already exists
- success -> 前往 onboarding 或主畫面

### 3.2 Organization / Product Context

可新增設計檔或整合到 app shell spec。

建議：

`docs/design/workspace_context.html`

目的：

- 定義 app shell 中 organization/product selector 或 context pill。
- 保證所有 private screens 都能看見目前 scope。

必要 UI：

- Organization label
- Product label
- Selector 或 read-only pill
- Scope change confirmation，若切換會改變文件列表與 RAG 查詢範圍

### 3.3 BYOK Settings

可整合到：

`docs/design/personal_settings.html`

也可以新增：

`docs/design/byok_settings.html`

目的：

- 讓使用者輸入、測試、移除 OpenAI API key。
- 清楚說明 key 不由後端保存。
- 清楚說明 key 會在模型相關請求中由前端送出。

必要 UI：

- Secure text field: `OpenAI API key`
- Toggle: show/hide key
- Button: `Test key`
- Button: `Remove key`
- Status: not configured / ready / invalid / quota issue / request failed
- Explanation block: 後端不保存 key、何時傳送、如何停止使用
- Persistence choice UI，若產品決定讓使用者選擇保存策略

如果保存策略尚未確認，請在設計中保留中性提示，不要假設一定使用 local storage。

### 3.4 Missing Key State

Issue Trace Search 和 File Upload 需要補 key 未設定狀態。

必要 UI：

- 當使用者尚未設定 OpenAI API key 時，chat composer 或 upload indexing step 應提示需要設定 key。
- 提供前往 settings 的 action。
- 不要暗示平台會使用共享 key。

建議文案：

`Add your OpenAI API key to run indexing and answers. The server does not store your key.`

---

## 4. 既有畫面調整要求

### 4.1 Login

請調整：

- 增加 `Create trial account` 或 `Start trial`。
- 保留既有 sign-in failure state。
- 若登入後沒有 organization/product，導向 registration/onboarding flow。

### 4.2 Personal Settings

請新增卡片：

`Model Access`

內容：

- OpenAI API key field
- BYOK 說明
- key status
- test/remove actions
- front-end persistence explanation

不要把 key 表示為 SSO 或 workspace admin 管理項目。這是使用者自帶 key。

### 4.3 File Upload

請調整：

- Header 或 drop zone 顯示 organization/product scope。
- Queue 中 indexing 階段若 key 未設定，顯示 blocked state。
- blocked state 提供 `Add API key` action。
- 文案不要提到 ChromaDB，但要說明文件會索引到目前使用者的 private retrieval space。

### 4.4 File List

請調整：

- Header 顯示目前 organization/product。
- 空狀態說明目前 scope 尚無文件。
- 文件 row metadata 可顯示 product 或 scope tag，若畫面不擁擠。

### 4.5 Issue Trace Search

請調整：

- Header 顯示目前 organization/product。
- Model badge 或 status 區域顯示 BYOK ready / key required。
- Composer disabled state：key missing。
- No results state 應說明是目前 scope 沒有相關 indexed files。
- Answer citations 仍維持原有引用與 trace tree 設計。

### 4.6 User Management

請調整：

- 明確標示此畫面管理的是目前 organization/product scope。
- 若 invite、role management、admin 權限不屬於 MVP，使用 disabled state 或 future badge。
- 不要設計完整企業級 admin console，除非另有 objective。

---

## 5. 文案要求

介面主要語言延續既有設計：English UI。

可使用下列英文文案方向：

- `Organization`
- `Product`
- `Current scope`
- `Model Access`
- `Bring your own OpenAI API key`
- `Your key is sent only with model requests from this browser.`
- `The server does not store your OpenAI API key.`
- `Remove the key to stop model requests from this browser.`
- `Add your OpenAI API key to index files and generate answers.`
- `Results are limited to the current organization and product.`
- `Your retrieval space is isolated from other users.`

請避免：

- 暗示平台保存或代管 OpenAI API key。
- 暗示平台提供共享 OpenAI key。
- 使用過度保證的安全文案，例如 "completely safe"、"impossible to leak"。
- 把 MVP 描述成完整 enterprise tenant management。

---

## 6. 視覺與互動限制

請沿用 `docs/design/README.md` 的既有設計系統：

- 既有色彩 token
- 既有 app shell
- 既有 card、segmented control、alert banner、badge、pill、button、text field
- English UI text
- No emoji
- 不新增與既有風格不一致的 marketing landing page

新增 UI 應偏向操作型 SaaS 介面，不要做成宣傳頁。

---

## 7. Claude Design 輸出要求

請輸出更新後的 `docs/design/` 設計檔，至少包含：

- 更新 `docs/design/README.md`
- 更新 `docs/design/login.html`
- 更新 `docs/design/personal_settings.html`
- 更新 `docs/design/file_upload.html`
- 更新 `docs/design/file_list.html`
- 更新 `docs/design/issue_trace_search.html`
- 更新 `docs/design/user_management.html`，若保留此畫面
- 新增 `docs/design/register.html`
- 視需要新增 `docs/design/workspace_context.html` 或 `docs/design/byok_settings.html`

每個新增或調整的畫面都需要包含：

- 正常狀態
- 缺少 key 狀態，若該畫面需要模型能力
- organization/product scope 顯示
- 主要互動按鈕
- 錯誤或 blocked state
- 對應的資料契約摘要

---

## 8. 驗收條件

Claude Design 調整完成後，應符合以下條件：

- [ ] 設計包含 trial registration flow。
- [ ] 所有 private screens 都能看見目前 organization/product scope。
- [ ] Personal Settings 或獨立 settings 畫面包含 BYOK 設定。
- [ ] BYOK 文案明確說明後端不保存使用者 OpenAI API key。
- [ ] 模型相關畫面有 key missing / invalid / quota issue 狀態。
- [ ] File Upload 與 Issue Trace Search 不會暗示平台使用共享 OpenAI key。
- [ ] RAG 結果與文件列表文案明確受目前 organization/product scope 限制。
- [ ] 設計沒有把 MVP 誤表達為完整企業級 tenant、billing、audit 或 admin console。
- [ ] 設計風格與現有 `docs/design/README.md` token 和 app shell 一致。
