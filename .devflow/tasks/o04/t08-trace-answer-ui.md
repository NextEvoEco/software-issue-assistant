# 任務：實作 Trace Answer UI

**識別碼：** o04/t08-trace-answer-ui
**檔案：** `.devflow/tasks/o04/t08-trace-answer-ui.md`
**Objective 參考：** `.devflow/objective/o04-issue-trace-conversation.md`
**相依任務：** `o04/t06-chat-ui-foundation`
**複雜度：** L
**預估時間：** 2 天
**狀態：** 進行中（基本 Trace card 完成，citation、設計與 a11y 驗收待補）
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

- [ ] normal 與 low-confidence variants 符合設計且僅由 payload 決定；payload
      rendering 與 warning 存在，但 tokens、accent 與版面尚未完全符合設計。
- [ ] 13 欄位、multiple entries、empty placeholders、sources、citations 與 badges
      完整；欄位/empty/badges 可渲染，但 locator/excerpt citation 未顯示，
      multiple entries 與 DOM 順序未測。
- [ ] expand/collapse、responsive、light/dark、keyboard、focus 與 contrast checks
      通過；基本 toggle click 與單一 mobile grid rule 存在，其餘未驗收。
- [ ] DOM/component tests 證明 rating、assessment 及 New Issue 不存在；目前只檢查
      `Submit Feedback` 與 `New Issue` 文案，未完整檢查 rating/assessment UI。

## 7. 測試計畫

```text
npm test -- trace-answer
npm run lint
npm run build
manual design and accessibility comparison
```

## 8. 備註

mockup 中的下游 feedback 區塊不得作為本任務實作參考。

### 2026-07-31 驗收檢核

- 執行
  `npm.cmd test -- --run src/components/chat/__tests__/trace-answer.test.tsx`：
  2 passed。
- 執行 `npm.cmd run build`：通過。
- 執行 `npm.cmd run lint`：失敗；ESLint 找不到 configuration file。
- normal/low-confidence template 由 backend `response.lowConfidence` 決定；
  reducer 對 low-confidence 預設收合，component 顯示 warning，frontend 未重新
  計算 confidence。
- component 會依 payload 順序迭代 sections/fields，並顯示 filename、entry value、
  Conf/Sim 及 empty placeholder；但測試只以常數陣列長度確認 13 欄位，沒有
  assertion 實際 DOM 的三群/13 欄順序。
- fixture 只有一筆 solution entry，未驗證同欄 0..n multiple entries、重複 key、
  長內容或多來源。
- `entry.citation` 的 segment/file ID、fieldType、excerpt、page/line locator 完全
  沒有 render；使用者只看到 `sourceFileName`，違反不得隱藏 citations 與
  source locator 的任務要求。
- Conf/Sim 直接使用 entry values 格式化百分比，沒有自行計算；但測試未斷言
  badge 內容或確認 citation confidence/similarity 一致性。
- 對照 `.devflow/design/README.md` 與 `Issue Trace Search.html`：基本 source
  tags、summary、toggle、三群 tree 形狀存在；resolution accent 卻使用 raw
  `#2f9e44` 綠色，而設計指定 `accent.resolution #c2410c`；warning light/dark
  也使用 raw literals，未遵守 token-only/full token swap。
- toggle 有 `aria-expanded` 且 click 測試通過，但沒有 keyboard/focus-visible
  test；responsive 只有 720px entry grid，未完成 tablet/desktop、dark、
  Chrome/Edge、focus、contrast 或 visual comparison。
- g05 test 只確認 `Submit Feedback` 與 `New Issue` 不存在；未查詢 rating、
  assessment、stars、comment/tags 等控件或 component tree。
- 實作證據：`.devflow/evidence/o04/e08-trace-answer-ui.md`。
