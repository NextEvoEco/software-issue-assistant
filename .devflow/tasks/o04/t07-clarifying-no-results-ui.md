# 任務：實作澄清與無結果 UI

**識別碼：** o04/t07-clarifying-no-results-ui
**檔案：** `.devflow/tasks/o04/t07-clarifying-no-results-ui.md`
**Objective 參考：** `.devflow/objective/o04-issue-trace-conversation.md`
**相依任務：** `o04/t06-chat-ui-foundation`
**複雜度：** M
**預估時間：** 1 天
**狀態：** pending
**UI 設計參考：** `.devflow/design/README.md`, `.devflow/design/Issue Trace Search.html`

## 1. 目的

完成 `clarifying` interview card 與 `no_results` empty state，包含多輪回答、
Upload files 與 Rephrase query 動作。

## 2. 邊界

### 範圍內

- amber clarification card、編號問題、後續輸入。
- dashed no-results card、`/files/upload` navigation 與 composer refocus/clear。

### 範圍外

- 正常/低信心 Trace card、feedback 與 New Issue。

## 3. 必須／不得

### 必須

- UI 僅依 response type 選擇模板。
- Rephrase query 回到可輸入狀態；Upload files 正確導航。

### 不得

- 在 no-results 狀態顯示合成答案。
- 在 clarification card 內自行產生 backend 未提供的問題。

## 4. 輸入

| 工件            | 來源                                      |
| --------------- | ----------------------------------------- |
| Chat foundation | `o04/t06-chat-ui-foundation`              |
| States design   | `.devflow/design/Issue Trace Search.html` |

## 5. 輸出

| 工件                     | 路徑            |
| ------------------------ | --------------- |
| State cards/interactions | `src/frontend/` |
| UI tests                 | `src/frontend/` |

## 6. 驗收標準

- [ ] clarification 與 no-results 的 layout、tokens、copy hierarchy 符合設計。
- [ ] 多輪 clarification、Upload files、Rephrase query 與 keyboard flow 通過。
- [ ] light/dark、mobile/tablet/desktop、focus 與 contrast checks 通過。

## 7. 測試計畫

```text
npm test -- clarifying no-results
manual design and accessibility comparison
```

## 8. 備註

不顯示 rating panel。
