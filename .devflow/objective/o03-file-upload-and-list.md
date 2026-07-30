# Objective: 檔案上傳與列表功能實作

**ID:** o03-file-upload-and-list  
**Goal Ref:** `.devflow/goal/g03-file-upload-and-list.md`  
**Intent Ref:** `.devflow/intent/g03-file-upload-and-list.md`  
**Interview Ref:** `.devflow/interview/g03-file-upload-and-list.md`  
**Design Ref:** `.devflow/design/README.md` §5.4-5.5  
**Date:** 2026-07-30  
**Status:** ready-for-development

---

## 1. Objective Statement

實作 File Upload (`/files/upload`) 與 File List (`/files`) 頁面，讓已登入使用者可以上傳支援文件、觀看實時進度、檢視已上傳檔案與處理狀態。上傳檔案應自動經過 Upload → Parsing → Indexing → Ready 四階段，產生可追溯的 Software Issue 片段供後續檢索與知識回饋使用。

---

## 2. Scope

### 2.1 Frontend Implementation

#### File Upload Page (`/files/upload`)

**Drop Zone**
- [x] 顯示拖放區域，中央圖標 + 主文案 + 「Browse files」按鈕
- [x] 支援拖放多個檔案
- [x] 拖放時邊框轉藍、背景轉 Light Blue
- [x] 點擊「Browse files」開啟檔案選擇器

**File Selection & Validation**
- [x] 前端驗證檔案大小（≤20 MB）與格式（PDF、DOCX、PPTX、XLSX、TXT、MD）
- [x] 驗證失敗時顯示清晰錯誤提示
- [x] 支援同時選擇最多 5 個檔案

**Upload Queue & Progress**
- [x] 上傳佇列卡片顯示：檔案名稱、大小、文件類型標籤
- [x] 4-stage stepper：`Upload → Parsing → Indexing → Ready`
- [x] 階段狀態指示：
  - **done：** 藍色圓 + 白色勾
  - **active：** 藍色環 + Light Blue 背景 + 進度條（upload %）或 spinner
  - **pending：** 灰色邊框圓 + 灰色文字
  - **ready：** 綠色圓 + 白色勾
- [x] Ready 後顯示已解析欄位標籤（最多 3 個；超過時「+N」chip）
- [x] Error 狀態顯示錯誤提示，允許重試
- [x] SSE 推送實時進度更新

**Navigation**
- [x] 「View File List」按鈕導航至 `/files`
- [x] 側邊欄「files」項目主動

#### File List Page (`/files`)

**Header**
- [x] 標題「File List」+ 計數 pill「N files」
- [x] 「Upload Files」primary 按鈕導航至 `/files/upload`

**File List Rows**
- [x] 檔案類型 tile（36×42，藍色背景，文字為 PDF、DOCX 等）
- [x] 檔案名稱（13/500，藍色，可點擊；詳情頁暫不實作）
- [x] 中繼資料（MIME、大小、上傳時間；11 字級、灰色）
- [x] 狀態槽：
  - **未分析：** 「Not analyzed」badge
  - **已分析：** 最多 3 個欄位標籤 + 「+N」chip
- [x] 行懸停時背景轉 Light、transition 0.1s

**Pagination & Search/Filter**
- [x] 分頁：每頁 10 個檔案
- [x] 搜尋維度：
  1. 檔案名稱
  2. 檔案類型（PDF、DOCX、PPTX、XLSX、TXT、MD）
  3. 文件類型（ticket、wiki、bug、meeting 等）
  4. 日期範圍
- [x] 支援多維度同時篩選

**Visual & Layout**
- [x] 卡片背景、`overflow: hidden`、radius 10
- [x] 列間 `1px border.row` 分隔
- [x] 應用 shell（邊欄 + sticky header + 主內容）
- [x] 淺色與深色主題均須實作

### 2.2 Backend Implementation

#### API Endpoints

**GET `/api/files`**
- [x] 返回已上傳檔案清單（分頁、搜尋、篩選支援）
- [x] Query params：`page`、`limit`、`search`、`fileType`、`documentType`、`startDate`、`endDate`
- [x] Response：檔案陣列 + 總計數

**POST `/api/files`**
- [x] 上傳單個或多個檔案（multipart/form-data）
- [x] 限制：最多 5 個檔案、≤20 MB 各檔
- [x] 前端驗證後仍需後端驗證
- [x] 返回檔案 ID、名稱、大小、上傳時間

**GET `/api/files/{id}/status`**
- [x] SSE 推送檔案處理狀態
- [x] Response：stage、progress（0-100）、parsedFields[]、error（如適用）
- [x] 階段：upload | parsing | indexing | ready | error

**Upload Pipeline & State Management**
- [x] **Upload stage：** 檔案上傳至伺服器；報告進度百分比
- [x] **Parsing stage：** 提取檔案內容（文字、結構）；生成初步欄位
- [x] **Indexing stage：** 索引內容，準備用於檢索
- [x] **Ready stage：** 文件與 Software Issue 片段可用於檢索
- [x] **Error stage：** 解析失敗；完全拒絕，不產生片段

#### Software Issue Segments

- [x] 每個成功上傳的檔案產生 Software Issue 片段
- [x] 片段欄位：
  - 來源檔案 ID、檔案名稱
  - 片段內容（文字摘錄）
  - 欄位類型（problem_description、solution、affected_version 等）
  - 片段位置（頁碼、行號）
  - 上傳時間戳
- [x] 片段應可透過 API 檢索（例如 `GET /api/files/{id}/segments`）
- [x] 後續可用於 Issue Trace Search 與 Knowledge Feedback

#### File Metadata Persistence

- [x] 每個檔案記錄：ID、名稱、MIME、大小、上傳時間、檔案類型
- [x] 每個檔案記錄：文件類型標籤（ticket、wiki、bug、meeting 等）
- [x] 每個檔案記錄：處理狀態（upload | parsing | indexing | ready | error）
- [x] 每個檔案記錄：已解析欄位清單

#### Validation & Error Handling

- [x] 前端驗證：大小≤20 MB、格式在 [PDF, DOCX, PPTX, XLSX, TXT, MD]、最多 5 個
- [x] 後端驗證：重複檢查大小、格式、並行數量限制
- [x] 解析失敗：完全拒絕，檔案進入 Error 狀態；清晰提示原因
- [x] 上傳失敗：顯示錯誤提示，允許重試

### 2.3 Not in Scope

- 檔案刪除、編輯、下載功能
- 檔案詳情頁面
- 掃描版 PDF、純影像檔案、Excel、幻燈片、進階 .doc 轉換
- 手動觸發重新分析
- 屏幕閱讀器動態宣告（aria-live）
- 自適應檢索權重、自動學習迴圈

---

## 3. Constraints

### 3.1 Design & Layout
- 路由：`/files` (列表)、`/files/upload` (上傳)
- 外殼：應用 shell（邊欄 + sticky header + 主內容）；邊欄「files」項目主動
- 版面：上傳 drop zone + 佇列；列表 `padding: 24 32`、單一卡片、`overflow: hidden`
- 分頁：每頁 10 個檔案
- 顏色：全部透過 token 層；淺色與深色均須實作
- 按鈕：「Upload Files」/ 「Browse files」= primary；「View File List」= secondary；動畫 spinner `0.9s linear infinite`
- 響應式：`flex`/`grid` + `gap`；無 margin 間距；mobile/tablet/desktop 均驗證

### 3.2 Technical
- 前端框架：React（基於 SPA 方向）
- 進度推送：SSE (Server-Sent Events)，不使用 WebSocket 或輪詢
- 並行上傳：最多 5 個
- 檔案大小：≤20 MB 各檔
- 支援格式：PDF、DOCX、PPTX、XLSX、TXT、MD
- 解析失敗策略：完全拒絕
- 文件類型標籤：由 AI 解析推估（tickets、manuals、meeting、wiki、bug、changelogs、logs、reports）
- 片段欄位：由 AI 解析推估（problem_description、solution、affected_version 等）

### 3.3 Data & Security
- 數據權限：檔案與片段與登入使用者綁定
- 檔案訪問：僅登入使用者可檢視自己上傳的檔案
- 片段訪問：僅登入使用者可檢視自己上傳檔案的片段

---

## 4. Success Criteria

### 4.1 Functional
- ✓ 使用者可拖放或點擊「Browse files」選擇檔案
- ✓ 選擇後檔案立即進入上傳佇列，顯示名稱、大小、類型
- ✓ 上傳進度實時顯示（0-100%）；Upload 階段完成後轉進 Parsing
- ✓ Parsing 與 Indexing 階段顯示 spinner，progress stepper 更新
- ✓ Ready 後顯示綠色勾 + 已解析欄位標籤（最多 3 個）
- ✓ 解析失敗時顯示 Error 狀態與原因；允許重試
- ✓ 檔案列表顯示所有已上傳檔案、類型、大小、上傳時間、處理狀態
- ✓ 已解析檔案顯示欄位標籤；超過 3 個時「+N」chip 可展開
- ✓ 分頁：每頁 10 個；支援頁碼切換
- ✓ 搜尋篩選：檔案名稱、檔案類型、文件類型、日期範圍；支援多維度組合
- ✓ 「Upload Files」按鈕可從列表導向上傳頁面
- ✓ 「View File List」按鈕可從上傳頁面導向列表
- ✓ 前端驗證：檔案大小 ≤20 MB、格式有效、最多 5 個
- ✓ 不支援格式或超大檔案被拒絕，顯示清晰錯誤訊息

### 4.2 Backend & Data
- ✓ 檔案與檔案元資料被持久化
- ✓ 成功上傳的檔案產生 Software Issue 片段
- ✓ 片段包含所有規定欄位：來源檔案 ID、內容、欄位類型、位置、時間戳
- ✓ SSE 推送實時進度（Upload → Parsing → Indexing → Ready）
- ✓ 解析失敗時檔案進入 Error 狀態，不產生片段
- ✓ 檔案列表 API 支援分頁與多維度篩選

### 4.3 Accessibility & UX
- ✓ 按鈕具 `aria-label`
- ✓ 錯誤訊息清晰、位置明確
- ✓ 進度指示清楚（視覺 stepper + progress bar）
- ✓ 搜尋篩選介面直覺易用

### 4.4 Visual & Motion
- ✓ 淺色與深色主題均正確渲染
- ✓ Spinner：`0.9s linear infinite`
- ✓ 行懸停：`background .1s` 過渡
- ✓ 所有色彩、間距、字型均符合 `.devflow/design/§2` token

---

## 5. Task Breakdown

### Phase 1: Foundation (Core Components & APIs)
- **T01:** 建立 Drop Zone 元件（拖放 + Browse）
- **T02:** 建立 Upload Progress Stepper 元件（4 stage）
- **T03:** 建立 File List 元件（分頁 + 行）
- **T04:** 建立搜尋篩選表單
- **T05:** 實作 SSE 客戶端（進度推送）
- **T06:** 後端設計：File Upload 資料庫 schema
- **T07:** 後端設計：Software Issue Segment schema

### Phase 2: Frontend Pages
- **T08:** 實作 File Upload 頁面版面與狀態管理
- **T09:** 整合 Drop Zone + Stepper + Retry 邏輯
- **T10:** 實作 File List 頁面版面與分頁邏輯
- **T11:** 整合搜尋篩選與 API 呼叫
- **T12:** 前端驗證（大小、格式、最多 5 個）

### Phase 3: Backend APIs
- **T13:** 實作 `POST /api/files` 端點（上傳、驗證、佇列）
- **T14:** 實作 `GET /api/files/:id/status` SSE 推送
- **T15:** 實作檔案解析管線（Upload → Parsing → Indexing → Ready）
- **T16:** 實作 Software Issue 片段生成
- **T17:** 實作 `GET /api/files` 端點（分頁、篩選）
- **T18:** 實作後端驗證（大小、格式、並行數量）

### Phase 4: Integration & Polish
- **T19:** 前後端整合測試（上傳流程）
- **T20:** 前後端整合測試（列表與篩選）
- **T21:** 錯誤恢復與重試流程測試
- **T22:** 無障礙驗收（色彩對比、按鈕標籤）
- **T23:** 效能測試（並行上傳、大檔案處理）

### Phase 5: Testing & Documentation
- **T24:** 前端單元測試（元件、hook、狀態）
- **T25:** 後端單元測試（驗證、解析、篩選）
- **T26:** 整合測試（端對端上傳與列表流程）
- **T27:** 文件撰寫（API 文檔、使用者故事）

---

## 6. Data Contracts (Finalized)

### GET `/api/files`
```json
{
  "files": [
    {
      "id": "string",
      "name": "string",
      "mime": "string",
      "size": "number (bytes)",
      "uploadedAt": "ISO 8601 timestamp",
      "type": "string (PDF|DOCX|PPTX|XLSX|TXT|MD)",
      "documentType": "string (ticket|wiki|bug|meeting|...)",
      "stage": "string (upload|parsing|indexing|ready|error)",
      "parsedFields": ["string"]
    }
  ],
  "total": "number",
  "page": "number",
  "limit": "number"
}
```

**Query params:**
- `page` (default: 1)
- `limit` (default: 10)
- `search` (filename search)
- `fileType` (PDF|DOCX|PPTX|...)
- `documentType` (ticket|wiki|...)
- `startDate` (ISO 8601)
- `endDate` (ISO 8601)

### POST `/api/files`
**Request:** `multipart/form-data { files: File[] }`  
**Response:**
```json
{
  "uploads": [
    {
      "id": "string",
      "name": "string",
      "size": "number",
      "uploadedAt": "ISO 8601 timestamp"
    }
  ]
}
```

### GET `/api/files/{id}/status`
**SSE Stream**
```json
{
  "id": "string",
  "stage": "upload|parsing|indexing|ready|error",
  "progress": "number (0-100, for upload stage)",
  "parsedFields": ["string"],
  "error": "string (if stage === error)"
}
```

### GET `/api/files/{id}/segments`
**Response:**
```json
{
  "segments": [
    {
      "id": "string",
      "fileId": "string",
      "content": "string (text excerpt)",
      "fieldType": "string (problem_description|solution|...)",
      "location": {
        "page": "number",
        "line": "number"
      },
      "uploadedAt": "ISO 8601 timestamp"
    }
  ]
}
```

---

## 7. Interview Decisions Summary

| 決策     | 確認值                                                     |
| -------- | ---------------------------------------------------------- |
| 支援格式 | PDF、DOCX、PPTX、XLSX、TXT、MD                             |
| 檔案大小 | ≤20 MB（避免傳輸與解析失敗）                               |
| 並行上傳 | 最多 5 個                                                  |
| 解析失敗 | 完全拒絕（Error 狀態）                                     |
| 片段名稱 | Software Issue（包含所有欄位）                             |
| 進度回報 | SSE 推送                                                   |
| 檔案列表 | 分頁（10/頁）+ 多維篩選                                    |
| 文件類型 | AI 解析推估（tickets、manuals、meeting、wiki、bug 等）      |
| 片段欄位 | AI 解析推估（problem_description、solution 等）            |
| 無障礙   | 暫不支援動態宣告                                           |

---

## 8. Reference

- **Goal:** `.devflow/goal/g03-file-upload-and-list.md`
- **Intent:** `.devflow/intent/g03-file-upload-and-list.md`
- **Interview:** `.devflow/interview/g03-file-upload-and-list.md`
- **Design Spec:** `.devflow/design/README.md` §5.4-5.5
- **Design Mockup:** `.devflow/design/File Upload.html` · `.devflow/design/File List.html`

---

## 9. Readiness Checklist

- [x] Goal 與 Intent 均已確認
- [x] Interview 已完成，所有開放問題均獲得回答
- [x] Scope 明確，不含歧義
- [x] Design constraints 與 token 系統已確認
- [x] Data contracts 已定版
- [x] Task breakdown 可供任務分配
- [x] 無需進一步 clarification；可進入實作階段
