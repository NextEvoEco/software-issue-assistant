# Intent: 檔案上傳與列表

**ID:** g03-file-upload-and-list  
**Goal Ref:** `.devflow/goal/g03-file-upload-and-list.md`  
**Design Ref:** `.devflow/design/README.md` §5.4-5.5 · `.devflow/design/File Upload.html` · `.devflow/design/File List.html`  
**Date:** 2026-07-30

---

## 1. User Need

已登入的使用者需要能夠上傳支援文件（如 PDF、Word、Markdown），觀看上傳進度與處理狀態，並在檔案列表中檢視文件、處理狀態與已解析欄位，以便為後續問答與知識回饋提供可追溯的證據來源。

---

## 2. Pain Points

- **文件管理困難：** 使用者無法追蹤已上傳文件、其處理狀態與解析結果。
- **上傳體驗不清晰：** 不知道文件何時上傳、解析、索引完成；何時可用於檢索。
- **證據可追溯性缺失：** 答案無法連回來源文件與解析片段，降低知識品質與信任度。
- **格式支援不統一：** 不清楚哪些文件格式支援、哪些會失敗，導致使用者困惑。

---

## 3. Core Functional Requirements

### 3.1 File Upload (Drag-and-Drop & Browse)

#### Drop Zone
- 顯示拖放區域，中央含圖標、主文案 + 「Browse files」按鈕
- 拖放檔案時邊框轉藍色、背景轉 Light Blue
- 支援拖放多個檔案

#### File Selection & Validation
- 允許使用者點擊「Browse files」或拖放檔案
- **前端驗證：** 檔案大小限制、支援格式（PDF、DOCX、TXT、MD 等）
- 支援的格式：PDF、DOCX、DOC、XLSX、TXT、MD；超過 20 MB 拒絕
- 驗證失敗時顯示清晰的錯誤提示

#### Upload Queue & Progress

**上傳佇列卡片結構：**
- 檔案名稱、大小、文件類型標籤
- 4 階段 Stepper：`Upload → Parsing → Indexing → Ready`
- 每個階段的狀態指示：
  - **done：** 藍色圓 + 白色勾
  - **active：** 藍色環 + Light Blue 背景 + 進度條或 spinner
  - **pending：** 灰色邊框圓 + 灰色文字
  - **ready：** 綠色圓 + 白色勾 + 可展開的已解析欄位標籤

#### Upload Process States
- **Uploading：** 顯示上傳進度百分比（0-100%）
- **Parsing：** Spinner + 「解析中」提示
- **Indexing：** Spinner + 「索引中」提示
- **Ready：** 完成標記 + 顯示已解析欄位（最多 3 個，超過時「+N」chip）
- **Error：** 錯誤狀態提示（例如解析失敗）；允許重試

#### Multiple Files Support
- 使用者可同時上傳多個檔案
- 每個檔案獨立進度顯示
- 支援批量上傳與並行處理

### 3.2 File List & Browse

#### File List Header
- 標題「File List」+ 計數 pill「N files」
- 主要按鈕「Upload Files」（icon + 標籤）→ 導航至 `/files/upload`

#### File List Rows
**每列包含：**
- 檔案類型 tile（36×42，藍色背景，文字為 MD、PDF、DOCX 等）
- 檔案名稱（13/500，藍色，可點擊以查看詳情；暫不實作詳情頁）
- 中繼資料（MIME、大小、上傳時間；11 字級、灰色）
- 狀態槽：
  - **未分析：** 「Not analyzed」badge，不可點擊
  - **已分析：** 最多 3 個已解析欄位標籤 + 「+N」chip（超過 3 個時）

#### Visual & Interaction
- 卡片背景、`overflow: hidden`、半徑 10
- 列間用 `1px border.row` 分隔
- 行懸停時背景轉 Light（`bg.page`）
- 列表可捲動；無頁碼，顯示所有檔案

### 3.3 Processing Pipeline

**後端上傳管線必須經過的階段：**
1. **Upload：** 檔案上傳至伺服器；記錄進度
2. **Parsing：** 提取檔案內容（文字、結構化資訊）
3. **Indexing：** 索引內容，準備用於檢索
4. **Ready：** 文件與片段可用於後續 Issue Trace Search

**片段結構（Shared Segments）：**
- 每個已上傳文件應產生可追溯的 Issue Trace 或 Problem Trace 片段
- 片段應包含來源文件 ID、位置、類型等元資料
- 片段應可被後續檢索、答案組裝、回饋與問題建立使用

### 3.4 Error Handling & Retry

- **上傳失敗：** 顯示錯誤提示，允許使用者重試
- **解析失敗：** 檔案狀態為 Error，提示原因（例如「Unsupported format」）
- **格式不支援：** 前端驗證拒絕不支援格式；後端亦驗證
- **大小超限：** 前端限制 ≤20 MB；後端亦驗證

---

## 4. Design Constraints

| 項目     | 約束                                                                                                   |
| -------- | ------------------------------------------------------------------------------------------------------ |
| 路由     | `/files` (列表)、`/files/upload` (上傳)                                                                |
| 外殼     | 應用 shell（邊欄 + sticky header + 主內容）；邊欄「files」項目主動                                     |
| 版面     | 上傳：Drop zone + 佇列；列表：`padding: 24 32`、單一卡片、`overflow: hidden`                           |
| 顏色     | 全部透過 token 層；淺色與深色均須實作                                                                  |
| 按鈕     | 「Upload Files」= primary、full-width；「Browse files」= primary action；「View File List」= secondary |
| 進度指示 | 4-stage stepper：Upload → Parsing → Indexing → Ready；active 時顯示 progress bar 或 spinner            |
| 響應式   | `flex`/`grid` + `gap`；無 margin 間距；mobile/tablet/desktop 均驗證                                    |
| 無障礙   | 按鈕具 `aria-label`；進度指示具 `aria-live`（可選）；錯誤提示具 `role="alert"`                         |
| 動畫     | Spinner：`0.9s linear infinite`；行懸停：`background .1s` 過渡                                         |

---

## 5. Success Criteria (User-Facing)

- ✓ 使用者可拖放或點擊「Browse files」選擇檔案
- ✓ 選擇後檔案立即進入上傳佇列，顯示名稱、大小、類型
- ✓ 上傳進度實時顯示（0-100%）；Upload 階段完成後轉進 Parsing
- ✓ Parsing 與 Indexing 階段顯示 spinner，使用者知道正在處理
- ✓ Ready 後顯示綠色勾 + 已解析欄位標籤
- ✓ 解析失敗時顯示錯誤狀態；允許重試
- ✓ 檔案列表顯示所有已上傳檔案、類型、大小、上傳時間、處理狀態
- ✓ 已解析檔案顯示已解析欄位（最多 3 個）；超過時「+N」chip 可展開
- ✓ 「Upload Files」按鈕可從列表導向上傳頁面
- ✓ 「View File List」按鈕可從上傳頁面導向列表
- ✓ 前端驗證檔案大小（≤20 MB）與格式（PDF、DOCX、TXT、MD 等）
- ✓ 不支援格式或超大檔案被拒絕，顯示清晰錯誤訊息
- ✓ File Upload 與 File List UI 已依 `.devflow/design/` 完成視覺、互動、狀態與無障礙驗證

---

## 6. Data Contract

### GET `/api/files`
取得已上傳檔案清單。

**Response:**
```json
{
  "files": [
    {
      "id": "string",
      "name": "string",
      "mime": "string",
      "size": "number (bytes)",
      "uploadedAt": "ISO 8601 timestamp",
      "type": "string (MD, PDF, DOCX, etc.)",
      "parsedFields": ["string"] // 已解析的欄位名稱，例如 ["problem_description", "affected_version"]
    }
  ],
  "total": "number"
}
```

### POST `/api/files`
上傳單個或多個檔案。

**Request:** `multipart/form-data { file: File }`  
**Response:**
```json
{
  "id": "string",
  "name": "string",
  "size": "number",
  "uploadedAt": "ISO 8601 timestamp"
}
```

### GET `/api/files/{id}/status`
輪詢或 SSE 取得檔案處理狀態。

**Response:**
```json
{
  "id": "string",
  "stage": "upload | parsing | indexing | ready | error",
  "progress": "number (0-100, for upload stage)",
  "parsedFields": ["string"],
  "error": "string (if stage === error)"
}
```

### Segments API (後端設計)
後續 interview 應確認片段結構與持久化 API：
- 每個檔案上傳後產生的 Issue Trace / Problem Trace 片段
- 片段應包含源文件 ID、位置、內容片段、欄位等
- 應可透過 API 檢索特定檔案的片段（例如 `GET /api/files/{id}/segments`）

---

## 7. Out of Scope

- 手動觸發重新分析；解析應在上傳管線自動進行
- 檔案刪除功能；暫不實作
- 掃描版 PDF、純影像檔案、Excel、幻燈片、進階 `.doc` 轉換
- 檔案詳情頁面；暫只顯示列表
- 批次下載、導出功能
- 自適應檢索權重、自動學習迴圈

---

## 8. Technical Notes

- **前端驗證：** 檔案大小 ≤20 MB、格式在 [PDF, DOCX, DOC, XLSX, TXT, MD] 中
- **後端驗證：** 重複檢查大小、格式；解析失敗時適當記錄與提示
- **並行上傳：** 使用者可同時上傳多個檔案；後端應支援並行處理
- **進度回報：** 前端應能接收實時進度（progress bar）或輪詢 GET `/api/files/{id}/status`
- **片段生成：** 解析後應自動生成 Issue Trace 或 Problem Trace 片段，綁定源檔案 ID
- **狀態持久化：** 每個檔案的上傳、解析、索引狀態應被持久化，供重啟後恢復

---

## 9. Handoff to Interview

下階段 interview 應確認：

1. **支援的檔案格式清單** — 是否只支援 PDF、DOCX、TXT、MD，或需更多格式？
2. **檔案大小限制** — 20 MB 是否合適，或需調整？
3. **並行上傳數量** — 是否限制同時上傳檔案數，或無限制？
4. **解析失敗處理** — 解析失敗時是否允許使用者使用部分解析內容，或完全拒絕？
5. **片段結構定義** — Issue Trace 與 Problem Trace 片段各自應包含哪些欄位？
6. **進度回報機制** — 使用 WebSocket / SSE 推送，還是前端輪詢 GET `/api/files/{id}/status`？
7. **檔案列表分頁** — 是否需要分頁，或顯示所有檔案？
8. **無障礙宣告** — 進度變更時是否需要屏幕閱讀器宣告（例如 "Upload complete"）？

---

## 10. Reference

- **Goal:** `.devflow/goal/g03-file-upload-and-list.md` — purpose、scope、success condition
- **Design Spec:** `.devflow/design/README.md` §5.4-5.5 — layout、state model、data contract
- **Design Mockup:** `.devflow/design/File Upload.html` · `.devflow/design/File List.html` — visual reference
- **Related Goals:** `g02-personal-interface-settings`、`g04-issue-trace-conversation`、`g05-knowledge-feedback`
