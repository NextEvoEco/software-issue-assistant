# O04 待完成事項

**目標**：O04 Issue Trace 問答對話
**狀態**：待處理
**檢核日期**：2026-07-31
**來源**：`.devflow/objective/o04-issue-trace-conversation.md`、
`.devflow/tasks/o04/t01-t10`

---

## 說明

本清單彙整 O04 t01–t10 尚未實作、未完成、未達標或缺少驗證證據的事項。
目前 t01–t10 均為進行中，Objective 不得標示為完成。

建議依賴順序處理：

```text
T01 contract
  → T02 determination
  → T03 retrieval
  → T04 grounding
  → T05 API/streaming
  → T06 UI foundation
  → T07/T08 response UI
  → T09 integration/E2E
  → T10 final validation
```

## P0：Backend Contract、判定與 Grounding

### T01 對話與回答契約

- [ ] 明確定義四種 response states 的 discriminator 策略。
- [ ] 若保留三種 `type` 加 `lowConfidence` flag，修正 task/contract 語意並建立
      可驗證 normal 與 low-confidence 的 schema invariants。
- [ ] Backend Pydantic response models 設定 strict extra-field rejection，
      不得只依賴 endpoint 額外呼叫 `assert_no_g05_fields()`。
- [ ] Frontend runtime 驗證 API/SSE payload，不得只做 TypeScript cast。
- [ ] 建立由單一 contract/schema 產生或比對 frontend/backend enums、section
      IDs、13 field keys、stream events 與 forbidden g05 keys 的防漂移測試。
- [ ] 驗證 partial evidence、empty fields、cancel/error events 及 citation locator
      的 serialization/deserialization。

### T02 Problem Determination 與 Clarification

- [ ] Slot detection 只把使用者提供的內容視為問題事實；assistant/system 訊息不得
      直接填入 problem、symptom、version、environment 或 dependencies。
- [ ] 修正 assistant 澄清問句使尚未回答的欄位被誤判為已填入的問題。
- [ ] 將多輪 context 解析成具角色與 turn boundary 的結構，不以不分角色的全文
      keyword scan 取代事實判定。
- [ ] 建立 assistant-question-only、未回答、部分回答、重複追問與矛盾補充反例。
- [ ] 驗證 clarification 只詢問缺少欄位，已回答欄位不重問，取得最小上下文後停止。
- [ ] 擴充完整、不完整、模糊、中英日與多輪 deterministic fixtures。
- [ ] 擴充 unsupported assumptions 測試，不只檢查 `confirmed_cause`。
- [ ] 監測 SQLAlchemy session/repository writes，證明 determination 不持久化
      conversation history；不得只 monkeypatch filesystem `open()`。

### T03 Evidence Retrieval

- [ ] 查詢結果必須確認 vector record 對應到真實 database segment。
- [ ] 驗證 segment 的 owner、file ID、field type 與 ready file 完全一致。
- [ ] 交叉核對 vector record、database segment 與 file 的
      `processing_generation`，拒絕 stale generation。
- [ ] 未知／unsupported `field_type` 必須拒絕，不得改標為
      `problem_description`。
- [ ] 拒絕 orphan/fabricated vector records；locator 查不到不得保留候選。
- [ ] 驗證 duplicate suppression、limit、排序穩定性與相同分數 tie behavior。
- [ ] 建立 exact、partial、low-confidence、no-results threshold 邊界測試。
- [ ] 建立繁中、英文、日文及跨語查詢 fixtures。
- [ ] 建立 ready/not-ready、跨 owner、unsupported evidence 與 generation replacement
      的完整 security matrix。
- [ ] 以符合技術基線的 ChromaDB adapter 驗證真實 index/query，而非只驗證
      in-memory keyword overlap。

### T04 Grounded Trace Answer

- [ ] `candidates_by_field` 必須是 `all_candidates` 的一致、可驗證投影。
- [ ] 每個 entry citation 必須綁定 retrieval candidate、response source 與正確
      field key。
- [ ] 驗證 entry value、citation excerpt、segment/file IDs、locator、
      confidence/similarity 相互一致。
- [ ] summary 只能引用已通過 grounding validation 的 entries。
- [ ] 拒絕 sources 與 entry citations 不一致的答案。
- [ ] 建立 citation mismatch、missing source、wrong field、wrong excerpt、
      rogue candidate 與 unsupported claim fixtures。
- [ ] 定義 prompt-injection evidence 的分類、隔離／拒絕及安全顯示策略。
- [ ] 建立 credential/internal prompt/chain-of-thought injection fixtures，
      確認不會成為 solution 或 summary claim。
- [ ] 驗證 no-results 不合成答案，empty fields 不被隱藏，低信心由 backend
      唯一判定。

## P0：API、Streaming 與 Frontend Lifecycle

### T05 Conversation API 與 Streaming

- [ ] 分別驗證 clarifying、normal、low-confidence、no-results 的 JSON 與 SSE。
- [ ] 固定並測試 SSE status/result/error/cancelled/done event order。
- [ ] 建立 invalid role、空白、超長 query、過量 messages、malformed context tests。
- [ ] 實作 request/retrieval/generation timeout 與一致的安全 error mapping。
- [ ] 讓 disconnect/cancel 可立即取消正在 await 的 retrieval/generation，
      不只在下一個 chunk 產生後才檢查。
- [ ] 確保 cancellation/unmount/disconnect 清理 task、reader、DB session 與 resources。
- [ ] 捕捉 determination、retrieval、assembler、serialization 各階段 exception，
      並回傳一致 contract error。
- [ ] 建立 retry 成功、重複 request 不產生副作用及 timeout 後 retry tests。
- [ ] 監測 request 前後 database writes，證明沒有 conversation persistence。
- [ ] 使用 `caplog` 驗證 query、完整對話、文件內容、credential、prompt 不會進 log。
- [ ] 驗證 non-owner evidence 永不進入 JSON、SSE 或 error details。

### T06 Chat UI Foundation

- [ ] 為 `/` 建立 authenticated private route guard，未登入導向 `/login`。
- [ ] 將 `useChatSession` 接上 `streamChat()`，處理所有 SSE events。
- [ ] 以 AbortController 實作真正 cancel；取消後允許下一個新 request 正常完成。
- [ ] unmount 時 abort fetch、關閉 reader、停止 pending callbacks。
- [ ] retry 必須重送正確 query/context，不留下重複或永久 pending message。
- [ ] 建立 hook/page tests，涵蓋 submit、stream、cancel、retry、error、
      autoscroll、cleanup、Enter 與 Shift+Enter。
- [ ] 驗證 current-session context 每輪正確組裝，reload 建立新 session，
      不依賴 backend history。
- [ ] 依設計用 inline SVG 取代 sidebar `C/F/U` 文字 placeholders。
- [ ] 補齊 composer icon、字數計數、disclaimer、三點 typing indicator 與狀態 copy。
- [ ] 移除 raw colors，所有顏色只使用 design tokens。
- [ ] 移除 margin-based sibling spacing，統一使用 flex/grid + `gap`。
- [ ] 建立明確 visible focus、32/44px hit target 與 route active state tests。
- [ ] 建立 ESLint configuration，使 `npm run lint` 可執行並通過。

### T07 Clarifying 與 No-Results UI

- [ ] Clarifying card 改用 `amber.*` tokens，不使用自訂 light/dark raw colors。
- [ ] 對齊設計的 badge、左側 accent、編號問題、spacing、typography 與寬度。
- [ ] No-results 改為置中 dashed empty state，補搜尋 icon。
- [ ] 使用設計標題 `No matching cases found` 與對應說明層級。
- [ ] 驗證 Upload files 透過 router 正確導航 `/files/upload`。
- [ ] 驗證 Rephrase query 清除 composer、恢復可輸入狀態並把 focus 放回輸入框。
- [ ] 建立多輪 clarification → 使用者回答 → 再送出 → 離開 clarification 的測試。
- [ ] 建立 Tab/Enter/Space、focus-visible、screen reader labels 測試。
- [ ] 驗證 card 不自行產生問題，no-results 不顯示合成答案。

### T08 Trace Answer UI

- [ ] 顯示每筆 evidence 的 page／line locator、excerpt 或可操作 citation。
- [ ] Source tag、entry、citation 與 response sources 必須可由使用者交叉追溯。
- [ ] 建立實際 DOM 三群／13 欄位順序 assertion，不只檢查常數陣列長度。
- [ ] 建立同欄 multiple entries、多來源、long excerpt、empty/partial fields tests。
- [ ] 驗證 UI 原樣顯示 backend confidence/similarity，不重新計算。
- [ ] Resolution accent 改用 `accent.resolution #c2410c` token，不使用綠色 raw literal。
- [ ] Low-confidence warning 改用 warning tokens，完成 dark token swap。
- [ ] 驗證 normal 預設展開、low-confidence 預設收合及 toggle keyboard/focus。
- [ ] 建立完整 g05 DOM exclusion：rating、assessment、stars、comment、tags、
      Submit Feedback、New Issue 均不存在。
- [ ] 補 mobile/tablet/desktop、light/dark、長檔名與 badges wrapping 驗證。

## P0：O04 UI 多語與未翻譯內容

### 現況

- 五個 locale files 目前只有 `settings.*`、`languages.*`、`themes.*`。
- App Shell、Issue Trace Search、ClarifyingCard、NoResultsCard、
  TraceAnswerCard 均未使用 `useTranslation()`。
- O04 使用者可見文字、errors、status、buttons、ARIA labels 幾乎全部是
  hardcoded English。
- Backend `response.message` 與 clarification questions 目前也是 English；
  必須明確決定由 backend 依 locale 產生，或以穩定 code/key 交由 frontend 翻譯。

### App Shell

- [ ] 翻譯 `Main navigation` ARIA label。
- [ ] 翻譯 `Issue Trace Search`、`Files`、`Upload files` navigation labels。
- [ ] 若 icon 有 `title`／tooltip，一併翻譯並隨語系即時更新。
- [ ] 新增 private-route/session 錯誤與重新登入提示的五語文案。

### Issue Trace Search Header、Messages 與 Composer

- [ ] 翻譯頁面標題 `Issue Trace Search`。
- [ ] 翻譯副標 `Describe a support problem to retrieve grounded evidence.`。
- [ ] 翻譯 `Streaming`、`Idle` status ARIA labels。
- [ ] 翻譯初始 empty copy `Ask a support question to begin.`。
- [ ] 翻譯 `Thinking…`、request/stream/retrieval/assembly status。
- [ ] 翻譯 `Question` input label。
- [ ] 翻譯 placeholder `Describe the problem, symptoms, and version…`。
- [ ] 翻譯 `Send`、`Send question`、`Cancel`、`Cancel request`。
- [ ] 翻譯 `Retry`、`Retry last question` 與 generic request failure。
- [ ] 翻譯 `Cancelled`、stream error、timeout、unauthorized/session expired。
- [ ] 翻譯字數計數、附件／語音 accessible labels 及產品免責聲明。

### Clarifying Card

- [ ] 翻譯 `CLARIFYING` badge。
- [ ] 定義 backend clarification question 的 locale contract。
- [ ] 前端 request 帶入目前 locale，或由 backend 回傳穩定 question code +
      parameters 供 frontend 翻譯。
- [ ] 確保 backend 未提供的問題不由 frontend 擅自補寫。
- [ ] 驗證中英日長問題在 desktop/mobile 不截斷。

### No-Results Card

- [ ] 翻譯 `No matching cases found`／目前的 `No results`。
- [ ] 翻譯 no-results 說明，不直接顯示固定 English backend message。
- [ ] 翻譯 `Upload files` visible text 與 ARIA label。
- [ ] 翻譯 `Rephrase query` visible text 與 ARIA label。
- [ ] 讓 backend actions 使用穩定 action codes，frontend 自行翻譯 label。

### Trace Answer Card

- [ ] 翻譯 low-confidence warning。
- [ ] 翻譯 `Affected`、`Fixed` version pills。
- [ ] 翻譯 `Show full trace`、`Hide full trace`。
- [ ] 翻譯三群顯示名稱；API section IDs 保持穩定，不直接當作 UI 文案。
- [ ] 翻譯 13 個 field keys 的 display labels；API keys 不變。
- [ ] 翻譯 empty placeholder `No entries found in indexed files`。
- [ ] 翻譯 `Conf`、`Sim` badge labels及其 accessible descriptions。
- [ ] 翻譯 citation 的 Page、Line、Section、Excerpt、Source labels。
- [ ] 來源檔名與 evidence 原文不得翻譯；只翻譯 UI chrome。
- [ ] 依目前 locale 格式化百分比與數字，不以固定字串拼接。

### 五語資源與切換驗證

- [ ] 在 zh-TW、zh-CN、en、ja、ko 新增 `navigation.*`、`chat.*`、
      `clarification.*`、`noResults.*`、`trace.*`、`errors.*` keys。
- [ ] English locale 作為 key schema，建立五語 deep key parity test。
- [ ] 驗證不得出現 raw translation key、意外 English fallback 或空字串。
- [ ] 逐一以五個 locales render Issue Trace Search 的空白、clarifying、normal、
      low-confidence、no-results、error、cancelled states。
- [ ] 驗證切換語系不會清除 messages、input、conversationId、expandedTrace，
      也不會中止或重啟 SSE。
- [ ] 驗證切換語系後 ARIA labels、status、buttons、placeholders 與已存在 response
      chrome 立即更新。
- [ ] 定義既有 backend-generated clarification/message 在切換語系後的呈現策略。
- [ ] 驗證 reload 與重新登入套用使用者保存的 locale。
- [ ] 驗證 `<html lang>` 與目前 locale 同步。
- [ ] 建立 pseudo-locale 或長字串測試，檢查日文／韓文／中文與英文 layout。

## P1：整合、E2E、安全與 UI 驗收

### T09 Conversation Integration

- [ ] 使用 `tests/data/` deterministic fixtures，不在 test 內硬編碼全部內容。
- [ ] incomplete → clarification → sufficient → grounded answer 必須 deterministic；
      不得接受 answer/no-results 任一結果而視為通過。
- [ ] Normal、low-confidence、no-results 分別建立固定資料與 assertions。
- [ ] 驗證每個非空 claim 的真實 citation、locator、confidence、similarity。
- [ ] 建立真實 local API 的 cancel、retry、timeout、disconnect、error flows。
- [ ] 建立 fabricated/orphan/stale evidence、citation mismatch、prompt injection
      integration tests。
- [ ] 監測 database writes，證明 conversation/stateless history。
- [ ] 建立 reload/new session browser flow，證明 backend 不保存個人 history。
- [ ] 建立 frontend browser E2E，涵蓋登入、private route、composer、SSE、四種 UI。
- [ ] 建立可執行 Docker Compose，完成 frontend/backend/SQLite/ChromaDB smoke flow。
- [ ] 修正 local validation module 執行方式並 seed deterministic ready evidence。
- [ ] Local validation 必須明確驗證 grounded answer，不得接受任意 response type。

### UI Design／Accessibility／Browser

- [ ] 依 `.devflow/design/README.md` 與 `Issue Trace Search.html` 完成逐項 visual review。
- [ ] 完成 light/dark full token swap。
- [ ] 驗證 mobile、tablet、desktop layouts 與長內容。
- [ ] 驗證 Chrome 與 Edge。
- [ ] 驗證 keyboard-only、focus order、`:focus-visible`、Enter/Shift+Enter。
- [ ] 驗證 icon controls label、aria-live、status/error announcements。
- [ ] 驗證 dense controls ≥32×32、touch controls ≥44×44。
- [ ] 驗證 body text contrast ≥4.5:1、accent/control ≥3:1。
- [ ] 確認無未核准 entrance animation、gradient 或 invented icon style。
- [ ] 確認 raw colors 只存在 token definitions，sibling spacing 只用 gap。
- [ ] 建立 visual regression screenshots 與 accessibility scan evidence。

## P1：T10 Quality Gates、Evidence 與文件

- [ ] 建立 ESLint configuration 並使 frontend lint 通過。
- [ ] 清除 React Router future warnings。
- [ ] 修正 SegmentedControl/i18n tests 的 React `act(...)` warnings。
- [ ] Backend pytest、lint、type-check、coverage 全部通過並保存結果。
- [ ] Frontend test、type-check、lint、build、coverage、E2E 全部通過。
- [ ] 執行 security、grounding regression、performance 與 resource cleanup gates。
- [ ] 建立 Chrome/Edge、visual、responsive、keyboard、contrast、WCAG evidence。
- [ ] 建立完整 g05 exclusion matrix，涵蓋 schemas、JSON/SSE、routes 與 DOM。
- [ ] 建立 English `docs/issue-trace-conversation-api.md`。
- [ ] English docs 記錄 request/response/SSE contracts、auth、errors、timeouts、
      cancellation、examples、limitations 與 local validation。
- [ ] 將 `.devflow/evidence/o04/` 全部轉為繁體中文；`status.md` 維持 English。
- [ ] 每份 evidence 記錄環境、命令、實際結果、失敗、限制與驗收對應。
- [ ] 修正 e01/e10 舊有 completed/PASS 宣告與實際狀態不一致的內容。
- [ ] 所有 t01-t10 待辦完成後重新逐條驗收，再更新 Objective/status。

---

## O04 完成條件

- [ ] T01–T10 均標示已完成，沒有未勾選的必要驗收標準。
- [ ] 四種 response states 具一致 backend/frontend contract 與 deterministic tests。
- [ ] Clarification、retrieval、grounding、citation 與 owner isolation 無已知反例。
- [ ] Timeout、cancel、disconnect、retry、error 與 cleanup 具 automated evidence。
- [ ] Issue Trace Search 所有 UI chrome 與 ARIA 文案具五語翻譯。
- [ ] 五語切換不會破壞 messages、input、session、expanded state 或 SSE。
- [ ] Private route、真實 API browser E2E 與 Docker Compose smoke flow 通過。
- [ ] Light/dark、responsive、Chrome/Edge、keyboard、contrast、WCAG 與 design
      checklist 全部通過。
- [ ] Backend/frontend tests、lint、type-check、build、coverage 與 E2E 全部通過。
- [ ] English docs 與繁體中文 DevFlow evidence 可由新 session 完整重現。
- [ ] Objective、tasks、evidence、todo 與 status 狀態完全一致。
