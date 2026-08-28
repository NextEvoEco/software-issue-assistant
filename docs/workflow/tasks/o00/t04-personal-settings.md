---
meta:
  type: task
  id: "o00-t04-personal-settings"
  title: "Personal Settings and Preferences"
  track: "requirement"
  status: "pending"
  complexity: "S"
  estimated_duration: "尚未估算——目前為 planning phase"
  source: "srs + sds + cas + cis + css + sts"
  author: human user
  generate: AI Model
  created: "2026-08-27"
  updated: "2026-08-27"
  owner_role: "delivery-planner"
refs:
  goal: "docs/formulation/goals/g00-product-goals-roadmap.md"
  objective: "docs/formulation/objectives/o00-software-issue-assistant-product-baseline.md"
  requirements_baseline: "srs"
  specifications:
    - "docs/specs/srs.md"
    - "docs/specs/sds.md"
    - "docs/specs/sts.md"
    - "docs/specs/cas.md"
    - "docs/specs/cis.md"
    - "docs/specs/css.md"
  execution_boundary: "docs/workflow/boundaries/o00-t04-personal-settings.md"
  evidence: "docs/workflow/evidence/o00-t04-personal-settings.md"
  primary: "docs/specs/srs.md"
  related:
    - "docs/workflow/tasks/o00/plan.md"
    - "docs/design/personal_settings.html"
relations:
  depends_on:
    - "docs/workflow/tasks/o00/t02-authentication-access-control.md"
  supersedes: []
  superseded_by: null
---

# Task: 個人設定與偏好

> 這是一個 Implementation Task。它的 Execution Task Boundary 與
> `docs/workflow/boundaries/` 下所有 specification Boundary 是分開的。

---

## 1. 目的

實作個人設定頁面：顯示名稱編輯、頭像上傳、介面語言選擇（含阿拉伯文 RTL）、外觀主題選擇、
未儲存變更處理，以及嚴格的 current-user-only 資料歸屬。任務完成後，任何已驗證使用者都能
管理自己的 profile 與偏好，所有變更都僅限於使用者自己。

---

## 2. Boundary

### In Scope

* 顯示目前使用者 profile/preferences 的個人設定頁面（`FR-SETTINGS-001`）。
* 顯示名稱管理（`FR-SETTINGS-002`）。
* 附格式/大小驗證的頭像上傳（`FR-SETTINGS-003`）。
* 涵蓋九種必要語系的介面語言選擇，含阿拉伯文 RTL 支援（`FR-SETTINGS-004`）。
* 外觀主題選擇（`light`/`dark`/`system`）（`FR-SETTINGS-005`）。
* 設定變更狀態：未儲存、儲存中、成功、失敗、取消、離開時的未儲存提示
  （`FR-SETTINGS-006`）。
* 個人資料隱私——僅限 current-user 存取（`FR-SETTINGS-007`）。

### Out of Scope

* 身份驗證/session 機制（T02）與管理員帳號管理（T03）。
* Files/Search/Feedback。

---

## 3. Must / Must Not

### Must

* 在後端邊界（而非只在 UI）強制每一次設定讀寫都符合 current-user ownership。
* 語言與主題偏好需跨 session 保留。
* 遵循 `docs/design/personal_settings.html` 的版面、狀態與互動。

### Must Not

* 允許使用者檢視或修改其他使用者的設定，即使透過直接 API 呼叫也不行。
* 引入 SRS 或 `docs/design/personal_settings.html` 未提及的設定欄位。

---

## 4. Inputs

| Artifact     | Source                                                                     |
| ------------ | -------------------------------------------------------------------------- |
| SRS 需求     | `docs/specs/srs.md` §3.2（`FR-SETTINGS-001`–`007`）、§4.4（`NFR-USE-002`） |
| SDS 設計     | `docs/specs/sds.md`（`SDS-CMP-004`、`SDS-XCUT-004`）                       |
| CAS 護欄     | `docs/specs/cas.md`（`CAS-MOD-001`、`CAS-MOD-002`）                        |
| CIS 指引     | `docs/specs/cis.md`（`DC-SETTINGS-001`）                                   |
| CSS 結構     | `docs/specs/css.md`（`PK-FE-002`、`FL-FE-002`、`PK-BE-003`）               |
| UI 設計規格  | `docs/design/personal_settings.html`                                       |
| 依賴任務輸出 | `docs/workflow/tasks/o00/t02-authentication-access-control.md`             |

---

## 5. Outputs

| Artifact                | Path                                                                   |
| ----------------------- | ---------------------------------------------------------------------- |
| Settings service 原始碼 | `src/backend/app/services/` 內，對應 CSS `PK-BE-003`                       |
| Settings UI             | `src/frontend/features/settings/` 內，對應 CSS `PK-FE-002`/`FL-FE-002` |
| 測試檔                  | 依未來 CSS 核准的測試佈局並置                                          |
| Execution Task Boundary | `docs/workflow/boundaries/o00-t04-personal-settings.md`                |
| Evidence                | `docs/workflow/evidence/o00-t04-personal-settings.md`                  |

---

## 6. Acceptance Criteria

* [ ] 已驗證使用者可以開啟個人設定，且只看到自己的資料。
* [ ] 顯示名稱編輯儲存時有成功/失敗回饋。
* [ ] 頭像上傳支援拖放與檔案選擇；拒絕不支援格式或過大檔案並顯示清楚錯誤；顯示上傳進度與結果。
* [ ] 使用者可以選擇九種支援語言中的任一種；阿拉伯文以由右至左呈現；偏好跨 session 保留。
* [ ] 使用者可以選擇 `light`、`dark` 或 `system` 主題；`system` 跟隨作業系統偏好；主題立即套用
      並保留。
* [ ] 未儲存（dirty）狀態可見；離開有未儲存內容的頁面時提供儲存/放棄/停留選項；儲存成功與失敗
      狀態具可及性。
* [ ] 使用者無法透過 UI 或直接 API 呼叫檢視或編輯其他使用者的設定。

---

## 7. Test Plan

涵蓋 `docs/specs/sts.md` 的 `STS-TC-UNIT-003`（settings preference state）與
`STS-TC-E2E-003`（personal settings workflow）。

```
執行針對設定狀態/歸屬規則產生的 unit test；
執行針對完整個人設定 workflow 產生的 E2E test，包含 RTL 與主題持久化檢查。
```

---

## 8. Notes

本任務的語言/主題選擇器直接插入 T01 已建立的 theme/language application scaffold
（`src/frontend/app/`）；本任務不重建該機制，只負責選擇器 UI、九種語系選項與偏好持久化。
