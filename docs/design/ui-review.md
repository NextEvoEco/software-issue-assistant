# 設計文件審查報告

**審查日期：** 2026-08-25  
**審查對象：** `docs/design/*.html`, `docs/design/ui-requirements.md`, `docs/design/ui-components.md`  
**審查等級：** Medium Effort  

---

## 審查摘要

| 項目 | 狀態 |
| --- | --- |
| 共享 UI 規格 | 已由 `docs/design/ui-components.md` 以繁體中文維護 |
| Token 元件展示 | 已由 `docs/design/components.html` 統一取代 `docs/design/tokens/*.html` |
| 個人設定頁 | 已改為 `docs/design/personal_settings.html` |
| 舊 `settings_components.html` 連結 | 已移除 |
| 本地 HTML 連結 | 已檢查，目標存在 |

---

## 已解決項目

### 1. Token 元件檔案缺失

原先規劃的下列檔案不再需要個別建立：

- `docs/design/tokens/buttons.html`
- `docs/design/tokens/inputs.html`
- `docs/design/tokens/modals.html`
- `docs/design/tokens/toasts.html`
- `docs/design/tokens/tables.html`
- `docs/design/tokens/cards.html`
- `docs/design/tokens/badges.html`
- `docs/design/tokens/progress.html`
- `docs/design/tokens/loaders.html`

替代方案：

- 使用 `docs/design/components.html` 集中呈現所有共享元件樣式。
- 使用 `docs/design/ui-components.md` 維護設計 token、WCAG 2.1 AA、響應式與互動規則。

### 2. 設計系統文件缺失

原先列為缺失的設計系統文件已合併到 `docs/design/ui-components.md`：

- 色彩
- 排版
- 間距
- CSS 變數
- WCAG 2.1 AA 合規
- 響應式規則
- 互動模式

### 3. 個人設定檔名

`settings_components.html` 已改為 `personal_settings.html`，並已更新既有 HTML 側欄連結。

### 4. 個人設定語系

`personal_settings.html` 已支援：

- English
- 繁體中文
- 简体中文
- 日本語
- 한국어
- Français
- Español
- Русский
- العربية

阿拉伯文選項已使用 RTL 顯示規則，後續產品實作仍需支援完整頁面或元件層級 `dir="rtl"`。

---

## 尚待補強

| 項目 | 建議位置 | 驗收重點 |
| --- | --- | --- |
| 角色權限矩陣 | `user_management.html` 或新 admin permissions 原型 | Role x Permission、鍵盤可操作、狀態不只靠顏色 |
| 證據引用展開 | `search_components.html` 或 `trace_tree.html` | 點擊/鍵盤展開、來源、欄位、excerpt、similarity |
| 回饋提交最終確認 | `issue_trace_chat.html` | 明確摘要、確認/取消、焦點管理 |

---

## 驗證紀錄

- 已檢查 root `docs/design/*.html` 的本地 `href` 目標，結果皆存在。
- 已確認 `ui-requirements.md` 指向 `ui-components.md` 與 `components.html`。
- 已確認 `components.html` 呈現 Button、Input、Modal、Toast、Table、Card、Badge、Progress、Loader、Navigation、Language、Upload、Trace Tree、Feedback 等元件。

---

**審查結論：** 共享 UI 設計文件與元件展示頁已可作為後續前端實作依據。
