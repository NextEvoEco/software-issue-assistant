---
meta:
  type: boundary
  id: "cas-b02-saas-organization-onboarding"
  title: "CAS Boundary: SaaS Organization Onboarding"
  target: "cas"
  operation: "specification"
  requirements_baseline: "not_applicable"
  input_requirements_baseline: "not_applicable"
  output_requirements_baseline: "not_applicable"
  phase: "specification"
  status: "draft"
  creation_method: "generate"
  author: human user
  generate: AI Model
  owner_role: "coding-architect"
  created: "2026-08-13"
  updated: "2026-08-13"
refs:
  objective: "docs/formulation/objectives/o02-saas-organization-onboarding.md"
  artifact: "docs/specs/cas.md"
  interview: ""
  impact_report: ""
  upstream:
    - "docs/engineering/stack.md"
  source_artifacts: []
  primary: "docs/engineering/stack.md"
  related:
    - "docs/specs/srs.md"
    - "docs/specs/sds.md"
relations:
  depends_on:
    - "docs/engineering/stack.md"
  supersedes: []
  superseded_by: null
  derived_from: []
  merged_from: []
trace_ids:
  expected:
    - "CAS-ARCH-*"
    - "CAS-LAYER-*"
    - "CAS-MODULE-*"
    - "CAS-INTERFACE-*"
    - "CAS-CONSTRAINT-*"
---

# Boundary: CAS — SaaS Organization Onboarding

## 1. Purpose

此 Boundary 控制 CAS（編碼架構規格）的產生範圍。CAS 應定義編程層級的架構約束、技術棧決定、模組組織、框架選擇和介面契約。

此 Boundary 確保 CAS 保持技術層級的決定框架，獨立於抽象設計（SDS），並為後續的實作策略（CIS）和程式碼結構（CSS）提供基礎。

---

## 2. Scope

### In Scope

* 編程架構層級（Python FastAPI、TypeScript React）
* 技術棧決定（Python 3.12、FastAPI、React、SQLite、ChromaDB）
* 模組責任邊界（後端 service 層、前端 component 層、資料訪問層）
* 框架級的架構約束（FastAPI 路由層級、React component 層級）
* 編程層介面設計（API 請求/回應模式、module 依賴樹、資料結構）
* 多租戶架構在編程層的具體化（scope 參數傳遞、認證上下文）
* 技術堆棧中的跨切關注點（認證、授權、錯誤處理）

### Out of Scope

* 具體實作細節和演算法（由 CIS 和 CSS 處理）
* 詳細的程式碼結構和檔案組織（由 CSS 處理）
* 抽象設計決定（由 SDS 處理）
* 具體 SQL 或 ORM 配置（由 CSS/CIS 處理）
* 單元測試和測試實作（由 STS 處理）
* 部署環境和 CI/CD 配置

---

## 3. Constraints

| Type | Constraint |
| ---- | ---------- |
| Tech Stack | Python 3.12、FastAPI、TypeScript React、SQLite、ChromaDB |
| Architecture | Layered architecture：Presentation / Application / Data |
| Multi-tenancy | organization/product/user scope 必須透過編程層傳遞 |
| Authentication | Server-side authenticated user context（實作細節由 CIS 決定） |
| Authorization | Scope-based RBAC（admin vs member） |
| API Contract | REST API with JSON request/response |
| Isolation | 每個組織、產品、使用者的資料邊界 |
| Tech Reference | 遵循 `docs/engineering/stack.md` 技術棧決定 |

---

## 4. Inputs

| Artifact | Required use |
| -------- | ------------ |
| Objective o02 | 架構邊界和交付範圍 |
| Engineering Stack | 已確認技術棧基線（Python、FastAPI、React、SQLite、ChromaDB） |
| SRS | 需求參考（不作為直接依賴） |
| SDS | 抽象設計參考（CAS 將其具體化） |

---

## 5. Expected Output

| Output | Path | Trace IDs | Acceptance Condition |
| ------ | ---- | --------- | -------------------- |
| CAS 主要工件 | `docs/specs/cas.md` | CAS-ARCH-*、CAS-LAYER-*、CAS-MODULE-*、CAS-INTERFACE-*、CAS-CONSTRAINT-* | 所有技術棧決定都有架構映射；無實作細節 |

---

## 6. Traceability Rules

* 保留 `refs.objective` 和技術堆棧參考
* 記錄所有上游依賴（engineering stack）
* 每個架構元件必須有穩定 ID（CAS-ARCH-*、CAS-LAYER-*、CAS-MODULE-*、CAS-INTERFACE-*、CAS-CONSTRAINT-*）
* 所有架構約束應可追溯到技術棧決定或 SRS/SDS 需求

---

## 7. Open Questions

無——CAS 可立即產生

---

## 8. Confirmation

**Status:** draft

此 Boundary 為草稿狀態，將在 CAS 產生時應用。
