---
meta:
  type: task
  id: "o01-t04-locale-font-loader"
  title: "LocaleManager + FontLoader — dir 控制 + CJK CDN inject"
  track: "requirement"
  status: "completed"
  complexity: "S"
  estimated_duration: "1 day"
  source: "o01-task-plan"
  author: human user
  generate: AI Model
  created: "2026-09-10"
  updated: "2026-09-10"
  owner_role: "software-engineer"
refs:
  goal: "docs/formulation/goals/g01-frontend-style-conformance.md"
  objective: "docs/formulation/objectives/o01-frontend-style-conformance.md"
  requirements_baseline: "srs"
  specifications:
    - "docs/specs/srs.md"
    - "docs/specs/sds.md"
    - "docs/specs/cas.md"
    - "docs/specs/cis.md"
    - "docs/specs/css.md"
    - "docs/specs/sts.md"
  execution_boundary: "docs/workflow/boundaries/o01-t04-locale-font-loader.md"
  evidence: "docs/workflow/evidence/o01-t04-locale-font-loader.md"
  primary: "docs/design/ar/login.html"
  related:
    - "docs/workflow/tasks/o01/t02-token-repository.md"
relations:
  depends_on:
    - "docs/workflow/tasks/o01/t02-token-repository.md"
  supersedes: []
  superseded_by: null
---

# Task: LocaleManager + FontLoader — dir 控制 + CJK CDN inject

> This is an Implementation Task. Its Execution Task Boundary is at
> `docs/workflow/boundaries/o01-t04-locale-font-loader.md`.

---

## 1. Purpose

建立 `LocaleManager`（CL-STYLE-002）與 `FontLoader`（CL-STYLE-003 + FN-STYLE-002）兩個 shared 模組。LocaleManager 持有 9 locale → `{ dir, needsCJK }` 靜態 map，在語系切換時更新 `document.documentElement.dir`（`"rtl"` for ar，`"ltr"` for others）並通知 FontLoader。FontLoader 的 `loadCJKFont()` 在收到 CJK locale 通知後動態注入對應的 Noto Sans Google Fonts CDN `<link>`，對同一 locale 重複呼叫具有冪等性。完成後 ar 語系可正確啟用 RTL layout（依賴 CSS 邏輯屬性，非額外 CSS override），CJK 語系可載入 Noto Sans 字型。

---

## 2. Boundary

### In Scope

* `src/frontend/src/shared/locale/LocaleManager.ts`（CL-STYLE-002）
  - 9 locale 靜態 TypeScript map：`{ dir: "rtl" | "ltr", needsCJK: boolean, cjkScript?: CJKScript }`
  - `document.documentElement.dir` 設定
  - 通知 FontLoader（呼叫 `loadCJKFont`）
* `src/frontend/src/shared/fonts/FontLoader.ts` + `loadCJKFont()` function（CL-STYLE-003、FN-STYLE-002）
  - 接受 `"zh-TW" | "zh-CN" | "ja" | "ko"` 參數
  - 動態建立 `<link rel="stylesheet">` 並 append 至 `<head>`
  - 冪等性保護（相同 locale 不重複注入）
  - CDN URL 格式：`https://fonts.googleapis.com/css2?family=Noto+Sans+{TC|SC|JP|KR}:wght@400;500;700&display=swap`
* 9 個 locale 的對應 CDN URL 靜態 map

### Out of Scope

* i18n 字串翻譯檔案 / react-i18next 設定 — 屬既有實作
* LocaleManager 的 UI（語系切換控制項在 Personal Settings，屬 t06 視覺合規）
* Bootstrap 整合 — 屬 t05
* RTL 元件 CSS 的邏輯屬性遷移 — 屬 t06/t08

---

## 3. Must / Must Not

### Must

* `ar` → `dir="rtl"`、其餘 8 locale → `dir="ltr"`（CAS-FE-CON-002）
* CJK locale（zh-TW、zh-CN、ja、ko）觸發 FontLoader inject；ar/en/es/fr/ru 不觸發
* 同一 locale 重複呼叫 `loadCJKFont` → `<head>` 中只有一個對應 CDN `<link>`（冪等）
* 注入的 `<link>` href 包含 `fonts.googleapis.com`（NFR-CSP-001）
* Noto Sans CDN URL 各 CJK script 獨立：TC → `Noto+Sans+TC`，SC → `Noto+Sans+SC`，JP → `Noto+Sans+JP`，KR → `Noto+Sans+KR`

### Must Not

* DM Sans 從 Google Fonts CDN 載入（DM Sans 屬 t02 的 same-origin bundle，CAS-FE-CON-005）
* LocaleManager 管理 i18n 字串或 react-i18next context
* `<link>` inject 在 non-CJK locale 觸發

---

## 4. Inputs

| Artifact                       | Source                                        |
| ------------------------------ | --------------------------------------------- |
| Token Repository CSS（已建立） | `src/frontend/src/shared/styles/`（t02 輸出） |
| ar RTL 設計參考                | `docs/design/ar/login.html`                   |
| CJK font CDN URL 規格          | CIS DC-STYLE-004 / CAS-FE-INT-003             |

---

## 5. Outputs

| Artifact                      | Path                                                     |
| ----------------------------- | -------------------------------------------------------- |
| LocaleManager 模組            | `src/frontend/src/shared/locale/LocaleManager.ts`        |
| FontLoader 模組 + loadCJKFont | `src/frontend/src/shared/fonts/FontLoader.ts`            |
| LocaleManager 單元測試        | `src/frontend/src/shared/locale/__tests__/`              |
| FontLoader 單元測試           | `src/frontend/src/shared/fonts/__tests__/`               |
| Execution Task Boundary       | `docs/workflow/boundaries/o01-t04-locale-font-loader.md` |
| Evidence                      | `docs/workflow/evidence/o01-t04-locale-font-loader.md`   |

---

## 6. Acceptance Criteria

* [x] `ar` 語系 → `document.documentElement.getAttribute("dir") === "rtl"`（STS-TC-UNIT-013）
* [x] zh-TW/zh-CN/ja/ko → `dir="ltr"` + FontLoader 收到對應 locale 通知（STS-TC-UNIT-013）
* [x] en/es/fr/ru → `dir="ltr"` + FontLoader 不收到 CJK 通知（STS-TC-UNIT-013）
* [x] `loadCJKFont("zh-TW")` 兩次 → `<head>` 中僅一個 Noto Sans TC CDN `<link>`（STS-TC-UNIT-014）
* [x] `loadCJKFont("ja")` → 存在 Noto Sans JP CDN `<link>`（STS-TC-UNIT-014）
* [x] 非 CJK 呼叫不注入任何 `<link>`（STS-TC-UNIT-014）
* [x] 所有注入 `<link>` 的 href 包含 `fonts.googleapis.com`（STS-TC-UNIT-014、NFR-CSP-001）
* [x] grep 掃描零 match（CAS-FE-ASSURE-001）

---

## 7. Test Plan

```bash
# STS-TC-UNIT-013：LocaleManager 單元測試
npm run test:unit -- --grep "LocaleManager"

# STS-TC-UNIT-014：loadCJKFont 冪等單元測試
npm run test:unit -- --grep "loadCJKFont"

# PR-blocking grep（由 t02 建立）
npm run lint:colors && npm run lint:rtl

# 手動驗證：
# 1. 切換語系至 ar
#    document.documentElement.getAttribute("dir") === "rtl"
# 2. 切換至 zh-TW
#    document.head.querySelector('link[href*="Noto+Sans+TC"]') 存在
# 3. 再次切換至 zh-TW（重複）
#    document.head.querySelectorAll('link[href*="Noto+Sans+TC"]').length === 1
```

---

## 8. Notes

- LocaleManager 的 9 locale 對應：`en`, `zh-TW`, `zh-CN`, `ja`, `ko`, `ar`, `es`, `fr`, `ru`。CIS 原文寫的是 `de` 而非 `ru`，以 SRS 和 o01 objective 為準（9 locale 含 `ru`）。
- `loadCJKFont` 的冪等性可透過檢查 `<head>` 中是否已存在同一 href 的 `<link>` 來實現。
- CSP `font-src` header 設定屬 t05（bootstrap + CSP 任務）；t04 只負責 CDN URL 格式正確。
- `display=swap` 參數需加入 Noto Sans CDN URL 以控制 FOUT 行為（`…&display=swap`）。
