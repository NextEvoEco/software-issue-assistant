---
id: cis-software-issue-assistant-product-baseline
document: Conceptual Implementation Specification
version: 0.2.0
status: confirmed
requirements_baseline: srs
author: human user
generate: AI Model
owner_role: implementation-analyst
refs:
  objective: docs/formulation/objectives/o00-software-issue-assistant-product-baseline.md
  boundary: docs/workflow/boundaries/cis-b00-software-issue-assistant-product-baseline.md
  interview: docs/workflow/interviews/cis-i00-software-issue-assistant-product-baseline.md
  impact_report: null
  upstream:
    - docs/specs/sds.md
    - docs/specs/cas.md
    - docs/formulation/objectives/o00-software-issue-assistant-product-baseline.md
    - docs/workflow/boundaries/sds-b01-llm-connection-model-configuration.md
    - docs/workflow/boundaries/cas-b01-llm-connection-model-configuration.md
    - docs/workflow/boundaries/cis-b01-llm-connection-model-configuration.md
  primary: docs/specs/sds.md
  related:
    - docs/specs/srs.md
    - docs/workflow/interviews/sds-i00-software-issue-assistant-product-baseline.md
    - docs/workflow/interviews/cas-i00-software-issue-assistant-product-baseline.md
    - docs/workflow/interviews/sds-i01-llm-connection-model-configuration.md
    - docs/workflow/interviews/cas-i01-llm-connection-model-configuration.md
    - docs/workflow/interviews/cis-i01-llm-connection-model-configuration.md
trace_ids:
  - DC-FOUND-001
  - DC-FOUND-002
  - DC-AUTH-001
  - DC-AUTH-002
  - DC-SETTINGS-001
  - DC-FILE-001
  - DC-FILE-002
  - DC-SEARCH-001
  - DC-SEARCH-002
  - DC-FEEDBACK-001
  - DC-FEEDBACK-002
  - DC-UI-001
  - DC-OPS-001
  - DC-LLM-001
  - DC-LLM-002
  - DC-LLM-003
created: 2026-08-27
updated: 2026-08-31
---

# Conceptual Implementation Specification（CIS）

> 產生邊界：`docs/workflow/boundaries/cis-b00-software-issue-assistant-product-baseline.md`
> 本文件必須維持在 target Boundary 內，並保留 Objective、SDS 與 CAS upstream refs。

> 本文件依據 abstract design（SDS）與 coding architecture（CAS）定義 conceptual implementation guidance。
>
> **CIS 主要範圍：**
> - Implementation approach：如何在 architecture constraints 內概念性實作 abstract design
> - Design-to-architecture mapping：SDS components 到 CAS architectural elements 的 mapping
> - Integration patterns：architectural components 應如何概念性互動
> - Implementation sequencing：概念上的實作順序與依賴
> - Technical considerations：implementation 時必須考量的技術因素
>
> 本文件不定義 execution algorithms、detailed code logic、specific implementation syntax 或 file-level structure。

---

## 變更紀錄

| 版本  | 日期       | 作者     | 說明                                                                                                                                                                                                       |
| ----- | ---------- | -------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 0.1.0 | 2026-08-27 | AI Model | 依據 `docs/specs/sds.md` 與 `docs/specs/cas.md` 產生初版 CIS。                                                                                                                                             |
| 0.1.1 | 2026-08-27 | AI Model | 依據 `cis-i00-software-issue-assistant-product-baseline` interview 的確認缺口，新增 `DC-SETTINGS-001`，補齊 Settings 功能區的 conceptual implementation guidance；同步更新 Boundary 範圍與預期 Trace IDs。 |
| 0.2.0 | 2026-08-31 | AI Model | 依據 `docs/workflow/boundaries/cis-b01-llm-connection-model-configuration.md` 與已 confirmed 的 `sds-b01`/`cas-b01`，新增 LLM Provider and Model Configuration conceptual guidance：`DC-LLM-001`、`DC-LLM-002`、`DC-LLM-003`；並延伸既有 `DC-FOUND-002`、`DC-AUTH-001`、`DC-OPS-001` 涵蓋多 provider family 情境。既有 `cis-b00` 範圍內容與 Trace ID 保持不變。 |

---

## 1. 簡介

### 1.1 目的

本 CIS 說明 Software Issue Assistant 的 SDS design items 如何在 CAS coding architecture guardrails 內被概念性實作。它提供後續 CSS 與 source-code planning 可使用的 implementation interpretation，但不定義具體檔案結構、程式碼、algorithm 或 execution flow。

### 1.2 範圍

本 CIS 涵蓋 foundation、identity/access、settings、file/evidence、search/answer、feedback/enrichment、LLM provider/model configuration、UI/state 與 operations。每個 guidance item 以 `DC-*` ID 表示，並 trace 到 SDS 與/或 CAS items。

### 1.3 定義、縮寫與術語

| 術語 | 說明                                                                     |
| ---- | ------------------------------------------------------------------------ |
| CIS  | Conceptual Implementation Specification。                                |
| DC   | Decision / conceptual implementation guidance ID prefix。                |
| SDS  | Software Design Specification，提供 abstract design。                    |
| CAS  | Coding Architecture Specification，提供 coding architecture guardrails。 |
| CSS  | Code Structure Specification，後續負責 detailed file/module structure。  |

### 1.4 參考

* `docs/formulation/objectives/o00-software-issue-assistant-product-baseline.md`
* `docs/workflow/boundaries/cis-b00-software-issue-assistant-product-baseline.md`
* `docs/specs/sds.md`
* `docs/specs/cas.md`
* `docs/specs/srs.md`
* `docs/workflow/interviews/sds-i00-software-issue-assistant-product-baseline.md`
* `docs/workflow/interviews/cas-i00-software-issue-assistant-product-baseline.md`
* `docs/formulation/objectives/o00-software-issue-assistant-product-baseline.md`
* `docs/workflow/boundaries/cis-b01-llm-connection-model-configuration.md`
* `docs/workflow/interviews/sds-i01-llm-connection-model-configuration.md`
* `docs/workflow/interviews/cas-i01-llm-connection-model-configuration.md`

### 1.5 文件概覽

第 2 節定義 conceptual model overview。第 3 節定義 conceptual implementation guidance。每個 guidance item 包含 implementation approach、design-to-architecture mapping、technical considerations、integration patterns 與 trace。

---

## 2. Conceptual Model Overview

### 2.1 Conceptual Context

CIS 位於 SDS 與 CAS 之後、CSS 與 source-code work 之前。SDS 定義系統的 abstract design components、flows、interfaces 與 concerns；CAS 定義 technology-level module boundaries、constraints 與 adapter rules；CIS 則定義 implementation team 應如何理解與串接這兩組 artifact。

### 2.2 Conceptual Approach

Conceptual implementation approach 採取「先建立 shared boundaries，再實作 domain workflows，再接上 adapters，再補齊 operational lifecycle」的順序。Frontend 與 backend 透過 explicit API client contracts 互動；backend services 透過 logical persistence、retrieval、AI 與 SMTP adapters 封裝 infrastructure；Problem Trace evidence references 必須在 file、search、feedback、New Issue flows 中保持可追溯。

### 2.3 Conceptual Patterns

* Boundary-first：先定義 feature/domain boundary，再決定 CSS file organization。
* Adapter-mediated integration：AI、SMTP、storage、vector retrieval 都經 adapter boundary。
* State ownership separation：frontend owns ordinary conversation context；backend owns persisted domain records。
* Trace-first records：file fragments、answer fields、feedback 與 New Issue 都保留 source references。
* Explicit lifecycle states：upload、processing、answering、feedback、retention、purge 都以可觀察 state 表示。

---

## 3. Implementation Guidance Structure

> 每個 implementation guidance 都必須可唯一識別、可組合，並追溯到 SDS 與/或 CAS。

#### DC-FOUND-001

**標題**
建立分層與 boundary-first implementation foundation

**描述**
Implementation 應先建立 UI layer、API/application service layer、domain workflow layer、persistence/retrieval layer 與 external adapter layer 的 conceptual separation。這些 boundaries 先於詳細 file layout 決策存在，CSS 後續應以此為結構化依據。

**IMPLEMENTATION APPROACH**
以 logical boundaries 作為開發單元：frontend shell/feature modules、backend API boundary、domain services、storage/retrieval adapters、AI/SMTP adapters。各 boundary 對外暴露概念性 contract，避免跨 boundary 直接讀取 implementation internals。

**DESIGN-TO-ARCHITECTURE MAPPING**
SDS 的 layered design 與 CAS 的 architectural layers 對應成 implementation boundaries；SDS component responsibilities 對應到 CAS module responsibilities。

**TECHNICAL CONSIDERATIONS**
目前 repository 尚未有 source layout 與 dependency manifests；本 guidance 只能定義 CSS/source 階段應遵守的 conceptual organization，不可被解讀為已存在 code structure。

**INTEGRATION PATTERNS**
Frontend 經 API contract 與 backend 互動；backend 經 adapters 與 storage、vector、AI、SMTP 互動。

**TRACE**
- SRS: `FR-API-001`, `FR-DATA-001`, `NFR-MAINT-001`
- SDS: `SDS-DES-001`, `SDS-DES-002`, `SDS-INT-001`, `SDS-INT-002`
- CAS: `CAS-ARCH-001`, `CAS-ARCH-002`, `CAS-ARCH-003`, `CAS-ASSURE-001`

---

#### DC-FOUND-002

**標題**
保留 self-hosted local-first implementation interpretation

**描述**
Implementation 應把 SQLite、ChromaDB、local file storage、JWT、可設定的 AI provider adapter（OpenAI、Claude、Ollama）與 SMTP adapter 視為 confirmed architecture boundaries。所有 infrastructure interaction 都應經 explicit boundary，而不是散落在 feature implementation 中。

**IMPLEMENTATION APPROACH**
把 local persistence、vector retrieval、AI provider 與 SMTP delivery 分別視為 replaceable conceptual adapters；domain workflows 只依賴 adapter outcomes 與 domain records。AI provider adapter 進一步區分 admin-time configuration（見 `DC-LLM-001`）與 runtime invocation 兩種概念性介面，兩者共用底層 provider client 但契約與呼叫時機不同。

**DESIGN-TO-ARCHITECTURE MAPPING**
SDS self-hosted boundary 對應 CAS stack/storage constraints；CIS 解釋為 local-first infrastructure adapter strategy。

**TECHNICAL CONSIDERATIONS**
不得因 implementation convenience 引入 Redis、mandatory mail SaaS、SSR-first frontend 或未核准 backend runtime。AI provider adapter 的具體 provider family 選擇（OpenAI/Claude/Ollama）由 admin 設定驅動，不得寫死於 domain workflow 中。

**INTEGRATION PATTERNS**
Domain workflow -> adapter contract -> infrastructure/service outcome -> domain/UI state。

**TRACE**
- SRS: `CON-STACK-001`, `NFR-PORT-001`, `CON-LLM-001`
- SDS: `SDS-DES-002`, `SDS-OPS-001`
- CAS: `CAS-CON-001`, `CAS-CON-002`, `CAS-INT-002`, `CAS-INT-003`

---

#### DC-AUTH-001

**標題**
Identity、session 與 protected access 的概念實作

**描述**
Authentication implementation 應把 identity verification、JWT session behavior、account status gate 與 protected access authorization 分開處理。Login success 只建立 authenticated identity；每個 protected backend operation 仍必須經 authorization。

**IMPLEMENTATION APPROACH**
Login flow 產生 session state；API/application service boundary 每次 request 都解析 identity 並套用 role/account state checks。Frontend route protection 只改善 UX，不作為 security source of truth。

**DESIGN-TO-ARCHITECTURE MAPPING**
SDS identity/session 與 authorization components 對應 CAS identity/account/audit module、backend API module 與 security constraint。

**TECHNICAL CONSIDERATIONS**
Password handling、SMTP secrets 與 LLM provider secrets 不得由 UI 或 unrelated feature modules 直接處理；任何讀取路徑都不得回傳或記錄這些 secret 明文。Locked/inactive state 必須在 login 與 protected access behavior 中保持一致。

**INTEGRATION PATTERNS**
UI auth screen -> API auth contract -> identity service -> audit event -> session/locked/forbidden UI state。

**TRACE**
- SRS: `FR-AUTH-001`, `FR-AUTH-003`, `FR-AUTH-004`, `FR-AUTH-011`, `NFR-SEC-001`, `NFR-LLM-001`
- SDS: `SDS-CMP-001`, `SDS-CMP-002`, `SDS-FLOW-001`, `SDS-XCUT-001`
- CAS: `CAS-MOD-003`, `CAS-MOD-004`, `CAS-CON-003`, `CAS-INT-001`

---

#### DC-AUTH-002

**標題**
Account administration、audit 與 SMTP notification 的概念整合

**描述**
Account administration implementation 應把 account lifecycle changes、role changes、audit capture 與 SMTP notification 視為一組 coordinated domain outcomes。Audit 是安全追溯來源；SMTP 是可失敗的 external delivery adapter，不得阻斷 unrelated operations。

**IMPLEMENTATION APPROACH**
Admin operation 概念上先通過 authorization，再產生 account state change、audit record 與 optional SMTP delivery request。Mail delivery failure 應回到可呈現/可記錄狀態。

**DESIGN-TO-ARCHITECTURE MAPPING**
SDS account administration、SMTP adapter 與 error handling 對應 CAS identity/account/audit module、SMTP adapter contract 與 retention constraint。

**TECHNICAL CONSIDERATIONS**
SMTP credentials 必須 secret-aware；audit retention 必須以 lifecycle policy 表示，不應埋在 admin feature UI logic。

**INTEGRATION PATTERNS**
Admin UI -> protected API -> account administration -> audit record + SMTP adapter outcome -> UI/admin feedback。

**TRACE**
- SRS: `FR-AUTH-007`, `FR-AUTH-008`, `FR-AUTH-009`, `FR-AUTH-010`, `NFR-SEC-002`
- SDS: `SDS-CMP-003`, `SDS-INT-004`, `SDS-ERR-001`, `SDS-FLOW-005`
- CAS: `CAS-MOD-004`, `CAS-CON-005`, `CAS-INT-003`

---

#### DC-SETTINGS-001

**標題**
個人設定（Settings）的概念實作

**描述**
Settings implementation 應把 display name、avatar、language、theme 與 unsaved-change handling 視為 current-user-scoped preference lifecycle。所有 settings 操作都必須以目前登入使用者為唯一 ownership boundary，不得讀取或修改其他使用者的資料。

**IMPLEMENTATION APPROACH**
Settings feature module 概念上把 profile fields（display name、avatar）、locale/appearance preferences（language、theme）與 dirty-state UI feedback 分開處理，但共用同一個 current-user ownership check。Avatar upload 概念上遵循與一般 file intake 相同的 validation/progress pattern，但不進入 file evidence/indexing pipeline。

**DESIGN-TO-ARCHITECTURE MAPPING**
SDS personal settings component 對應 CAS frontend feature module 與 identity/authorization module 的 current-user ownership constraint。

**TECHNICAL CONSIDERATIONS**
Avatar 格式與大小限制、language/theme 的跨 session 保存、以及 unsaved-changes 的 save/discard/stay 行為，都必須維持 conceptual guardrail，不落到具體 file format validation 邏輯或 storage schema。

**INTEGRATION PATTERNS**
Settings UI -> protected API（current-user scoped）-> profile/preference persistence -> save/success/failure/dirty UI state。

**TRACE**
- SRS: `FR-SETTINGS-001`, `FR-SETTINGS-002`, `FR-SETTINGS-003`, `FR-SETTINGS-004`, `FR-SETTINGS-005`, `FR-SETTINGS-006`, `FR-SETTINGS-007`
- SDS: `SDS-CMP-004`
- CAS: `CAS-MOD-001`, `CAS-MOD-002`

---

#### DC-FILE-001

**標題**
File lifecycle 與 Problem Trace extraction 的概念實作

**描述**
File implementation 應將 upload lifecycle、document type validation、file metadata、stored file reference、Problem Trace extraction 與 parsed field coverage 串成可觀察 lifecycle。Upload、Parsing、Indexing、Ready 與 Error 都應是 domain-visible states。

**IMPLEMENTATION APPROACH**
File intake 接收 uploaded file 與 document type，建立 metadata/lifecycle state，再交給 extraction/indexing boundary。Extraction outcome 必須更新 field coverage 與 evidence chunk references。

**DESIGN-TO-ARCHITECTURE MAPPING**
SDS file lifecycle 與 extraction components 對應 CAS file ingestion/evidence module、storage/retrieval constraint 與 persistence/retrieval contract。

**TECHNICAL CONSIDERATIONS**
Unsupported file、oversized file、image-only/scanned content 與 processing failure 必須以 clear state 回傳，不得被當成 silent skip。

**INTEGRATION PATTERNS**
Upload UI -> API upload contract -> file lifecycle -> extraction/indexing -> storage/vector adapters -> Ready/Error UI state。

**TRACE**
- SRS: `FR-FILES-001`, `FR-FILES-003`, `FR-FILES-005`, `FR-FILES-006`, `NFR-PERF-001`
- SDS: `SDS-CMP-005`, `SDS-CMP-006`, `SDS-FLOW-002`, `SDS-ERR-001`
- CAS: `CAS-MOD-005`, `CAS-CON-002`, `CAS-INT-004`

---

#### DC-FILE-002

**標題**
Soft deletion、retention 與 purge 的概念實作

**描述**
File deletion implementation 應把 soft delete、30-day recovery window、90-day purge eligibility 與 indexed content purge 視為 file lifecycle state，而不是一次性刪除動作。

**IMPLEMENTATION APPROACH**
Deletion request 概念上建立 deleted marker 與 retention metadata；recoverable period 內可恢復；purge eligibility 到期後，stored file content 與 indexed content 由 operational lifecycle 處理。

**DESIGN-TO-ARCHITECTURE MAPPING**
SDS retention/purge flow 對應 CAS retention constraint 與 file ingestion module lifecycle responsibility。

**TECHNICAL CONSIDERATIONS**
Audit log retention 與 file purge lifecycle 是不同資料類型的 lifecycle policy；implementation 不應混在同一個 untyped cleanup path。

**INTEGRATION PATTERNS**
File detail delete action -> confirmation -> file lifecycle state update -> audit/retention marker -> recovery or purge outcome。

**TRACE**
- SRS: `FR-FILES-008`, `CON-DATA-001`
- SDS: `SDS-CMP-005`, `SDS-FLOW-005`, `SDS-OPS-002`
- CAS: `CAS-CON-005`, `CAS-MOD-005`, `CAS-ASSURE-001`

---

#### DC-SEARCH-001

**標題**
Clarification 與 stateless consultation 的概念實作

**描述**
Search implementation 應把 frontend-maintained conversation context 視為每次 backend request 的必要輸入。Backend 可以產生 clarification state 或 retrieval/answer state，但不得把一般 conversation history 持久化為 domain record。

**IMPLEMENTATION APPROACH**
Frontend 持有 visible conversation context；backend consultation boundary 接收 context 後判斷是否 clarification、retrieval 或 answer generation。Skip clarification 是 request-level decision，不改變 backend storage ownership。

**DESIGN-TO-ARCHITECTURE MAPPING**
SDS consultation orchestration component 對應 CAS consultation/answer module 與 state ownership constraint。

**TECHNICAL CONSIDERATIONS**
Feedback 與 New Issue 是唯一將 answer/query context 持久化的例外；search flow 本身不建立 transcript storage。

**INTEGRATION PATTERNS**
Search UI context -> consultation API -> clarification/retrieval decision -> UI state update。

**TRACE**
- SRS: `FR-SEARCH-001`, `FR-SEARCH-002`, `FR-SEARCH-008`, `CON-DATA-001`
- SDS: `SDS-CMP-007`, `SDS-FLOW-003`
- CAS: `CAS-MOD-006`, `CAS-CON-004`, `CAS-INT-001`

---

#### DC-SEARCH-002

**標題**
Retrieval、answer assembly 與 trace presentation 的概念實作

**描述**
Answer implementation 應把 retrieval results、Problem Trace fields、source references、confidence/similarity 與 inline trace model 作為同一個 answer assembly outcome。Missing 或 unsupported fields 必須保留為明確狀態。

**IMPLEMENTATION APPROACH**
Retrieval adapter 回傳 source-aware evidence chunks；answer assembly 將 chunks 映射到 15 fields 與三分類 answer model；confidence display data 與 trace nodes 一起回傳給 UI。

**DESIGN-TO-ARCHITECTURE MAPPING**
SDS answer assembly、AI adapter、traceability concern 對應 CAS consultation/answer module、AI adapter contract 與 persistence/retrieval contract。

**TECHNICAL CONSIDERATIONS**
AI provider output 不應直接成為 UI/domain answer；必須先整理成 structured answer outcome，並保留 source references 與 missing-state semantics。

**INTEGRATION PATTERNS**
Consultation module -> retrieval adapter -> AI adapter/answer assembly -> structured answer + trace model -> UI answer card。

**TRACE**
- SRS: `FR-SEARCH-003`, `FR-SEARCH-004`, `FR-SEARCH-006`, `FR-SEARCH-007`, `BA-TRACE-001`
- SDS: `SDS-CMP-008`, `SDS-INT-003`, `SDS-XCUT-002`, `SDS-ERR-001`
- CAS: `CAS-MOD-006`, `CAS-INT-002`, `CAS-INT-004`

---

#### DC-FEEDBACK-001

**標題**
Feedback records 與 AI self-evaluation 的概念實作

**描述**
Feedback implementation 應把 user rating、tags、comment、AI self-evaluation、related answer、query context 與 timestamp 視為一個 feedback record lifecycle。5-star half-star input 應轉換成 10-point scale；AI self-evaluation 使用五個 0-10 dimensions。

**IMPLEMENTATION APPROACH**
Feedback submission 建立 persistent feedback record，並觸發 AI self-evaluation adapter。Self-evaluation outcome 回寫 feedback record，供 Chat History 與 analytics 使用。

**DESIGN-TO-ARCHITECTURE MAPPING**
SDS feedback/enrichment component 對應 CAS feedback/enrichment module 與 AI adapter contract。

**TECHNICAL CONSIDERATIONS**
AI self-evaluation failure 應是 feedback lifecycle state，而不應讓已提交的 user feedback 消失或變成不可追溯。

**INTEGRATION PATTERNS**
Feedback UI -> feedback API -> feedback persistence -> AI self-evaluation adapter -> history/analytics state。

**TRACE**
- SRS: `FR-FEEDBACK-001`, `FR-FEEDBACK-004`, `FR-FEEDBACK-005`
- SDS: `SDS-CMP-009`, `SDS-FLOW-004`, `SDS-OPS-002`
- CAS: `CAS-MOD-007`, `CAS-INT-002`

---

#### DC-FEEDBACK-002

**標題**
New Issue enrichment 到 retrievable evidence 的概念實作

**描述**
New Issue implementation 應把 enrichment record 視為由 answer context、linked evidence 與 15 Problem Trace fields 組成的 structured record。Validation 後，Issue record 可 hand off 給 evidence ingestion/indexing boundary，成為後續 retrieval 的 evidence source。

**IMPLEMENTATION APPROACH**
New Issue creation 捕捉 required fields 與 trace links；Feedback History 顯示狀態與 field coverage；validation 後，record 以 document type `Issue` 進入 retrievable evidence lifecycle。

**DESIGN-TO-ARCHITECTURE MAPPING**
SDS feedback-to-enrichment flow 對應 CAS feedback/enrichment module、file/evidence handoff 與 traceability contracts。

**TECHNICAL CONSIDERATIONS**
New Issue 不應引入 SRS 已排除的 `type`、`severity`、`status`、`source` fields 作為必要欄位；狀態可作為 workflow lifecycle metadata，而非 Problem Trace payload。

**INTEGRATION PATTERNS**
Answer trace -> New Issue form -> enrichment record -> validation -> Issue evidence handoff -> indexing lifecycle。

**TRACE**
- SRS: `FR-FEEDBACK-006`, `FR-FEEDBACK-007`, `FR-FEEDBACK-008`, `BA-FEEDBACK-001`
- SDS: `SDS-CMP-009`, `SDS-FLOW-004`, `SDS-XCUT-002`, `SDS-XCUT-003`
- CAS: `CAS-MOD-007`, `CAS-MOD-005`, `CAS-INT-004`

---

#### DC-UI-001

**標題**
UI state、design contract 與 accessibility 的概念實作

**描述**
UI implementation 應以 screen-specific design files 與 `docs/design/ui-components.md` 作為 interaction/state source of truth。UI states 必須對應 `src/backend/app/domain/` outcomes，但不得成為 authorization、storage 或 external service source of truth。

**IMPLEMENTATION APPROACH**
每個 screen/feature 以 design contract 建立 UI state model；API/domain outcomes 對應到 loading、success、failure、warning、disabled、focus、confirmation、dirty-form、low-confidence 與 no-results states。

**DESIGN-TO-ARCHITECTURE MAPPING**
SDS UI accessibility/responsiveness concern 對應 CAS frontend shell/module boundaries 與 `src/frontend/` API client contract。

**TECHNICAL CONSIDERATIONS**
RTL、keyboard access、focus state、WCAG 2.1 AA 與 non-overlap requirements 是 implementation acceptance guardrails，不是可選樣式。

**INTEGRATION PATTERNS**
Feature UI state -> API client contract -> domain outcome -> accessible UI rendering。

**TRACE**
- SRS: `FR-UI-001`, `NFR-USE-002`, `CON-UI-001`
- SDS: `SDS-XCUT-004`, `SDS-INT-001`
- CAS: `CAS-MOD-001`, `CAS-MOD-002`, `CAS-INT-001`

---

#### DC-OPS-001

**標題**
Operational observability 與 implementation evidence gap 的概念實作

**描述**
Implementation 應把 long-running operations、audit events、file lifecycle states、AI/self-evaluation state、retention eligibility、purge outcomes 與 LLM runtime connection state（見 `DC-LLM-003`）視為 observable lifecycle states。由於目前 source layout、manifests、routes、schemas 與 test commands 尚未存在，這些項目在 CSS/source 階段必須以 `Pending implementation` 方式驗證。

**IMPLEMENTATION APPROACH**
每個 lifecycle domain 應有可觀察 status 與 failure outcome。後續 CSS/source work 應把 observability points 放入對應 boundary，而不是散落在 UI-only or ad hoc scripts。

**DESIGN-TO-ARCHITECTURE MAPPING**
SDS operational design 與 CAS assurance criteria 對應為 implementation verification readiness model。

**TECHNICAL CONSIDERATIONS**
CAS interview 已確認 implementation evidence gap 是 non-blocking scaffold gap；CIS/CSS 可以前進，但不得聲稱尚未存在的 implementation 已完成。

**INTEGRATION PATTERNS**
Domain lifecycle event -> observable state/audit/record -> UI or admin/operational surface -> future verification evidence。

**TRACE**
- SRS: `NFR-PERF-001`, `NFR-REL-001`, `NFR-MAINT-001`, `NFR-LLM-001`
- SDS: `SDS-OPS-002`, `SDS-ERR-001`, `SDS-FLOW-005`, `SDS-OPS-003`
- CAS: `CAS-ASSURE-001`, `CAS-CON-005`

---

> 以下三個 guidance items 說明如何在 `CAS-MOD-008`/`CAS-INT-005` 架構護欄內實作
> `SDS-CMP-010`/`SDS-INT-005` 描述的 admin-only LLM provider/model configuration abstract
> design，並將其與既有 runtime AI adapter guidance（`DC-SEARCH-002`、`DC-FEEDBACK-001` 所
> 依賴的 `CAS-INT-002`）保持分開。

#### DC-LLM-001

**標題**
LLM provider/model configuration 的概念實作

**描述**
LLM 設定 implementation 應把 admin-only 全域 provider/model 設定視為獨立於一般 account/
session 資料的 conceptual lifecycle：provider family 選擇（OpenAI、Claude、Ollama）、
generation model 與 embedding model 分離設定、per-provider model list / allowlist 管理，
以及 `.env` secret 讀取（不回傳明文）。此 guidance 對應獨立的 `CAS-MOD-008` module 與
`CAS-INT-005` adapter，不與既有 runtime AI adapter guidance（`DC-SEARCH-002`、
`DC-FEEDBACK-001`）合併。

**IMPLEMENTATION APPROACH**
LLM 設定 feature module 概念上先通過 admin 權限驗證（比照 `DC-AUTH-001` 的 authorization
pattern），再透過 `CAS-INT-005` 描述的 admin configuration adapter 讀寫設定；model list 的
四種來源（static defaults、admin-maintained、provider discovery、Ollama local discovery）
概念上視為同一個 model list 抽象的不同 populate 策略。

**DESIGN-TO-ARCHITECTURE MAPPING**
SDS `SDS-CMP-010`（LLM provider/model configuration component）與 `SDS-INT-005`（admin
configuration adapter interface）對應 CAS `CAS-MOD-008`（module boundary）與 `CAS-INT-005`
（adapter contract）。

**TECHNICAL CONSIDERATIONS**
Model list 儲存 schema、provider client 實作與 endpoint path 留給 CSS/source 階段；本
guidance 只定義概念性的資料形態與依賴方向，不得預先決定 schema。

**INTEGRATION PATTERNS**
LLM settings UI -> protected API（admin-only）-> LLM admin configuration adapter -> 設定
持久化/model list -> 設定畫面 success/failure UI state。

**TRACE**
- SRS: `FR-LLM-001`, `FR-LLM-002`, `FR-LLM-003`, `FR-LLM-004`, `FR-LLM-009`
- SDS: `SDS-CMP-010`, `SDS-INT-005`
- CAS: `CAS-MOD-008`, `CAS-INT-005`, `CAS-CON-006`

---

#### DC-LLM-002

**標題**
Save/test-connection 分離與 LLM-dependent workflow blocking 的概念實作

**描述**
LLM 設定 implementation 應把「儲存設定」與「測試連線」視為兩個分離操作：即使目前無法連線
到 provider，admin 仍可儲存 configuration；test connection 結果只作為診斷性狀態，系統不
保存「configuration 是否已驗證」這個狀態。同時，implementation 應把 LLM-dependent
workflow 的 blocked/unblocked 判定（active provider/model 是否已設定、`.env` secret 是否
可讀取、最近一次 runtime connection state 是否成功）視為一個橫跨 file ingestion
（`DC-FILE-001`）與 consultation（`DC-SEARCH-001`）module 共用的架構級判定來源，而非各自
重複實作。這兩個概念在實作上高度相關（都描述「這組 LLM 設定是否可用」），CIS 層維持合併
為單一 guidance item（訪談 `cis-i01` 已確認，不比照 SDS/CAS 層拆分成獨立 Trace ID）。

**IMPLEMENTATION APPROACH**
Save configuration 與 test connection 概念上是兩個獨立 API 操作，互不阻塞彼此的成功路徑。
Blocking 判定邏輯概念上放在一個共用的判定來源，由 `DC-FILE-001`/`DC-SEARCH-001` 在進入
LLM-dependent 行為前查詢，而不是各自維護判定副本。

**DESIGN-TO-ARCHITECTURE MAPPING**
SDS `SDS-FLOW-006`（save/test-connection flow）與 `SDS-FLOW-007`（blocked/unblocked flow）
對應 CAS `CAS-CON-007`（blocking architectural constraint）。

**TECHNICAL CONSIDERATIONS**
判定邏輯不得只依賴 test connection 的歷史結果；必須同時考量 active provider/model 設定與
secret 可讀性。Blocked 狀態顯示的原因與後續動作留給 UI/CSS 階段定義。

**INTEGRATION PATTERNS**
LLM settings UI -> save 操作 / test connection 操作（分離）-> 設定持久化 + 診斷狀態；
Upload/Search UI -> 共用 blocking 判定來源 -> blocked/unblocked UI state。

**TRACE**
- SRS: `FR-LLM-005`, `FR-LLM-006`, `FR-LLM-008`, `BA-LLM-001`
- SDS: `SDS-FLOW-006`, `SDS-FLOW-007`
- CAS: `CAS-CON-007`

---

#### DC-LLM-003

**標題**
LLM runtime connection state 可觀察性的概念實作

**描述**
Implementation 應把實際 runtime 呼叫 active LLM provider（upload extraction、search
answer generation、embedding、AI self-evaluation）時的連線結果，記錄為可觀察的 runtime
connection state log，與 test connection 的診斷結果分開。此 log 是 `DC-LLM-002` blocking
判定的依據之一。

**IMPLEMENTATION APPROACH**
每次 runtime AI adapter 呼叫（`DC-SEARCH-002`/`DC-FEEDBACK-001` 所描述的呼叫路徑）概念上
應回報連線結果給共用的 runtime connection state 記錄；此記錄不得包含 provider secret 明文。

**DESIGN-TO-ARCHITECTURE MAPPING**
SDS `SDS-OPS-003`（LLM runtime connection observability）對應 CAS `CAS-ASSURE-001`（延伸
部分：LLM adapter 隔離與 blocking 邏輯可驗證性）。

**TECHNICAL CONSIDERATIONS**
與 `DC-OPS-001` 相同，具體 log schema 與保留政策留給 CSS/source 階段；目前只能定義
「必須可觀察」的概念性需求，不得聲稱已實作。

**INTEGRATION PATTERNS**
Runtime AI adapter 呼叫結果 -> runtime connection state 記錄 -> `DC-LLM-002` blocking 判定
來源 / 未來 operational 監控介面。

**TRACE**
- SRS: `FR-LLM-007`, `NFR-LLM-001`
- SDS: `SDS-OPS-003`
- CAS: `CAS-ASSURE-001`
