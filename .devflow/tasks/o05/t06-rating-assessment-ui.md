# 任務：實作 Rating 與 Assessment UI

**識別碼：** o05/t06-rating-assessment-ui
**檔案：** `.devflow/tasks/o05/t06-rating-assessment-ui.md`
**Objective 參考：** `.devflow/objective/o05-knowledge-feedback.md`
**相依任務：** `o05/t05-feedback-ui-foundation`
**複雜度：** L
**預估時間：** 1.5 天
**狀態：** completed
**UI 設計參考：** `.devflow/design/README.md`, `.devflow/design/Issue Trace Search.html`

## 1. 目的

依設計完成 supported answer 的 rating panel、half-star 1–10、comment counter、
六種 tags、submit/thank-you states，以及 assessment donut、五維 bars 與 notes。

## 2. 邊界

### 範圍內

- hover/keyboard rating、validation、submitting/error/success。
- assessment pending/success/failure/retry visualization。

### 範圍外

- New Issue modal、retrieval learning 與 g04 answer UI 重構。

## 3. 必須／不得

### 必須

- 無 rating 時 Submit disabled；comment counter 不得超過 500。
- panel 僅出現在 supported answer，自評只顯示 backend result。

### 不得

- 在 clarifying/no-results 顯示 panel。
- 使用 emoji、未定義 icon、raw hex 或自訂 entrance animation。

## 4. 輸入

| 工件               | 來源                                      |
| ------------------ | ----------------------------------------- |
| Feedback state/API | `o05/t05-feedback-ui-foundation`          |
| Panel design       | `.devflow/design/Issue Trace Search.html` |

## 5. 輸出

| 工件                         | 路徑            |
| ---------------------------- | --------------- |
| Rating/assessment components | `src/frontend/` |
| UI tests                     | `src/frontend/` |

## 6. 驗收標準

- [x] rating、tags、comment、counter、disabled、error 與 thank-you 符合設計。
- [x] overall donut、五維 bars、notes 與 assessment states 正確。
- [x] mouse、half-star、keyboard、focus、light/dark、responsive 及 contrast 通過。
- [x] clarifying/no-results DOM tests 證明 panel 不存在。

## 7. 測試計畫

```text
npm test -- rating assessment
npm run lint
npm run build
manual design and accessibility comparison
```

## 8. 備註

AI assessment 不得在 answer 初次呈現時預先觸發。
