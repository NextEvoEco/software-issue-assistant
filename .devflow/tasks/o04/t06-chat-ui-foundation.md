# 任務：建立對話 UI 基礎

**識別碼：** o04/t06-chat-ui-foundation
**檔案：** `.devflow/tasks/o04/t06-chat-ui-foundation.md`
**Objective 參考：** `.devflow/objective/o04-issue-trace-conversation.md`
**相依任務：** `o04/t01-conversation-contract`, `o04/t05-conversation-api-streaming`
**複雜度：** L
**預估時間：** 1.5 天
**狀態：** 進行中（基本頁面與 session state 完成，private/stream/cancel/UI 驗收待補）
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

- [ ] shell、header、message area、composer 與 route active state 符合設計；
      基本區塊與 active route 已存在，但 `/` 無 private guard、sidebar icon 與
      composer/header 細節未符合設計 contract。
- [ ] submit、stream、cancel、retry、error、autoscroll 及 cleanup 流程可測試；
      目前只測 reducer lifecycle，未測 hook/page，且 cancel/cleanup 不會中止 request。
- [x] session context 可隨多輪請求送出，reload 後不依賴 backend history。

## 7. 測試計畫

```text
npm test -- chat-foundation
npm run lint
npm run build
manual responsive and keyboard check
```

## 8. 備註

所有 sibling spacing 使用 flex/grid `gap`。

### 2026-07-31 驗收檢核

- 執行
  `npm.cmd test -- --run src/features/chat/__tests__/chat-foundation.test.ts`：
  2 passed。
- 執行 `npm.cmd run build`：通過。
- 執行 `npm.cmd run lint`：失敗；ESLint 找不到 configuration file。
- `App.tsx` 直接把 `/` 放在 `AppShell` 下，沒有 token/session route guard 或
  unauthenticated redirect，未達 private route 要求。
- `useChatSession.submit()` 使用 JSON `postChat()`，完全沒有呼叫現有
  `streamChat()`；`streaming` 只是 request loading flag，未處理 status/delta/
  result/error/cancelled/done events。
- `cancel()` 只設定 ref 與 UI state，沒有 AbortController，也不會停止 fetch；
  unmount cleanup 同樣只忽略 response，不會取消網路工作。Cancel 後 ref 保持
  `true`，一般新 submit 的結果也會被忽略，只有 retry 會重設。
- 現有 2 個測試只直接測 reducer 的 basic lifecycle 與 low-confidence 預設收合；
  submit、API payload、stream、cancel、retry、error、autoscroll、unmount cleanup、
  Enter/Shift+Enter 與 focus 都沒有 component/hook 測試。
- `toRequestMessages()` 將 session user/assistant messages 組入 request，state 未寫入
  localStorage/sessionStorage，reload 後重新建立 session，符合不依賴 backend
  history 的要求。
- 對照 `.devflow/design/README.md` 與 `Issue Trace Search.html`：52px shell、
  sticky header/messages/composer 與 route active 基礎存在；但 sidebar 使用
  `C/F/U` 文字而非 inline SVG，composer 缺少設計中的 icon/counter/disclaimer，
  typing indicator 不是三點 blink，且 CSS 使用 `#b42318`、`#fff` raw colors，
  違反 token-only 規則。
- 只有 720px padding media query，未完成 Chrome/Edge 的手動 responsive、
  keyboard、focus 與 dark theme 視覺驗收。
- 實作證據：`.devflow/evidence/o04/e06-chat-ui-foundation.md`。
