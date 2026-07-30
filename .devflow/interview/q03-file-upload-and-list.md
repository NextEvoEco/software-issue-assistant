# Interview: 檔案上傳與列表

**ID:** g03-file-upload-and-list  
**Intent Ref:** `.devflow/intent/g03-file-upload-and-list.md`  
**Date:** 2026-07-30  
**Status:** completed

---

## 1. Interview Objective

確認以下方面，降低 objective 定義時的歧義：

1. **支援的檔案格式** — 哪些格式應納入初期支援
2. **檔案大小限制** — 上傳檔案大小上限
3. **並行上傳數量** — 同時上傳檔案數限制
4. **解析失敗處理** — 失敗檔案的策略
5. **片段結構定義** — Software Issue 片段應包含哪些欄位
6. **進度回報機制** — 實時進度推送方式
7. **檔案列表設置** — 分頁、搜尋、篩選策略
8. **無障礙支援** — 屏幕閱讀器宣告

---

## 2. Confirmed Decisions

### 2.1 支援的檔案格式

**決定：** PDF、DOCX、PPTX、XLSX、TXT、MD

**理由：** 
- 移除 DOC（已過時，用 DOCX 替代）
- 加入 PPTX（支援簡報文件）
- 涵蓋常見業務文件類型（技術文檔、會議簡報、試算表、純文本、Markdown）

---

### 2.2 檔案大小限制

**決定：** ≤20 MB

**理由：** 避免傳輸與解析失敗率增加；超過 20 MB 會增加伺服器負擔與使用者體驗不佳

---

### 2.3 並行上傳數量

**決定：** 最多同時 5 個檔案

**理由：** 平衡伺服器資源消耗與使用者批量上傳需求

---

### 2.4 解析失敗處理

**決定：** 完全拒絕 — 檔案進入 Error 狀態，使用者必須重新上傳

**理由：** 避免部分解析造成的數據不一致；簡化後端邏輯；清晰的失敗提示

---

### 2.5 片段結構定義

**決定：** 統一名稱為「Software Issue」片段，包含所有欄位：
- 來源檔案 ID、檔案名稱
- 片段內容（文字摘錄）
- 欄位類型（problem_description、solution、affected_version 等）
- 片段位置（頁碼、行號）
- 上傳時間戳

**理由：** 
- 統一命名便於後續檢索與組裝
- 完整欄位支援可追溯性與知識組織
- 為後續 Issue Trace Search 與 Knowledge Feedback 提供完整證據

---

### 2.6 進度回報機制

**決定：** SSE (Server-Sent Events) 推送

**理由：** 
- 在高頻單向推送場景下效能最優
- 建立持久 HTTP 連接，減少連接開銷
- 無需客戶端輪詢，伺服器主動推送
- 自動重連機制，比 WebSocket 更簡潔

---

### 2.7 檔案列表設置

**決定：** 
- 分頁：每頁 **10 個檔案**
- 搜尋 / 篩選維度：
  1. 檔案名稱
  2. 檔案類型（PDF、DOCX、PPTX、XLSX、TXT、MD）
  3. 文件類型（tickets、manuals、meeting、wiki、bug、changelogs、logs、reports）
  4. 日期範圍

**理由：** 
- 每頁 10 個提供清晰的可視性與操作體驗
- 多維度篩選支援快速查找與組織

---

### 2.8 文件類型標籤來源

**決定：** 文件類型由 **AI 解析推估**（而非使用者手動選擇）

**支援的文件類型：**
- tickets（問題單據）
- manuals（操作手冊）
- meeting（會議紀錄）
- wiki（維基文檔）
- bug（錯誤報告）
- changelogs（變更日誌）
- logs（系統日誌）
- reports（報告）

**理由：** 
- AI 自動分類更準確、無需使用者負擔
- 易於後續知識組織與檢索

---

### 2.9 片段欄位推估

**決定：** 片段中的各欄位（problem_description、solution、affected_version 等）由 **AI 解析推估**

**推估流程：**
1. 檔案上傳後，後端解析檔案內容
2. AI 模型自動識別並提取相關欄位
3. 生成 Software Issue 片段，包含推估的欄位與位置

**理由：**
- 自動化解析降低手動標註負擔
- 支援多格式檔案的統一欄位提取
- 為後續 Issue Trace Search 與 Knowledge Feedback 提供結構化資料

**注意：** 解析品質取決於 AI 模型能力；解析失敗的檔案進入 Error 狀態

---

### 2.10 無障礙支援

**決定：** 暫不實現屏幕閱讀器動態宣告（aria-live）

**理由：** 優先交付核心功能；無障礙支援可作為後續改進項

---

## 3. Open Questions Resolved

- [x] **Q1** — 支援格式 → **PDF、DOCX、PPTX、XLSX、TXT、MD**
- [x] **Q2** — 檔案大小 → **≤20 MB**
- [x] **Q3** — 並行上傳 → **最多 5 個**
- [x] **Q4** — 解析失敗 → **完全拒絕**
- [x] **Q5** — 片段定義 → **Software Issue + 所有欄位**
- [x] **Q6** — 進度回報 → **SSE 推送**
- [x] **Q7** — 檔案列表 → **分頁（10/頁）+ 多維篩選**
- [x] **Q8** — 文件類型 → **AI 解析推估（tickets、manuals、meeting、wiki、bug、changelogs、logs、reports）**
- [x] **Q9** — 片段欄位 → **AI 解析推估（problem_description、solution 等）**
- [x] **Q10** — 無障礙 → **暫不支援宣告**

---

## 4. Downstream Artifacts Ready

下列文檔可依據上述決策生成：
- ✅ Intent（已完成）
- ⏳ Objective（待生成）
- ⏳ Tasks（待拆分）

---

## 5. Notes for Objective Phase

### 前端實作重點
- Drop zone + Browse 介面
- 4-stage stepper 進度顯示（SSE 推送更新）
- 上傳佇列卡片管理
- 檔案列表分頁 + 多維搜尋篩選
- 格式與大小驗證（前端）

### 後端實作重點
- 多檔案上傳端點（支援 5 個並行）
- SSE 進度推送（Upload → Parsing → Indexing → Ready）
- 檔案格式與大小驗證（後端）
- 解析失敗完全拒絕邏輯
- Software Issue 片段生成與持久化
- 檔案列表 API（分頁 + 篩選）
- 文件類型標記機制

### 技術決策
- 進度推送：SSE（優先於 WebSocket 或輪詢）
- 分頁大小：10 檔案 / 頁
- 並行限制：5 檔案
- 大小限制：20 MB
- 錯誤策略：完全拒絕

---

## 6. Reference

- **Goal:** `.devflow/goal/g03-file-upload-and-list.md`
- **Intent:** `.devflow/intent/g03-file-upload-and-list.md`
- **Design Spec:** `.devflow/design/README.md` §5.4-5.5
- **Related:** `g02-personal-interface-settings`、`g04-issue-trace-conversation`
