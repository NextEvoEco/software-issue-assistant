---
meta:
  type: task-plan
  id: "o01-task-plan"
  title: "Frontend Style Conformance — Implementation Task Plan"
  objective: "docs/formulation/objectives/o01-frontend-style-conformance.md"
  status: "draft"
  author: human user
  generate: AI Model
  owner_role: "delivery-planner"
  created: "2026-09-10"
  updated: "2026-09-10"
refs:
  goal: "docs/formulation/goals/g01-frontend-style-conformance.md"
  objective: "docs/formulation/objectives/o01-frontend-style-conformance.md"
  requirements_baseline: "srs"
  specifications:
    - "docs/specs/srs.md"
    - "docs/specs/sds.md"
    - "docs/specs/sts.md"
    - "docs/specs/cas.md"
    - "docs/specs/cis.md"
    - "docs/specs/css.md"
  boundaries:
    - "docs/workflow/boundaries/srs-b02-frontend-style-conformance.md"
    - "docs/workflow/boundaries/sds-b02-frontend-style-conformance.md"
    - "docs/workflow/boundaries/cas-b02-frontend-style-conformance.md"
    - "docs/workflow/boundaries/cis-b02-frontend-style-conformance.md"
    - "docs/workflow/boundaries/css-b02-frontend-style-conformance.md"
    - "docs/workflow/boundaries/sts-b02-frontend-style-conformance.md"
  design_references:
    - "docs/design/components.html"
    - "docs/design/dark/_dark.css"
    - "docs/design/personal_settings.html"
    - "docs/design/ar/login.html"
  review_reports:
    - "docs/reports/review/review-srs-o01-frontend-style-conformance.md"
    - "docs/reports/review/review-sds-o01-frontend-style-conformance.md"
    - "docs/reports/review/review-cas-o01-frontend-style-conformance.md"
    - "docs/reports/review/review-cis-o01-frontend-style-conformance.md"
    - "docs/reports/review/review-css-o01-frontend-style-conformance.md"
    - "docs/reports/review/review-sts-o01-frontend-style-conformance.md"
---

# Task Plan: Frontend Style Conformance（o01）

> 產生邊界：確認的 o01 Objective + SRS v1.0.0 + SDS + CAS v0.3.0 §7 + CIS v0.3.0 §4 + CSS v0.3.0 §4 + STS v0.3.0 (b02 amendment)

---

## 1. Objective Summary

React SPA 前端（`frontend/src/`）的視覺呈現、元件樣式、互動狀態與版面結構，須完整符合 `docs/design/` HTML 設計契約，涵蓋：

- **Light theme**：16 個畫面，對齊 `docs/design/*.html`
- **Dark theme**：同 16 個畫面，對齊 `docs/design/dark/_dark.css`（Nocturne DS）
- **9 個語系**：en / zh-tw / zh-cn / ja / ko / ar / es / fr / ru，含 `ar` 完整 RTL
- **樣式系統四模組**：Token Repository、ThemeManager、LocaleManager、FontLoader

---

## 2. Specification & Boundary References

| Artifact                                                                                   | Version      | Status    |
| ------------------------------------------------------------------------------------------ | ------------ | --------- |
| SRS v1.0.0                                                                                 | o01 boundary | confirmed |
| SDS                                                                                        | o01 boundary | confirmed |
| CAS §7（CAS-FE-MOD-001～004、CAS-FE-CON-001～007、CAS-FE-INT-001～004、CAS-FE-ASSURE-001） | v0.3.0       | confirmed |
| CIS §4（DC-STYLE-001～006）                                                                | v0.3.0       | confirmed |
| CSS §4（PK-FE-STYLE-001、CL-STYLE-001～003、FN-STYLE-001/002、FL-FE-STYLE-001～004）       | v0.3.0       | confirmed |
| STS §3（UNIT-010～014、INT-012～015、E2E-009～014）                                        | v0.3.0       | confirmed |

---

## 3. Task Set

| Task ID | 標題                                                                     | Track       | 複雜度 | 依賴               |
| ------- | ------------------------------------------------------------------------ | ----------- | ------ | ------------------ |
| t01     | Gap Analysis — frontend/src/ ↔ docs/design/ 差異調查                     | technical   | S      | —                  |
| t02     | Token Repository Foundation — CSS Custom Property token 系統             | requirement | M      | t01                |
| t03     | ThemeManager — initTheme + useTheme + theme toggle E2E                   | requirement | M      | t02                |
| t04     | LocaleManager + FontLoader — dir 控制 + CJK CDN inject                   | requirement | S      | t02                |
| t05     | Bootstrap 統合 + CSP — 四模組初始化順序 + font-src                       | requirement | S      | t02, t03, t04      |
| t06     | Light Theme 16 畫面視覺合規 — 1280px + 4 breakpoints                     | requirement | L      | t02, t05           |
| t07     | Dark Theme 16 畫面視覺合規 — Nocturne DS                                 | requirement | M      | t06                |
| t08     | ar RTL 16 畫面視覺合規 — light + dark                                    | requirement | M      | t04, t06, t07      |
| t09     | 多語字型 + 元件狀態 + a11y — 9 locales + hover/focus/disabled + keyboard | requirement | M      | t04, t05, t06, t07 |

---

## 4. Dependency Graph

```
t01 (gap analysis)
 └─ t02 (token foundation)
     ├─ t03 (theme manager)   ─┐
     ├─ t04 (locale + font)   ─┼─ t05 (bootstrap + CSP)
     │                          │
     └──────────────────────────┘
          t02 + t05
            ├─ t06 (light 16 screens)
            │    └─ t07 (dark 16 screens)
            │         └─ t08 (ar RTL 16 screens) ← also needs t04
            │
            └─ t09 (fonts + states + a11y) ← also needs t04, t06, t07
```

---

## 5. Acceptance Coverage Matrix

### 5.1 SRS Trace Coverage

| SRS ID                          | Task(s)                 |
| ------------------------------- | ----------------------- |
| FR-TOKEN-001/002/003            | t02                     |
| FR-LIGHT-001/002                | t06                     |
| FR-DARK-001/002                 | t07                     |
| FR-TOGGLE-001/002/003           | t03                     |
| FR-STORE-001/002                | t03                     |
| FR-RTL-001/002                  | t04, t08                |
| FR-FONT-001 (DM Sans)           | t02                     |
| FR-FONT-002/003 (Noto Sans CJK) | t04, t09                |
| FR-COMP-001～004                | t09                     |
| FR-LOCALE-001                   | t04                     |
| NFR-PERF-001                    | t09                     |
| NFR-CSP-001                     | t05                     |
| NFR-A11Y-001                    | t09                     |
| NFR-MAINT-001 (zero hex)        | t02 (PR-blocking grep)  |
| NFR-MAINT-002 (zero logical)    | t02 (PR-blocking grep)  |
| CON-DESIGN-001                  | t06, t07, t08, t09      |
| CON-CSS-001                     | t02, t06, t07, t08, t09 |
| CON-LOGIC-001                   | t04, t08                |
| CON-FRAME-001                   | all tasks               |
| BA-CONTRACT-001                 | t06, t07                |

### 5.2 STS Trace Coverage

| STS Trace ID                               | Task |
| ------------------------------------------ | ---- |
| STS-TC-UNIT-010 (`initTheme`)              | t03  |
| STS-TC-UNIT-011 (Token completeness)       | t02  |
| STS-TC-UNIT-012 (system mode media query)  | t02  |
| STS-TC-UNIT-013 (LocaleManager mapping)    | t04  |
| STS-TC-UNIT-014 (`loadCJKFont` idempotent) | t04  |
| STS-TC-INT-012 (bootstrap sequence)        | t05  |
| STS-TC-INT-013 (useTheme hook)             | t03  |
| STS-TC-INT-014 (hex grep scan)             | t02  |
| STS-TC-INT-015 (logical properties grep)   | t02  |
| STS-TC-E2E-009 (theme toggle + persist)    | t03  |
| STS-TC-E2E-010 (light 16 screens)          | t06  |
| STS-TC-E2E-011 (dark 16 screens)           | t07  |
| STS-TC-E2E-012 (ar RTL 16 screens)         | t08  |
| STS-TC-E2E-013 (9-locale fonts)            | t09  |
| STS-TC-E2E-014 (component states + a11y)   | t09  |

### 5.3 CSS §4 Trace Coverage

| CSS Trace ID                     | Task                    |
| -------------------------------- | ----------------------- |
| PK-FE-STYLE-001                  | t02 (shared/ structure) |
| CL-STYLE-001 (useTheme)          | t03                     |
| CL-STYLE-002 (LocaleManager)     | t04                     |
| CL-STYLE-003 (FontLoader)        | t04                     |
| FN-STYLE-001 (initTheme)         | t03                     |
| FN-STYLE-002 (loadCJKFont)       | t04                     |
| FL-FE-STYLE-001 (shared/styles/) | t02                     |
| FL-FE-STYLE-002 (shared/theme/)  | t03                     |
| FL-FE-STYLE-003 (shared/locale/) | t04                     |
| FL-FE-STYLE-004 (shared/fonts/)  | t04                     |

---

## 6. Execution Constraints

1. **設計契約唯讀**：`docs/design/*.html` 為唯讀；有衝突時以設計為準，前端需調整。
2. **PR-blocking grep 掃描**：每個 PR merge 前，`grep -rE "#[0-9a-fA-F]{3,8}|rgba?\(|hsla?\(" frontend/src/` 與 `grep -rE "\b(padding|margin|border)-(left|right)\s*:" frontend/src/` 均須零 match。t02 在 CI 中建立此掃描。
3. **Token 引用規則**：所有色彩引用透過 `var(--color-*)` 取得，不得在元件 CSS 寫 hex/rgb/hsl 值。
4. **RTL 邏輯屬性**：所有水平間距使用 `padding-inline-*`、`margin-inline-*`、`border-inline-*`，無 left/right 硬編碼。
5. **字型大小基準**：`html { font-size: 14px }`（符合設計頁面）。
6. **Open Q 解決順序**：t01 gap analysis 決定 CSS 架構選型（Modules / global / 混用）；t02 前須完成此決策。t03 決定 `initTheme` 所屬位置（index.html inline vs. Vite entry）。
7. **Visual regression 工具**：屬 sts-b02 §7 Q1 human 決策；t06/t07/t08 使用人工目視比對 docs/design/，工具選型不阻擋任務執行。

---

## 7. Task-Level Handoff Rules

- 每個任務完成後，對應的 `docs/workflow/evidence/o01-t{NN}-*.md` 須記錄執行結果。
- t01 輸出的 CSS 架構決策須在 t02 開始前以書面記錄於 gap report 中。
- t05（bootstrap 統合）完成且 INT-012 通過後，才可進入 t06 視覺合規任務。
- t06 完成（light 16 screens confirmed）後，才可進入 t07（dark）。
- t07 完成後，才可進入 t08（ar RTL）。
- t09 可在 t06/t07 完成後並行進行（不阻擋 t08），但元件狀態測試需 light + dark 兩主題均可用。

---

## 8. Open Questions

| #   | 問題                                                                      | 負責方   | 狀態 | 解決時機                         |
| --- | ------------------------------------------------------------------------- | -------- | ---- | -------------------------------- |
| 1   | Gap 規模與 CSS 架構選型（CSS Modules / global / 混用）                    | AI       | open | t01 gap analysis 輸出            |
| 2   | `initTheme` 所屬位置（index.html inline script vs. Vite entry top-level） | AI/human | open | t03 設計決策                     |
| 3   | Visual regression testing 工具（Playwright vs 人工）                      | human    | open | 不阻擋任務執行；STS 定義驗收條件 |
| 4   | DM Sans woff2 bundle 目前狀態（是否已在 frontend/src/ 存在）              | AI       | open | t01 gap analysis                 |
| 5   | CSP 設定方式（HTTP header vs meta http-equiv）                            | AI/human | open | t05                              |

---

## 9. Confirmation Required

此 task plan 為 **draft** 狀態，需人工確認後方可開始任務執行。

確認前請核查：
- [ ] 9 個任務的順序與範圍符合開發能力與排程
- [ ] Visual regression 工具決策（Q3）
- [ ] Open Q2（initTheme 位置）是否在 t02 前解決

**Confirmed by:** （待人工確認）
**Confirmed at:** —
