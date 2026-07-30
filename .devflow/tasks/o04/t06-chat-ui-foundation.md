# 任務：建立對話 UI 基礎

**識別碼：** o04/t06-chat-ui-foundation
**檔案：** `.devflow/tasks/o04/t06-chat-ui-foundation.md`
**Objective 參考：** `.devflow/objective/o04-issue-trace-conversation.md`
**相依任務：** `o04/t01-conversation-contract`, `o04/t05-conversation-api-streaming`
**複雜度：** L
**預估時間：** 1.5 天
**狀態：** pending
**UI 設計參考：** `.devflow/design/README.md`, `.devflow/design/Issue Trace Search.html`

## 1. 目的

依設計建立 private `/` app shell、sticky header、scrolling messages、sticky composer、
frontend session context、stream state 與 route/session integration。

## 2. 邊界

### 範圍內

- query input、submit、message state、typing/streaming、cancel、retry 與 autoscroll。
- current-session context 組裝、unmount cleanup、light/dark、responsive。

### 範圍外

- 特定 response cards、rating、feedback 與 New Issue。

## 3. 必須／不得

### 必須

- frontend 送出必要 context，但不得假設 backend 已保存 history。
- icon-only controls 具 label、focus，composer 可完整鍵盤操作。

### 不得

- 在 browser persistent storage 保存敏感完整對話，除非另有確認。
- 新增設計未定義的 entrance animation 或 visual pattern。

## 4. 輸入

| 工件          | 來源                                      |
| ------------- | ----------------------------------------- |
| API/contracts | `o04/t01`, `o04/t05`                      |
| Screen design | `.devflow/design/Issue Trace Search.html` |

## 5. 輸出

| 工件                   | 路徑            |
| ---------------------- | --------------- |
| Chat page/state/client | `src/frontend/` |
| Component/hook tests   | `src/frontend/` |

## 6. 驗收標準

- [ ] shell、header、message area、composer 與 route active state 符合設計。
- [ ] submit、stream、cancel、retry、error、autoscroll 及 cleanup 流程可測試。
- [ ] session context 可隨多輪請求送出，reload 後不依賴 backend history。

## 7. 測試計畫

```text
npm test -- chat-foundation
npm run lint
npm run build
manual responsive and keyboard check
```

## 8. 備註

所有 sibling spacing 使用 flex/grid `gap`。
