---
meta:
  type: goal
  id: "a01-technical-stack"
  title: "試用 SaaS 平台技術堆疊基線"
  track: "technical"
  status: "draft"
  author: human user
  generate: AI Model
  owner_role: "technical-architect"
  source: "user request"
  created: "2026-08-13"
  updated: "2026-08-13"
refs:
  intent: "docs/formulation/intents/"
  objective: "docs/formulation/objectives/"
  primary: "docs/formulation/goals/a01-technical-stack.md"
  related:
    - ".adc/status.md"
    - ".adc/memory.md"
    - ".adc/templates/formulation/goal.md"
    - "docs/"
    - ".agents/skills/"
    - ".claude/commands/"
relations:
  supersedes: []
  superseded_by: null
---

# Goal: 試用 SaaS 平台技術堆疊基線

---

## 1. Purpose

本文件確認 `Software Issue Assistant` 從本地重建方向調整為可展示、可試用的 SaaS 平台時，需要採用的技術堆疊、文件結構與工作流基線。

此目標不是完整產品規格，而是後續 intent、objective、specification、task、implementation 的共同架構入口，避免後續工作繼續引用舊的 `.devflow/` 路徑或只適用於本地原型的假設。

---

## 2. Scope

### Covers

* 試用 SaaS 平台的產品方向與展示目標。
* 前端、後端、資料儲存、向量檢索、AI 供應商與部署基線。
* 註冊用戶自帶 API key（BYOK）的 AI 呼叫模式。
* organization/product 層級的 SaaS 資料邊界。
* 每個用戶各自隔離的 RAG collection 或 namespace。
* ADC 文件鏈與專案目錄的使用規則。
* `.adc/`、`docs/`、`.agents/`、`.claude/` 在此專案中的責任邊界。

### Does Not Cover

* 正式多租戶計費、企業級權限、SLA、審計與合規設計。
* 生產等級高可用架構、水平擴展策略與完整災難復原。
* 最終 UI 視覺設計與每個畫面的互動細節。
* 完整需求規格、測試規格與任務拆解；這些應由後續 ADC 文件產出。
* 平台代管 OpenAI 帳務或替用戶提供共享模型金鑰。

---

## 3. Confirmed Product Direction

### 產品名稱

`Software Issue Assistant`

### 產品類型

可展示、可試用的 AI 輔助軟體支援 SaaS 平台。

### 試用平台目標

* 讓外部或內部評估者可透過瀏覽器試用核心流程。
* 支援上傳或管理知識文件，並以問題為中心進行檢索與回答。
* 回答需要保留引用、證據來源與診斷推理脈絡。
* 註冊用戶使用自己的 OpenAI API key；平台不以共享 key 代所有用戶呼叫模型。
* OpenAI API key 由前端在每次需要模型或 embedding 的請求中帶入，後端不保存使用者 key。
* SaaS 資料以 organization/product 作為業務邊界，RAG 執行以 per-user collection 或 namespace 作為 MVP 隔離基線。
* 每個用戶的 RAG 資料彼此隔離，文件、向量、問題、回答與引用不會跨用戶混用。
* 試用環境應足以展示產品價值，但不承諾完整企業級營運能力。

### 主要使用者

* 現場應用工程師（FAE）
* 客戶技術支援（CTS）
* 技術支援工程師
* 解決方案工程師
* 產品支援工程師
* 客戶成功工程師
* 評估此 SaaS 方案的產品、技術或營運決策者

### 核心產品方向

* 以問題為中心的檢索
* 有證據支持的答案
* 診斷推理保存
* 預設引用和可追溯性
* 可展示的試用體驗
* 可部署的最小 SaaS 架構
* BYOK（Bring Your Own Key）模型使用方式
* organization/product 層級 SaaS 邊界
* per-user RAG collection/namespace 隔離

---

## 4. Confirmed Technical Stack

### 前端

* React
* TypeScript
* SPA 架構
* 瀏覽器可用的試用入口

### 後端

* Python 3.12
* FastAPI
* REST API 架構
* API 應明確支援上傳、文件列表、檢索問答、引用回傳與健康檢查
* API 必須在所有資料與 RAG 操作中套用 authenticated user context

### 使用者、組織、產品與存取

* 平台需要註冊與登入能力，至少支援試用用戶身份識別。
* 平台需要 organization/product 層級的資料邊界。
* 註冊用戶應隸屬於可授權的 organization 與 product scope。
* 後端不得信任前端傳入的任意 user id、organization id 或 product id 作為資料隔離依據；資料範圍必須由認證後的 server-side user context 與授權檢查決定。
* MVP 可先支援最小 organization/product 模型，但資料模型與 API 不應退化為無 scope 的單一全域資料集。

### BYOK 與金鑰管理

* 採用 BYOK：每個註冊用戶提供並使用自己的 OpenAI API key。
* LLM 與 embedding 呼叫必須使用前端在該次請求中提供的目前使用者 key。
* 平台不得使用全域共享 OpenAI API key 代替所有用戶處理 RAG。
* 後端不保存使用者 OpenAI API key，也不應將 key 寫入資料庫、檔案、trace 或 log。
* 前端設定頁需要清楚說明 BYOK 行為，讓使用者理解 key 的用途、傳送時機、平台不代管 key、以及如何移除或停止使用。
* 前端 key 的保存策略（僅記憶體、session storage、local storage，或由使用者每次輸入）需在後續 security/configuration objective 或 specification 中明確定義。
* 若用戶尚未設定有效 key，RAG 問答與 indexing 應回傳可理解的設定錯誤，而不是 fallback 到其他用戶或平台 key。

### 向量檢索

* ChromaDB 作為初始向量儲存與檢索基線。
* RAG 必須依 organization/product/user scope 隔離，任何檢索、索引、刪除與回答生成都只能接觸目前 authenticated user 已授權的資料。
* MVP 基線採用 per-user collection 或 per-user namespace。
* per-user collection/namespace 仍應保留 organization id 與 product id metadata，支援後續產品層級治理、清理與追蹤。
* 無論採用哪種 ChromaDB 結構，檢索查詢都必須包含不可略過的 organization/product/user scope。
* 不允許跨用戶共享文件 chunk、embedding、查詢結果或 citation。

### 結構化儲存

* SQLite 作為試用平台的初始結構化儲存基線。
* 儲存範圍至少包含 organization、product、用戶、文件、片段、問題紀錄、回答紀錄、引用與回饋。
* 不保存使用者 OpenAI API key；若需要保存 key 狀態，只能保存非敏感狀態，例如是否已在前端設定或最近一次驗證結果。
* 所有使用者產生的資料表都應具備 organization/product/user scope，或能由關聯資料推導出唯一 owner 與授權邊界。
* 查詢、更新與刪除操作必須限制在目前 authenticated user 已授權的 organization/product/user 資料範圍內。
* 若後續需要多人長期試用或公開部署，資料庫升級應另以 technical objective 評估。

### 人工智慧與嵌入

* OpenAI API 作為預設 LLM 與 embedding 供應商。
* 每個用戶使用自己在前端提供的 OpenAI API key 呼叫 LLM 與 embedding。
* 模型名稱、embedding 模型、key 驗證、key 傳遞方式與相關安全設定應透過 configuration 與 specification 文件記錄。
* 模型呼叫錯誤、quota 問題或 key 無效時，錯誤只能影響該用戶，不應影響其他用戶。

### 部署與試用環境

* 目標不再只是本地可執行，而是可部署成試用 SaaS。
* 第一階段可接受單一部署環境與受控試用帳號。
* 應提供健康檢查、基本操作文件與可重複部署步驟。
* 正式 production hardening、付款、用量限制與企業管理能力不屬於本目標。
* 即使是試用環境，也必須維持 organization/product/user scope、前端 BYOK 傳遞與 per-user RAG collection/namespace 隔離。

---

## 5. Reserved Stack Decisions

除非後續 goal 或 objective 明確取代，以下決策視為已確認：

* 前端仍採 React SPA，不先改為伺服器渲染前端。
* 後端仍採 FastAPI REST API。
* 初始向量檢索使用 ChromaDB。
* 初始結構化應用資料使用 SQLite。
* OpenAI API 是預設 LLM 和 embedding 供應商，但使用 BYOK，不使用平台共享 key 服務所有用戶。
* 每個註冊用戶都有自己的 OpenAI API key，且 key 由前端在每次模型相關請求中帶入。
* 後端不保存使用者 OpenAI API key。
* SaaS 資料必須具備 organization/product 層級邊界。
* RAG 資料必須依 organization/product/user scope 隔離；任何跨未授權 scope 的文件、向量、查詢、回答或引用混用都視為架構缺陷。
* MVP RAG 隔離基線採用 per-user collection 或 per-user namespace。
* 平台需要可部署、可展示、可試用，不再只滿足本地重建。
* 基本 organization/product/user scope、前端 BYOK 傳遞與 per-user RAG 隔離屬於試用 SaaS MVP；計費、企業權限、稽核與 production hardening 延後到後續 objective。

---

## 6. Expected Primary Code Areas

預計實作至少會引入以下程式碼區域。實際路徑應由後續 repo-structure 或 task 文件確認。

### 前端

* 應用程式外殼
* 試用入口與基本導覽
* 註冊、登入與登出畫面
* organization/product context 顯示與切換能力，若 MVP 允許多 scope
* OpenAI API key 設定畫面，需說明 BYOK、每次請求傳遞、後端不保存 key、風險與移除方式
* 上傳頁面或上傳面板
* 文件列表頁面
* 搜尋和諮詢頁面
* 引文和證據顯示組件
* 基本錯誤、載入與空狀態

### 後端

* API 入口點
* 健康檢查 API
* 使用者註冊、登入與 session/token 驗證 API
* organization/product scope 查詢與授權 API
* 接收前端 BYOK key 的模型相關 API
* 上傳 API
* 檔案清單 API
* 索引管道
* 檢索服務
* 答案生成服務
* 引用與證據回傳服務
* 後續版本的回饋 API

### 資料與儲存

* organization、product、用戶、文件、片段、問題、回答、引用、回饋紀錄的 SQLite schema
* per-user ChromaDB collection 或 namespace 管理
* organization/product/user metadata scope 管理
* 上傳文件的儲存路徑
* organization/product/user scoped storage path 或 owner metadata
* 試用環境的資料初始化或清理策略

### 運維與部署

* 環境變數設定
* 啟動命令
* 健康檢查
* 部署文件
* 試用帳號或試用入口設定
* BYOK 前端傳遞、key 不落地保存、使用者說明與故障排除文件

---

## 7. Repository And Workflow Structure

本專案使用 ADC 文件與代理工作流結構。後續文件不得再把 `.devflow/` 作為主要工作流來源。

### `.adc/`

`.adc/` 是 ADC 工作流、角色、規則、範本、範例與技能定義的來源。

主要用途：

* `.adc/status.md` 保存目前工作狀態與恢復點。
* `.adc/memory.md` 保存跨 session 的長期決策與注意事項。
* `.adc/templates/` 提供 formulation、specification、workflow、reports 文件範本。
* `.adc/roles/` 定義分析、設計、實作、測試與管理角色。
* `.adc/rules/` 定義規格、品質、測試與原始碼規則。
* `.adc/skills/` 定義 ADC 工作流的技能實作規則。

### `docs/`

`docs/` 是專案可追蹤文件的主要輸出位置。

主要用途：

* `docs/formulation/goals/` 保存 goal 文件，本文件位於此處。
* `docs/formulation/intents/` 保存 intent 文件。
* `docs/formulation/objectives/` 保存 objective 文件。
* `docs/formulation/interviews/` 保存 formulation 階段訪談輸出。
* `docs/specs/` 保存 SRS、SFR、SNFR、SBA、SDS、CAS、CIS、CSS、STS 等規格。
* `docs/workflow/boundaries/` 保存各規格或任務邊界。
* `docs/workflow/tasks/` 保存實作任務。
* `docs/workflow/evidence/` 保存實作或驗證證據。
* `docs/design/` 保存 UI 設計來源與畫面契約。
* `docs/engineering/` 保存架構、堆疊、依賴、慣例與 repo 結構等工程上下文。
* `docs/guide/` 保存安裝、設定、部署與使用者/操作手冊。
* `docs/reports/` 保存 impact、quality、test 等報告。

### `.agents/`

`.agents/` 保存可供 Codex 或其他代理使用的本地技能包。

目前用途：

* `.agents/skills/adc-interview/`
* `.agents/skills/adc-generate/`
* `.agents/skills/adc-plan/`
* `.agents/skills/adc-execution/`
* `.agents/skills/adc-loop/`
* `.agents/skills/adc-analysis/`

這些技能負責執行 ADC 的訪談、產生、規劃、執行、循環與分析流程。

### `.claude/`

`.claude/` 保存 Claude 命令入口，對應 ADC 工作流命令。

目前用途：

* `.claude/commands/adc-interview.md`
* `.claude/commands/adc-generate.md`
* `.claude/commands/adc-plan.md`
* `.claude/commands/adc-execution.md`
* `.claude/commands/adc-loop.md`
* `.claude/commands/adc-analysis.md`

這些檔案是工具命令入口，不是主要產品規格來源。

---

## 8. Required Supporting Documents

在實作開始之前，應提供或逐步產生並審查以下文件。

### 核心公開專案文件

* `README.md`
* `LICENSE`

### ADC 狀態與記憶文件

* `.adc/status.md`
* `.adc/memory.md`

### Formulation 文件

* `docs/formulation/goals/a01-technical-stack.md`
* `docs/formulation/intents/{intent-id}.md`
* `docs/formulation/objectives/{objective-id}.md`
* `docs/formulation/interviews/{interview-id}.md`

### Specification 文件

依後續 baseline 選擇使用其中一條路線：

* Consolidated route: `docs/specs/srs.md`
* Role-split route: `docs/specs/sfr.md`、`docs/specs/snfr.md`、`docs/specs/sba.md`

後續設計與測試規格：

* `docs/specs/sds.md`
* `docs/specs/cas.md`
* `docs/specs/cis.md`
* `docs/specs/css.md`
* `docs/specs/sts.md`

### Workflow 文件

* `docs/workflow/boundaries/`
* `docs/workflow/tasks/`
* `docs/workflow/evidence/`

### 工程上下文文件

* `docs/engineering/architecture.md`
* `docs/engineering/stack.md`
* `docs/engineering/dependencies.md`
* `docs/engineering/conventions.md`
* `docs/engineering/repo-structure.md`

### 設計、操作與報告文件

* `docs/design/README.md`
* `docs/guide/installation.md`
* `docs/guide/configuration.md`
* `docs/guide/deployment.md`
* `docs/guide/user-guide.md`
* `docs/reports/impact/`
* `docs/reports/quality/`
* `docs/reports/tests/`

---

## 9. Artifact Chain

ADC 工作流使用單一 formulation chain：

one goal -> one intent -> one objective -> specifications -> tasks -> implementation and verification.

| Stage         | Artifact                             | Path or Status                                  |
| ------------- | ------------------------------------ | ----------------------------------------------- |
| Formulation   | Goal                                 | `docs/formulation/goals/a01-technical-stack.md` |
| Formulation   | Intent                               | `docs/formulation/intents/{intent-id}.md`       |
| Formulation   | Objective                            | `docs/formulation/objectives/{objective-id}.md` |
| Specification | Functional Requirements              | `docs/specs/sfr.md`                             |
| Specification | Functional Requirements Boundary     | `docs/workflow/boundaries/sfr-b{NN}-{slug}.md`  |
| Specification | Non-Functional Requirements          | `docs/specs/snfr.md`                            |
| Specification | Non-Functional Requirements Boundary | `docs/workflow/boundaries/snfr-b{NN}-{slug}.md` |
| Specification | Business Analysis                    | `docs/specs/sba.md`                             |
| Specification | Business Analysis Boundary           | `docs/workflow/boundaries/sba-b{NN}-{slug}.md`  |
| Specification | SRS                                  | `docs/specs/srs.md`                             |
| Specification | SRS Boundary                         | `docs/workflow/boundaries/srs-b{NN}-{slug}.md`  |
| Specification | SDS                                  | `docs/specs/sds.md`                             |
| Specification | SDS Boundary                         | `docs/workflow/boundaries/sds-b{NN}-{slug}.md`  |
| Specification | CAS                                  | `docs/specs/cas.md`                             |
| Specification | CAS Boundary                         | `docs/workflow/boundaries/cas-b{NN}-{slug}.md`  |
| Specification | CIS                                  | `docs/specs/cis.md`                             |
| Specification | CIS Boundary                         | `docs/workflow/boundaries/cis-b{NN}-{slug}.md`  |
| Specification | CSS                                  | `docs/specs/css.md`                             |
| Specification | CSS Boundary                         | `docs/workflow/boundaries/css-b{NN}-{slug}.md`  |
| Specification | STS                                  | `docs/specs/sts.md`                             |
| Specification | STS Boundary                         | `docs/workflow/boundaries/sts-b{NN}-{slug}.md`  |
| Execution     | Tasks                                | `docs/workflow/tasks/{task_id}.md`              |
| Execution     | Source Code                          | Pending implementation                          |
| Execution     | Test Code                            | Pending implementation                          |
| Verification  | Test Run                             | `docs/reports/tests/{report-id}.md`             |

---

## 10. Resume Order

開始或恢復此 SaaS 試用平台工作時，請依照下列順序讀取：

1. `README.md`
2. `AGENTS.md`
3. `CLAUDE.md`，若存在
4. `.adc/status.md`
5. `.adc/memory.md`
6. `docs/formulation/goals/a01-technical-stack.md`
7. 目前 intent 文件
8. 目前 objective 文件
9. 目前 task 文件
10. `docs/design/README.md` 與相關畫面文件，若工作涉及 UI
11. `docs/engineering/` 中相關工程上下文
12. `docs/workflow/evidence/` 中相關證據

如果引用的 artifact 尚未存在，應繼續讀取下一個相關檔案，並在需要時更新 `.adc/status.md` 或建立缺失的 ADC 文件。

---

## 11. Implementation Rules

在編寫程式碼之前：

* 確認目前 objective 是否以「可試用 SaaS 平台」為目標。
* 確認工作屬於試用平台 MVP、後續強化，或正式 production hardening。
* 避免在 MVP 中過早實作完整企業 SaaS 能力。
* 基本 organization/product/user scope、前端 BYOK 傳遞、per-user RAG collection/namespace 隔離不是延後項目，必須在 MVP 架構中保留。
* 所有 RAG 相關 API、資料庫查詢、向量檢索與檔案存取都必須使用 server-side authenticated user context 與 organization/product 授權結果。
* 模型相關 API 必須使用本次前端請求提供的使用者 key；不得因 key 缺失、key 無效或 quota 錯誤 fallback 到其他用戶或平台共享 key。
* 保留證據可追溯性、引用、問題脈絡與診斷推理。
* UI 相關工作必須參考 `docs/design/`。
* 工程決策應沉澱到 `docs/engineering/`。
* 任務結果與驗證證據應沉澱到 `docs/workflow/evidence/` 或 `docs/reports/`。

---

## 12. Initial Follow-Up Maintenance

隨著試用 SaaS 平台重建與實作進展，請及時更新：

* `.adc/status.md`
* `.adc/memory.md`
* `docs/formulation/intents/`
* `docs/formulation/objectives/`
* `docs/specs/`
* `docs/workflow/tasks/`
* `docs/workflow/evidence/`
* `docs/engineering/`
* `docs/design/`
* `docs/guide/`
* `docs/reports/`

---

## 13. Success Condition

當滿足以下條件時，該目標完成：

* [ ] 技術堆疊已明確支援可展示、可試用的 SaaS 平台。
* [ ] BYOK 已列為模型與 embedding 呼叫基線。
* [ ] BYOK key 由前端每次請求帶入，且後端不保存使用者 key 的規則已明確。
* [ ] organization/product/user scope 的資料邊界已明確。
* [ ] per-user RAG collection/namespace 的文件、向量、查詢、回答與引用隔離規則已明確。
* [ ] 文件不再依賴 `.devflow/` 作為主要工作流來源。
* [ ] `.adc/`、`docs/`、`.agents/`、`.claude/` 的責任邊界已記錄。
* [ ] 後續 intent、objective、specification、task 可依此文件展開。
* [ ] 未來貢獻者可從 ADC 結構恢復工作，而不需要猜測舊目錄對應關係。

---

## 14. Notes

本目標使用 `a01` 作為現有檔名延續。若後續 ADC 命名規則要求改為 `g{NN}-{slug}`，應以新 goal 文件 supersede 本文件，而不是直接改寫已被下游文件引用的 ID。
