---
meta:
  type: task
  id: 'o00-t01-foundation-infrastructure'
  title: 'Foundation: Application Shells and Infrastructure Adapters'
  track: 'requirement'
  status: 'completed'
  complexity: 'M'
  estimated_duration: '實際執行約 2 小時 20 分（含兩項 blocker 排除），2026-08-28'
  source: 'srs + sds + cas + cis + css + sts'
  author: human user
  generate: AI Model
  created: '2026-08-27'
  updated: '2026-08-28'
  owner_role: 'delivery-planner'
refs:
  goal: 'docs/formulation/goals/g00-product-goals-roadmap.md'
  objective: 'docs/formulation/objectives/o00-software-issue-assistant-product-baseline.md'
  requirements_baseline: 'srs'
  specifications:
    - 'docs/specs/srs.md'
    - 'docs/specs/sds.md'
    - 'docs/specs/sts.md'
    - 'docs/specs/cas.md'
    - 'docs/specs/cis.md'
    - 'docs/specs/css.md'
  execution_boundary: 'docs/workflow/boundaries/o00-t01-foundation-infrastructure.md'
  evidence: 'docs/workflow/evidence/o00-t01-foundation-infrastructure.md'
  primary: 'docs/specs/css.md'
  related:
    - 'docs/workflow/tasks/o00/plan.md'
    - 'docs/design/components.html'
relations:
  depends_on: []
  supersedes: []
  superseded_by: null
---

# Task: 基礎建設：Application Shell 與 Infrastructure Adapter

> 這是一個 Implementation Task。它的 Execution Task Boundary 與
> `docs/workflow/boundaries/` 下所有 specification Boundary 是分開的。

---

## 1. 目的

建立 React + TypeScript SPA 前端 shell、Python 3.12 + FastAPI 後端 application shell，以及後續每個任務都會依賴的 infrastructure adapter 邊界（SQLite structured persistence、local file storage、ChromaDB vector retrieval、OpenAI API adapter、SMTP adapter）。任務完成後，repository 應具備一個可執行（即使功能仍是空的）的前後端、一個可運作的 local-first persistence/retrieval 邊界，以及可供後續 feature 模組使用的 adapter 介面——除了使用者自行配置的 OpenAI API key 與 SMTP 設定外，不需要任何強制性的外部基礎設施。

---

## 2. Boundary

### In Scope

- 前端 app shell：SPA bootstrap、routing skeleton、已驗證/未驗證 layout 分離、global providers、theme/language application scaffold、navigation rail skeleton（`src/frontend/app/`，對應 CSS `PK-FE-001`/`FL-FE-001`）。
- 後端 app shell：FastAPI application bootstrap、API route grouping skeleton、error envelope 形狀、request/response model binding scaffold（`src/backend/app/api/`，對應 CSS `PK-BE-001`/`FL-BE-001`）。
- 後端 domain/service/adapter/persistence 根套件，具備結構化但功能空白的模組邊界（`src/backend/app/domain/`、`src/backend/app/services/`、`src/backend/app/adapters/`、`src/backend/app/persistence/`，對應 CSS `PK-BE-002`–`PK-BE-004`/`FL-BE-002`–`FL-BE-004`）。
- SQLite-backed structured persistence adapter（只需 connection/session 邊界，尚不需要 feature schema）。
- Local file storage adapter 邊界。
- ChromaDB-backed vector retrieval adapter 邊界。
- OpenAI API adapter 邊界（config-driven，尚無 feature-specific 呼叫）。
- SMTP adapter 邊界（config-driven，尚無 feature-specific 呼叫）。
- Dependency direction 的強制執行：UI -> API/application service -> domain workflow -> persistence/retrieval -> external adapter，不得反向依賴。

### Out of Scope

- 任何 feature 行為（Auth、Settings、Files、Search、Feedback）——這些屬於 T02–T07。
- 具體的 database schema、超出最小 health/scaffold route 以外的 API endpoint path，或 vector collection schema（這些仍留給後續 feature task，在已核准的 CAS/CIS/CSS guardrail 內決定）。
- CI/CD pipeline 設定、部署腳本或容器化。
- 除了空白已驗證/未驗證 layout shell 以外的任何 UI 畫面內容。

---

## 3. Must / Must Not

### Must

- 保留已確認的技術堆疊：React + TypeScript SPA、Python 3.12 + FastAPI REST API、SQLite、ChromaDB、OpenAI API、JWT-ready session scaffold、使用者自配 SMTP。
- 依 CAS `CAS-ARCH-003` 與 CSS 的套件結構，保持五個架構層（UI、API/application service、domain workflow、persistence/retrieval、external adapter）為各自獨立的套件，且依賴方向單向。
- 把所有 infrastructure 互動限制在明確的 adapter 邊界內——任何 feature 程式碼都不得直接呼叫 SQLite、ChromaDB、OpenAI API 或 SMTP。
- 保持系統為 self-hosted、local-first：不引入 Redis、不採用 SSR-first frontend、不強制依賴第三方 mail SaaS。

### Must Not

- 實作任何 Auth、Settings、Files、Search 或 Feedback 行為。
- 寫死 API key、SMTP credential 或其他 secret。
- 引入任何尚未被 CAS 確認的依賴、framework 或 infrastructure 元件。

---

## 4. Inputs

| Artifact                                | Source                                                                                                                                                   |
| --------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Coding Structure Specification          | `docs/specs/css.md`（`PK-FE-001`、`PK-BE-001`–`PK-BE-004`、`FL-FE-001`、`FL-BE-001`–`FL-BE-004`）                                                        |
| Coding Architecture Specification       | `docs/specs/cas.md`（`CAS-ARCH-001`–`003`、`CAS-CON-001`、`CAS-CON-002`）                                                                                |
| Conceptual Implementation Specification | `docs/specs/cis.md`（`DC-FOUND-001`、`DC-FOUND-002`）                                                                                                    |
| UI 設計契約                             | `docs/design/ui-components.md`（只涉及共用 token 與 shell 層級的元件狀態）、`docs/design/components.html`（`ui-components.md` 的視覺對照版共用元件目錄） |

---

## 5. Outputs

| Artifact                                         | Path                                                                                                                |
| ------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------- |
| 前端 app shell 原始碼                            | `src/frontend/app/`                                                                                                 |
| 後端 API shell 原始碼                            | `src/backend/app/api/`                                                                                              |
| 後端 domain/service/adapter/persistence scaffold | `src/backend/app/domain/`、`src/backend/app/services/`、`src/backend/app/adapters/`、`src/backend/app/persistence/` |
| 測試檔                                           | 依未來 CSS 核准的測試佈局，與上述程式碼並置                                                                         |
| Execution Task Boundary                          | `docs/workflow/boundaries/o00-t01-foundation-infrastructure.md`                                                     |
| Evidence                                         | `docs/workflow/evidence/o00-t01-foundation-infrastructure.md`                                                       |

---

## 6. Acceptance Criteria

- [x] 前端 SPA 可以 build 並呈現一個空的已驗證 layout shell 與一個空的未驗證 layout shell，routing 能區分兩者。
- [x] 後端 FastAPI application 可以啟動，並暴露至少一個 scaffold route，證明 API/domain/service/adapter/persistence 分層可以 compile 並端對端執行。
- [x] SQLite adapter 在沒有任何 feature schema 的情況下，可以開啟 connection/session。
- [x] Local file storage adapter 可以透過自身邊界寫入並讀回一個檔案（不涉及任何 feature 呼叫端）。
- [x] ChromaDB adapter 可以開啟一個與 collection 無關的連線。
- [x] OpenAI API adapter 與 SMTP adapter 在結構上存在（config-driven），但因為尚無 feature 程式碼，不會被任何 feature 程式碼呼叫。
- [x] 沒有任何 feature 模組（Auth/Settings/Files/Search/Feedback）直接 import SQLite、ChromaDB、OpenAI 或 SMTP client library——只有對應的 adapter 才會。
- [x] App shell 提供 theme/language application scaffold：可以在九種支援語系（English、Traditional
      Chinese、Simplified Chinese、Japanese、Korean、French、Spanish、Russian、Arabic）之間切換
      套用的語言 context/provider 機制、以及套用 `light`/`dark`/`system` 主題的機制都存在且可運作
      （即使尚無實際翻譯字串或功能頁面），供 T04 的語言/主題選擇器直接插入使用；Arabic 切換時
      根元素套用 RTL 方向。

驗收結果記錄於 `docs/workflow/evidence/o00-t01-foundation-infrastructure.md` §4。

---

## 7. Test Plan

透過 T01 自己的 Execution Task Boundary 產生測試碼並執行來驗證，涵蓋 `docs/specs/sts.md` 的
`STS-TC-INT-007`（self-hosted/local-first infrastructure boundary）與 `STS-TC-INT-008`
（分層架構與 API/data foundational boundary）。兩者都是結構/邊界層級的測試，不需要任何
feature 行為存在。

```
一旦測試碼存在，執行 o00-t01 Execution Task Boundary 所產生的測試套件；
除了啟動前端 build 與後端 app 以確認兩者都能開機外，不需要其他手動步驟。
```

---

## 8. Notes

本任務刻意只產出一個最小、功能空白的骨架。目的是讓 T02 至 T07 能在一個穩定、符合
CAS/CSS 的結構基礎上建構 feature 行為，而不是讓每個任務各自重新決定分層或 adapter 邊界。

Theme/language application scaffold 本身沒有對應的 STS test case（`STS-TC-INT-007`/
`STS-TC-INT-008` 只涵蓋 infra 邊界與分層架構），其行為層級驗證由 T04 的
`STS-TC-E2E-003`（personal settings workflow，涵蓋語言切換與 RTL 呈現）負責；本任務只需驗證
scaffold 機制本身存在並可運作。
