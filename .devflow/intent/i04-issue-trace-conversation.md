# Intent：Issue Trace 問答對話

**識別碼：** i04-issue-trace-conversation
**日期：** 2026-07-30
**狀態：** clarified
**來源：** `.devflow/goal/g04-issue-trace-conversation.md` 與使用者指定 UI 設計

---

## 1. 原始需求

> 依據 `goal/g04-issue-trace-conversation.md` 與
> `design/Issue Trace Search.html`，建立完整的 Intent、Interview、Objective
> 與可執行 Tasks。

產品需求是讓已登入使用者在 Software Issue Assistant 中以對話方式提出支援問題；
系統先判定問題資訊是否足夠，必要時提出澄清，足夠時從已解析及索引的文件檢索
證據，並回傳結構化、可追溯且明確揭露信心的答案。

## 2. 動機

一般 RAG 回答容易把相似文件摘要成缺乏診斷脈絡的段落。此需求要把使用者問題、
問題判定、證據檢索及結構化 Issue Trace Answer 串成完整對話體驗，使支援工程師
能看見答案來源、診斷路徑、信心與缺少資訊，而不是接受無法驗證的結論。

## 3. 已知限制

- UI 以 `.devflow/design/README.md` 與
  `.devflow/design/Issue Trace Search.html` 為 authoritative contract。
- 前置資料來自 `g03-file-upload-and-list` 已完成的文件解析與索引。
- 支援 `clarifying`、正常答案、`lowConfidence` 與 `no_results` 狀態。
- 每項診斷資訊必須有 evidence/citation；不得產生 unsupported claims。
- frontend 維護並隨請求傳送對話上下文；backend 預設不持久化個人對話歷史。
- 本版本排除 rating panel、AI self-assessment、feedback storage 與 New Issue modal，
  即使設計 mockup 中出現也不得實作。
- 本版本不包含檔案上傳、解析、索引、檔案列表及 adaptive ranking。

## 4. 待確認事項

目前沒有阻擋 Objective 或 task splitting 的產品問題。實作期間若需要改變
provider、retrieval、storage 或 streaming architecture，必須另開 technical track，
不得在 requirement artifact 中自行決定。

## 5. 備註

Interview 依使用者指定的新編號規則採用 `q04`，而非舊 template 範例中的
`i04`。
