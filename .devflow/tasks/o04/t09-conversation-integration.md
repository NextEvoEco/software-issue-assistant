# 任務：整合 Issue Trace Conversation

**識別碼：** o04/t09-conversation-integration
**檔案：** `.devflow/tasks/o04/t09-conversation-integration.md`
**Objective 參考：** `.devflow/objective/o04-issue-trace-conversation.md`
**相依任務：** `o04/t05-conversation-api-streaming`, `o04/t07-clarifying-no-results-ui`, `o04/t08-trace-answer-ui`
**複雜度：** L
**預估時間：** 2 天
**狀態：** 進行中（backend 基礎整合完成，E2E/四狀態/恢復流程待補）
**UI 設計參考：** `.devflow/design/README.md`, `.devflow/design/Issue Trace Search.html`

## 1. 目的

以真實 local API、索引 fixtures 與 authenticated session 完成 clarification 到
retrieval/answer 的多輪流程及四種 UI 狀態整合。

## 2. 邊界

### 範圍內

- multi-turn context、stream/cancel/retry、owner isolation 與 route/session integration。
- normal、low-confidence、no-results、partial/empty fields。

### 範圍外

- paid provider evaluation、production deployment 與 g05 功能。

## 3. 必須／不得

### 必須

- E2E 使用 deterministic documents/segments 並驗證實際 citations。
- reload/new session 行為證明 backend 未保存個人 history。

### 不得

- 以 frontend mocks 取代必要的 backend integration。
- 為通過測試而放寬 evidence 或 ownership 規則。

## 4. 輸入

| 工件                 | 來源                                 |
| -------------------- | ------------------------------------ |
| Backend conversation | `o04/t05-conversation-api-streaming` |
| Response UIs         | `o04/t07`, `o04/t08`                 |
| Indexed fixtures     | o03                                  |

## 5. 輸出

| 工件                  | 路徑                                      |
| --------------------- | ----------------------------------------- |
| Integration/E2E tests | `src/backend/`, `src/frontend/`, `tests/` |
| Fixtures              | `tests/data/`                             |

## 6. 驗收標準

- [ ] incomplete query → clarification → sufficient context → grounded answer 流程通過；
      目前最後結果允許 answer 或 no-results，未保證 grounded answer。
- [ ] normal、low-confidence、no-results、cancel、retry 與 error flows 通過；
      尚無 frontend E2E，backend 也未分別覆蓋這些流程。
- [ ] cross-user evidence leakage、unsupported claim 與 stateless-history tests 通過；
      cross-user 通過，unsupported claim 缺少，stateless 只檢查 table 名稱。

## 7. 測試計畫

```text
run backend integration suite
run frontend E2E suite
run local Docker Compose smoke flow
```

## 8. 備註

所有 fixtures 固定放在 `tests/data/`。

### 2026-07-31 驗收檢核

- 執行 `python -m pytest tests/integration/test_conversation_flow.py -q`：
  3 passed。
- 直接執行 `python scripts/validate_conversation_local.py` 失敗：
  `ModuleNotFoundError: app`；從 backend 目錄以
  `python -m scripts.validate_conversation_local` 可執行並回報成功，但實際結果
  是 `no_results`。
- incomplete → clarification 測試存在，但第二次 request assertion 接受
  `Software Issue Assistant` 或 `no_results`；因此即使 retrieval/grounded answer
  失效仍會通過，未達「sufficient context → grounded answer」標準。
- answer 分支才驗證 citation，若回 no-results 整段 citation assertion 被跳過；
  normal 與 no-results 沒有拆成 deterministic tests，low-confidence 未覆蓋。
- 沒有 frontend E2E runner/spec；現有 frontend 測試都是 component/reducer
  mocks，沒有以真實 local API 驗證登入、route、composer、stream 與四種 UI。
- 沒有 cancel、retry、timeout、disconnect、service error 或 reload/new-session
  browser flow；也沒有 Docker Compose 檔案可執行 smoke flow。
- cross-user ready/indexed evidence 回 `no_results` 的反例通過，owner isolation
  有 backend integration evidence。
- 沒有 fabricated/orphan vector、citation mismatch、prompt injection 或其他
  unsupported claim 的整合反例；t03/t04 已發現此類底層缺口。
- stateless 測試只確認 SQLAlchemy metadata 無 `conversations` 與
  `conversation_messages`，未監測 request 前後 database writes，也沒有 reload/
  new session 的 frontend 證據。
- integration document/segment 內容直接 hard-code 在 test，沒有讀取
  `tests/data/conversation_complete_query.txt`；不符合本任務 fixtures 固定於
  `tests/data/` 的備註。
- local validation 沒有 seed deterministic evidence，且接受 clarifying、answer
  或 no-results 任一類型，無法作為 grounded smoke gate。
- 實作證據：`.devflow/evidence/o04/e09-conversation-integration.md`。
