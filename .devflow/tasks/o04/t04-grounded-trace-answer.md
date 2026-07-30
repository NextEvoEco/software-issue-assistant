# 任務：組裝 Grounded Trace Answer

**識別碼：** o04/t04-grounded-trace-answer
**檔案：** `.devflow/tasks/o04/t04-grounded-trace-answer.md`
**Objective 參考：** `.devflow/objective/o04-issue-trace-conversation.md`
**相依任務：** `o04/t03-evidence-retrieval`
**複雜度：** L
**預估時間：** 2 天
**狀態：** pending
**UI 設計參考：** `.devflow/design/README.md`, `.devflow/design/Issue Trace Search.html`

## 1. 目的

把 retrieved evidence 組裝為固定三群、13 欄位的結構化答案，並安全產生
normal、low-confidence 或 no-results response。

## 2. 邊界

### 範圍內

- grounded generation、citation binding、empty fields、summary 與 confidence result。
- no-results refusal 與低信心 warning signal。

### 範圍外

- rating、AI self-assessment、feedback、New Issue 與 UI。

## 3. 必須／不得

### 必須

- 每項非空 claim 可追溯到至少一筆 retrieved evidence。
- 無 evidence 時保留空欄位；整體無結果時不得合成答案。

### 不得

- 改變固定欄位順序或隱藏缺少資訊。
- 輸出 chain-of-thought、credential 或內部 prompt。

## 4. 輸入

| 工件                | 來源                            |
| ------------------- | ------------------------------- |
| Evidence candidates | `o04/t03-evidence-retrieval`    |
| Response contract   | `o04/t01-conversation-contract` |

## 5. 輸出

| 工件                    | 路徑                                |
| ----------------------- | ----------------------------------- |
| Answer assembly service | `src/backend/`                      |
| Grounding tests         | `src/backend/tests/`, `tests/data/` |

## 6. 驗收標準

- [ ] 13 欄位順序、empty placeholders、sources 與 citations 符合 contract。
- [ ] normal、low-confidence 及 no-results 判定由 backend 輸出。
- [ ] unsupported claim、citation mismatch 與 prompt injection fixtures 不會產生未支持答案。

## 7. 測試計畫

```text
pytest answer assembly, grounding and safety tests
```

## 8. 備註

frontend 不得重算或覆寫本服務的 confidence/type。
