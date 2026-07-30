# 任務：實作 AI Self-assessment

**識別碼：** o05/t03-ai-self-assessment
**檔案：** `.devflow/tasks/o05/t03-ai-self-assessment.md`
**Objective 參考：** `.devflow/objective/o05-knowledge-feedback.md`
**相依任務：** `o05/t02-feedback-api`
**複雜度：** L
**預估時間：** 1.5 天
**狀態：** completed
**UI 設計參考：** `.devflow/design/Issue Trace Search.html`

## 1. 目的

在 feedback 保存後，以 background job 評估 answer 的 overall、relevance、
accuracy、completeness、traceability、actionability 與 notes，並保存結果/status。

## 2. 邊界

### 範圍內

- 結構化 evaluation、evidence-aware scoring、retry、timeout、failure status。
- assessment status/result query contract。

### 範圍外

- 主要 answer generation、retrieval weight 更新與 frontend。

## 3. 必須／不得

### 必須

- assessment 使用 answer、query、citations 與 user feedback 作為受控輸入。
- 相同 feedback/job retry 必須冪等，failure 不改寫 user feedback。

### 不得

- 將自評分數用於自動排名或知識更新。
- 暴露 chain-of-thought；notes 僅提供可顯示的簡潔評估理由。

## 4. 輸入

| 工件                  | 來源                   |
| --------------------- | ---------------------- |
| Saved feedback/answer | `o05/t02-feedback-api` |
| Provider/job baseline | technical context      |

## 5. 輸出

| 工件                      | 路徑                                |
| ------------------------- | ----------------------------------- |
| Assessment worker/service | `src/backend/`                      |
| Deterministic tests       | `src/backend/tests/`, `tests/data/` |

## 6. 驗收標準

- [x] overall、五維分數與 notes 符合 schema、範圍及 deterministic fixtures。
- [x] pending/success/failure/retry/timeout transitions 正確且冪等。
- [x] assessment execution 不阻塞原 answer 或 feedback submit response。

## 7. 測試計畫

```text
pytest assessment scoring, worker, retry and status tests
```

## 8. 備註

若背景工作或 provider 邊界缺少技術決策，先建立 technical round。
