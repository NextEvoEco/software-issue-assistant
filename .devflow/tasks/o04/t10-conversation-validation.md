# 任務：完成對話功能驗證與 Evidence

**識別碼：** o04/t10-conversation-validation
**檔案：** `.devflow/tasks/o04/t10-conversation-validation.md`
**Objective 參考：** `.devflow/objective/o04-issue-trace-conversation.md`
**相依任務：** `o04/t09-conversation-integration`
**複雜度：** L
**預估時間：** 1 天
**狀態：** pending
**UI 設計參考：** `.devflow/design/README.md`, `.devflow/design/Issue Trace Search.html`

## 1. 目的

完成 Objective 的 quality、security、performance、visual、browser、responsive
與 accessibility gates，更新 English docs 並建立可重現 evidence。

## 2. 邊界

### 範圍內

- backend/frontend/unit/integration/E2E 與 grounding regression。
- Chrome/Edge、light/dark、responsive、keyboard、WCAG 2.1 AA 與 design review。

### 範圍外

- production load test、g05、adaptive ranking 與新功能。

## 3. 必須／不得

### 必須

- evidence 逐項對應 Objective success criteria 與實際測試結果。
- `docs/` 新增或修改文件一律使用 English。

### 不得

- 未通過必要 gates 就標記 Objective completed。
- 把 excluded g05 UI 視為設計驗收缺漏。

## 4. 輸入

| 工件                    | 來源                                                                   |
| ----------------------- | ---------------------------------------------------------------------- |
| Integrated conversation | `o04/t09-conversation-integration`                                     |
| Design acceptance       | `.devflow/design/README.md`, `.devflow/design/Issue Trace Search.html` |

## 5. 輸出

| 工件             | 路徑                                                    |
| ---------------- | ------------------------------------------------------- |
| Validation/tests | `src/backend/`, `src/frontend/`, `tests/`               |
| Evidence         | `.devflow/evidence/o04/e01-issue-trace-conversation.md` |
| Documentation    | `docs/`                                                 |

## 6. 驗收標準

- [ ] deterministic quality gates 與四種 response E2E 全部通過。
- [ ] evidence grounding、owner isolation、stateless history、cancel/cleanup 有證據。
- [ ] light/dark、responsive、Chrome/Edge、keyboard、contrast 與 design checks 通過。
- [ ] g05 exclusion audit、English docs 與繁體中文 evidence 完成。

## 7. 測試計畫

```text
run full backend quality gate
run full frontend quality gate and E2E
run security, performance, browser, visual and accessibility checks
```

## 8. 備註

完成後才更新 Objective 與 status 為 completed。
