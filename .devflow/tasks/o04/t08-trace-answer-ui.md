# 任務：實作 Trace Answer UI

**識別碼：** o04/t08-trace-answer-ui
**檔案：** `.devflow/tasks/o04/t08-trace-answer-ui.md`
**Objective 參考：** `.devflow/objective/o04-issue-trace-conversation.md`
**相依任務：** `o04/t06-chat-ui-foundation`
**複雜度：** L
**預估時間：** 2 天
**狀態：** pending
**UI 設計參考：** `.devflow/design/README.md`, `.devflow/design/Issue Trace Search.html`

## 1. 目的

完成 normal 與 low-confidence result cards、sources、summary、固定 Trace tree、
citations、confidence/similarity badges 及 expand/collapse interactions。

## 2. 邊界

### 範圍內

- 三群、13 欄位、0..n entries、empty placeholder 與 source locator。
- low-confidence warning 與預設收合狀態。

### 範圍外

- rating panel、AI self-assessment、New Issue modal 與 frontend confidence logic。

## 3. 必須／不得

### 必須

- 固定欄位分類與順序由 backend payload 渲染，空欄位保持可見。
- lowConfidence 顯示 warning 且 trace 預設收合。

### 不得

- 隱藏 citations、改寫 evidence 或重新計算 confidence/similarity。
- 實作 Objective 排除的 g05 UI。

## 4. 輸入

| 工件            | 來源                                      |
| --------------- | ----------------------------------------- |
| Chat foundation | `o04/t06-chat-ui-foundation`              |
| Result design   | `.devflow/design/Issue Trace Search.html` |

## 5. 輸出

| 工件                    | 路徑            |
| ----------------------- | --------------- |
| Result/trace components | `src/frontend/` |
| UI tests                | `src/frontend/` |

## 6. 驗收標準

- [ ] normal 與 low-confidence variants 符合設計且僅由 payload 決定。
- [ ] 13 欄位、multiple entries、empty placeholders、sources、citations 與 badges 完整。
- [ ] expand/collapse、responsive、light/dark、keyboard、focus 與 contrast checks 通過。
- [ ] DOM/component tests 證明 rating、assessment 及 New Issue 不存在。

## 7. 測試計畫

```text
npm test -- trace-answer
npm run lint
npm run build
manual design and accessibility comparison
```

## 8. 備註

mockup 中的下游 feedback 區塊不得作為本任務實作參考。
