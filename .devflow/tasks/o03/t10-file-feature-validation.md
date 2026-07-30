# 任務：完成檔案功能驗證與文件

**識別碼：** o03/t10-file-feature-validation
**檔案：** `.devflow/tasks/o03/t10-file-feature-validation.md`
**Objective 參考：** `.devflow/objective/o03-file-upload-and-list.md`
**相依任務：** `o03/t09-file-flow-integration`
**複雜度：** L
**預估時間：** 1 天
**狀態：** pending
**UI 設計參考：** `.devflow/design/README.md`, `.devflow/design/File Upload.html`, `.devflow/design/File List.html`

## 1. 目的

完成 Objective 全項 quality gate、並行與大檔效能、安全、視覺、瀏覽器及無障礙驗證，更新 English docs 並建立 evidence。

## 2. 邊界

### 範圍內

- backend/frontend/unit/integration/E2E、5 檔並行及 20 MB 邊界。
- light/dark、responsive、Chrome/Edge、token、motion 與 accessibility review。

### 範圍外

- 正式 production load test、OCR、刪除/下載/詳情與新功能。

## 3. 必須／不得

### 必須

- `docs/` 新增或修改文件一律使用 English。
- evidence 必須逐項對應 Objective success criteria 與可重現指令。

### 不得

- 未通過必要 gate 就標記 Objective completed。
- 以人工口頭確認取代可自動化的測試證據。

## 4. 輸入

| 工件               | 來源                             |
| ------------------ | -------------------------------- |
| Integrated feature | `o03/t09-file-flow-integration`  |
| Design acceptance  | `.devflow/design/README.md` §8–9 |

## 5. 輸出

| 工件                    | 路徑                                                |
| ----------------------- | --------------------------------------------------- |
| Validation tests/report | `src/backend/`, `src/frontend/`, `tests/`           |
| Evidence                | `.devflow/evidence/o03-e01-file-upload-and-list.md` |
| Documentation           | `docs/`                                             |

## 6. 驗收標準

- [ ] 所有 automated quality gates 與 deterministic E2E 通過。
- [ ] 並行、20 MB boundary、SSE cleanup、owner isolation 及 failure rollback 有證據。
- [ ] 兩頁 light/dark、responsive、Chrome/Edge、keyboard、contrast 與 design checklist 通過。
- [ ] English docs 與繁體中文 evidence 可由新 session 重現驗證。

## 7. 測試計畫

```text
run full backend quality gate
run full frontend quality gate and E2E
run performance, security, browser and visual checks
```

## 8. 備註

完成後更新 Objective、task 與 status 狀態。
