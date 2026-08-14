---
meta:
  type: boundary
  id: "sds-b02-saas-organization-onboarding"
  title: "SDS Boundary: SaaS Organization Onboarding"
  target: "sds"
  operation: "specification"
  requirements_baseline: "srs"
  input_requirements_baseline: "srs"
  output_requirements_baseline: "srs"
  phase: "specification"
  status: "draft"
  creation_method: "generate"
  author: human user
  generate: AI Model
  owner_role: "system-designer"
  created: "2026-08-13"
  updated: "2026-08-13"
refs:
  objective: "docs/formulation/objectives/o02-saas-organization-onboarding.md"
  artifact: "docs/specs/sds.md"
  interview: "docs/workflow/interviews/srs-i02-saas-organization-onboarding.md"
  impact_report: ""
  upstream:
    - "docs/specs/srs.md"
    - "docs/design/u02-saas-organization-onboarding.md"
  source_artifacts:
    - "docs/specs/srs.md"
  primary: "docs/specs/srs.md"
  related:
    - "docs/engineering/stack.md"
    - "docs/design/u02-saas-organization-onboarding.md"
relations:
  depends_on:
    - "docs/specs/srs.md"
    - "docs/formulation/objectives/o02-saas-organization-onboarding.md"
  supersedes: []
  superseded_by: null
  derived_from:
    - "docs/specs/srs.md"
  merged_from: []
trace_ids:
  expected:
    - "SDS-COMP-*"
    - "SDS-FLOW-*"
    - "SDS-INT-*"
    - "SDS-XCUT-*"
    - "SDS-ERR-*"
    - "SDS-OPS-*"
---

# Boundary: SDS — SaaS Organization Onboarding

> File name: `docs/workflow/boundaries/sds-b02-saas-organization-onboarding.md`

## 1. Purpose

此 Boundary 控制 SDS（軟體設計規格）的產生範圍。SDS 應定義系統的抽象架構、元件責任、互動關係、介面設計和跨切關注點，不涉及具體程式語言實作細節。

此 Boundary 確保 SDS 保持抽象層次，並完整對應 SRS 中的 16 項功能需求、9 項非功能需求和 4 項業務規則。

---

## 2. Scope

### In Scope

* 系統架構設計（多租戶、組織隔離）
* 核心元件設計（Organization, User, Product, AuthToken 等）
* 元件責任定義
* 元件間互動和通信
* 資料流設計（註冊流、登入流、邀請流、停用流）
* 抽象介面設計（API contract、資料模型、介面責任）
* 跨切關注點（安全、錯誤處理、日誌）
* 操作和部署設計考慮
* 所有 FR、NFR、BA 需求的設計映射

### Out of Scope

* 具體程式語言實作（Python、TypeScript 等）
* 框架選擇和庫選擇（FastAPI、React 細節）
* 具體的程式碼結構和檔案組織（由 CSS 處理）
* 演算法細節和具體實作模式（由 CIS 處理）
* 資料庫 SQL 或具體 ORM 配置（由 CAS 處理）
* 測試案例和測試實作（由 STS 處理）

---

## 3. Constraints

| Type | Constraint |
| ---- | ---------- |
| Baseline | 遵守 SRS 中的所有 16 項 FR 需求 |
| Baseline | 遵守 SRS 中的所有 9 項 NFR 需求 |
| Baseline | 遵守 SRS 中的所有 4 項 BA 業務規則 |
| Design | 支援多租戶隔離（組織邊界） |
| Design | Email 全域唯一性約束 |
| Design | 角色型存取控制（Admin vs Member） |
| Design | 成員配額管理（3 active members 上限） |
| Design | 邀請狀態管理（invited → active → deactivated） |
| Design | Registration URL 7 天有效期管理 |
| UI/UX | 與 `docs/design/u02-saas-organization-onboarding.md` 設計一致 |
| Tech | 遵循 `docs/engineering/stack.md` 技術棧決定 |
| Traceability | 所有設計應可追溯到 SRS 需求 |

---

## 4. Inputs

| Artifact | Required use |
| -------- | ------------ |
| SRS | 完整的 16 個 FR、9 個 NFR、4 個 BA 需求 |
| Objective o02 | 交付邊界和成功準則 |
| SRS Interview | 澄清的決定（invited 狀態名稱、7 天 URL 期限、admin 操作等） |
| UI Design Req | `u02-saas-organization-onboarding.md` UI 設計參考 |
| Tech Stack | `docs/engineering/stack.md` 技術基線 |

---

## 5. Expected Output

| Output | Path | Trace IDs | Acceptance Condition |
| ------ | ---- | --------- | -------------------- |
| SDS 主要工件 | `docs/specs/sds.md` | SDS-COMP-*、SDS-FLOW-*、SDS-INT-*、SDS-XCUT-*、SDS-ERR-*、SDS-OPS-* | 所有 SRS 需求都有設計映射；無實作細節 |

---

## 6. Traceability Rules

* 保留 `refs.objective` 和 `refs.interview`
* 在目標工件中記錄 `refs.artifact: docs/specs/sds.md`
* 記錄所有上游依賴於 `refs.upstream`
* 每個設計元件必須有穩定的 Trace ID（例如 `SDS-COMP-001`）
* Trace ID 應在此 Boundary 允許的前綴範圍內
* 不引入超出 SRS 支援的設計決定或架構選擇

### 6.1 Expected Trace IDs

* `SDS-COMP-*`: 系統元件設計
* `SDS-FLOW-*`: 互動和資料流設計
* `SDS-INT-*`: 介面和合約設計
* `SDS-XCUT-*`: 跨切關注點（安全、日誌等）
* `SDS-ERR-*`: 錯誤處理策略
* `SDS-OPS-*`: 操作和部署設計

---

## 7. Open Questions

| # | Question | Owner | Status |
| - | -------- | ----- | ------ |
| 1 | 已停用使用者的資料是否應軟刪除或硬刪除？ | SDS | open |
| 2 | 是否需要 event sourcing 或傳統事件日誌用於 audit？ | SDS | open |
| 3 | 快取策略（Redis vs 記憶體快取）是否在 SDS 範圍內？ | CIS | open |

---

## 8. Confirmation

**Status:** draft

此 Boundary 為草稿狀態，將在 SDS 產生時應用。

---

## 9. Change Control

此 Boundary 由產生技能的內部 Boundary 解析器自動建立。若 SDS 審核發現範圍偏移，應更新此 Boundary 並標記 SDS 待審核。
