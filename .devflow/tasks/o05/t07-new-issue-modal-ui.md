# 任務：實作 New Issue Modal UI

**識別碼：** o05/t07-new-issue-modal-ui
**檔案：** `.devflow/tasks/o05/t07-new-issue-modal-ui.md`
**Objective 參考：** `.devflow/objective/o05-knowledge-feedback.md`
**相依任務：** `o05/t05-feedback-ui-foundation`
**複雜度：** L
**預估時間：** 1.5 天
**狀態：** completed
**UI 設計參考：** `.devflow/design/README.md`, `.devflow/design/Issue Trace Search.html`

## 1. 目的

依設計完成 supported answer 的 New Issue 入口、640px modal、metadata grid、
固定 13 fields、source/evidence 顯示、create lifecycle 與 success toast。

## 2. 邊界

### 範圍內

- preview load、editable fields、read-only source、validation、cancel/create。
- fixed header、scrolling body、fixed footer、focus trap、Esc 與 focus restore。

### 範圍外

- issue list/detail、approval workflow 與外部 ticket integration。

## 3. 必須／不得

### 必須

- modal 預填當前 answer/query/13 fields，evidence links 始終保留。
- success 顯示 stable issue ID toast 並關閉 modal。

### 不得

- 讓 client 編輯 source reference 或偽造 evidence。
- 在 clarifying/no-results 顯示 New Issue。

## 4. 輸入

| 工件                      | 來源                                      |
| ------------------------- | ----------------------------------------- |
| Feedback/issue foundation | `o05/t05-feedback-ui-foundation`          |
| Modal design              | `.devflow/design/Issue Trace Search.html` |

## 5. 輸出

| 工件                   | 路徑            |
| ---------------------- | --------------- |
| Modal/toast components | `src/frontend/` |
| UI tests               | `src/frontend/` |

## 6. 驗收標準

- [x] metadata、13 fields、source、footer count、actions 與 toast 符合設計。
- [x] preview、edit、validation、cancel、create、error、retry 流程通過。
- [x] focus trap、Esc、focus restore、light/dark、responsive 與 contrast 通過。
- [x] duplicate click 只建立一個 issue，成功畫面顯示 backend stable ID。

## 7. 測試計畫

```text
npm test -- NewIssue
npm run lint
npm run build
manual modal, responsive and accessibility comparison
```

## 8. 備註

Modal sibling spacing 必須使用 flex/grid `gap`。
