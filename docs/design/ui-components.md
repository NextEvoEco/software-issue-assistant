# UI 元件設計要求

**專案：** Software Issue Assistant  
**最後更新：** 2026-08-25  
**用途：** 定義共享 UI 元件、設計 token、無障礙、響應式與互動規則，供 `docs/design/components.html` 與後續前端實作遵循。

---

## 適用範圍

本文件取代原先預計拆分建立的 `docs/design/tokens/*.html` 文件。所有共享元件樣式統一由：

- `docs/design/ui-components.md`：文字規格與驗收要求
- `docs/design/components.html`：實際元件樣式展示

共同維護。

---

## 設計原則

- 介面定位為支援工程師使用的作業型工具，視覺應安靜、清楚、密度適中。
- 優先支援掃描、比較、篩選、判讀狀態與重複操作。
- 卡片只用於獨立內容、重複項目、對話框或工具區塊，不將頁面段落全部做成裝飾卡片。
- 狀態不可只靠顏色傳達，必須搭配文字、圖示、數值或 ARIA 狀態。
- 字級不隨 viewport 寬度縮放；行距、欄數與間距負責響應式調整。
- 避免單一色系主導整個 UI；主色、成功、警告、錯誤與中性色需有明確角色。

---

## CSS 變數

後續 React/CSS 實作應優先沿用下列變數名稱。

```css
:root {
  --color-bg: #f4f1ec;
  --color-nav: #eeebe3;
  --color-surface: #fffefa;
  --color-card: #ffffff;
  --color-border: #e2dbd1;
  --color-border-strong: #dbd4c8;
  --color-text: #111827;
  --color-heading: #0f172a;
  --color-muted: #5f5b55;
  --color-muted-2: #a09a91;
  --color-primary: #4a6fa5;
  --color-primary-strong: #315f9f;
  --color-primary-soft: #eaf2ff;
  --color-success: #15803d;
  --color-success-soft: #ecfdf3;
  --color-danger: #b91c1c;
  --color-danger-soft: #fff1f1;
  --color-warning: #92400e;
  --color-warning-soft: #fdf9ee;
  --font-sans: "DM Sans", "Noto Sans TC", "Noto Sans SC", "Noto Sans JP", "Noto Sans KR", -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
  --space-1: 4px;
  --space-2: 8px;
  --space-3: 12px;
  --space-4: 16px;
  --space-5: 20px;
  --space-6: 24px;
  --space-8: 32px;
  --radius-sm: 6px;
  --radius-md: 8px;
  --radius-lg: 12px;
  --focus-ring: 0 0 0 3px rgba(74, 111, 165, 0.28);
}
```

---

## 色彩

| 角色      | Token             | 使用位置                             |
| --------- | ----------------- | ------------------------------------ |
| 背景      | `--color-bg`      | App 外層背景、低強調區塊             |
| 導航      | `--color-nav`     | 左側功能列背景                       |
| 工作區    | `--color-surface` | 主內容容器、輸入底色                 |
| 卡片      | `--color-card`    | 卡片、面板、對話框                   |
| 邊框      | `--color-border`  | 卡片、表格、表單控制                 |
| 主要操作  | `--color-primary` | 主要按鈕、目前頁面、進度條、選取狀態 |
| 成功      | `--color-success` | 已解析、已儲存、成功、已驗證         |
| 警告      | `--color-warning` | 低信心、待補、注意事項               |
| 錯誤/危險 | `--color-danger`  | 失敗、刪除、鎖定、拒絕存取           |
| 次要文字  | `--color-muted`   | 輔助說明、時間戳、表格次要資訊       |

---

## 排版

| 類型     | 字級    | 字重    | 行高 | 用途                 |
| -------- | ------- | ------- | ---- | -------------------- |
| 內文     | 14px    | 400     | 1.45 | 預設 UI 文字         |
| 頁面標題 | 24px    | 700     | 1.2  | 工作區頁首           |
| 區塊標題 | 15px    | 700     | 1.3  | 卡片、面板、表格標題 |
| 表單標籤 | 14px    | 600     | 1.4  | 欄位名稱、控制群組   |
| 小字     | 12-13px | 400-700 | 1.4  | 標籤、徽章、表格欄名 |
| 數值     | 30px    | 700     | 1    | 儀表板統計數字       |

支援語系需包含英文、繁體中文、簡體中文、日文、韓文、法文、西班牙文、俄文與阿拉伯文。阿拉伯文需支援 `dir="rtl"`，並確認文字對齊、焦點順序與圖示位置。

---

## 間距與尺寸

- 間距採 4px scale：`4, 8, 12, 16, 20, 24, 32`。
- 左側導航桌面寬度為 `52px`，手機為 `48px`。
- 主內容桌面 padding 為 `24px 22px 32px`，手機為 `12px`。
- 工作區頁首桌面水平 padding 為 `34px`，tablet 以下為 `22px`。
- 表單控制高度為 `44px`。
- 按鈕最小高度為 `40px`。
- 卡片 padding 為 `20px`，圓角為 `12px`。
- icon-only 導航按鈕為 `28px` 正方形，圓角為 `6px`。

---

## 響應式規則

| Breakpoint  | 規則                                                                                                          |
| ----------- | ------------------------------------------------------------------------------------------------------------- |
| `> 1040px`  | 主要 grid 可使用 3-4 欄，但需維持文字可讀與操作目標清楚。                                                     |
| `<= 1040px` | 多欄 grid 收斂為 2 欄；寬表格使用水平捲動容器。                                                               |
| `<= 720px`  | grid 收斂為 1 欄；頁首與 topline 垂直堆疊；主內容 padding 降為 `12px`；segmented control 可改為滿版直向排列。 |

任何按鈕、標籤、卡片或表格欄位都不得發生文字重疊。長字串需換行、截斷或使用合理最小寬度。

---

## WCAG 2.1 AA

- 一般文字對比至少 4.5:1，大字至少 3:1。
- 有意義的非文字元件、控制邊框、焦點框與狀態圖示對比至少 3:1。
- 所有互動元件必須可用鍵盤操作。
- 按鈕、連結、輸入、select、tabs、segmented control、custom radio card 必須有清楚 focus state。
- 表單欄位必須有可見 label 或程式化 label。
- icon-only control 必須有 `aria-label` 或 `title`。
- 對話框需使用 `role="dialog"`、`aria-modal="true"`、focus trap、Escape 關閉與焦點返回。
- toast 成功/一般狀態使用 `role="status"`；錯誤狀態使用 `role="alert"`。
- 進度條需提供文字數值或 ARIA value。
- 動效需尊重 `prefers-reduced-motion`。

---

## 元件清單

`docs/design/components.html` 必須呈現下列元件與狀態：

| 元件                      | 必要狀態                                             |
| ------------------------- | ---------------------------------------------------- |
| Button                    | primary、secondary、danger、disabled、loading、focus |
| Input / Textarea / Select | default、focus、disabled、invalid、helper text       |
| Segmented Control         | default、selected、mobile wrapping                   |
| Modal / Dialog            | 一般確認、危險確認、dirty form warning               |
| Toast / Callout           | info、success、warning、error                        |
| Table / List              | 表頭、資料列、狀態欄、水平捲動                       |
| Card / Panel              | 一般卡片、統計卡、答案卡、狀態卡                     |
| Badge / Tag / Pill        | neutral、primary、success、warning、danger           |
| Progress / Loader         | linear progress、step progress、skeleton/loading     |
| Navigation Rail           | brand、active item、hover、focus、bottom settings    |
| Language Selector         | 9 種語系、RTL Arabic                                 |
| Upload Dropzone           | idle、uploading、ready、error                        |
| Trace Tree Node           | parent、child、similarity badge、expanded state      |
| Feedback Controls         | rating、quick tags、submit disabled、New Issue、rating analytics、confirmation |

---

## 互動模式

- 導航：目前頁面使用 primary fill 與 `aria-current="page"`。
- 儲存：dirty 狀態顯示未儲存提示；成功顯示 success toast；失敗顯示 error toast 並保留 retry。
- 未儲存變更：離開 dirty page 時顯示 Save changes、Discard changes、Stay on page。
- 上傳：拖放與點擊使用同一 dropzone；狀態需顯示 Upload、Parsing、Indexing、Ready。
- 表格：篩選不造成版面跳動；Reset 回到預設條件。
- Trace Tree：節點展開/收合不得造成其他欄位重疊；相似度維持可見。
- 證據引用：點擊後顯示來源標題、欄位、摘要與 similarity。
- 回饋：未填必要評分或欄位前不可提交；`New Issue` 從 Issue Trace Chat 觸發，所有已登入使用者皆可建立；建立後需在 Feedback History 列表顯示建立者姓名、Issue 資訊、Problem Trace 欄位數量與狀態；點擊或鍵盤選取單筆紀錄後，右側 drawer 才滑出明細，明細需包含 RAG field coverage 與 New Issue 表單式唯讀輸入內容；建立 enrichment ticket 前需最終確認。
- Chat History：針對已完成 chat 的 Answer Rating 提供統計分析，需包含總覽數值、維度分數、趨勢、常見標籤、低分與待審查狀態。
- 語言：支援 English、繁體中文、简体中文、日本語、한국어、Français、Español、Русский、العربية。
- 主題：Light、Dark、System 三選一；System 需監聽作業系統主題變更。

---

## 驗收清單

- [ ] `components.html` 已呈現所有共享元件與必要狀態。
- [ ] 規格與原型使用相同 CSS 變數名稱。
- [ ] 符合 WCAG 2.1 AA 對比、鍵盤與焦點要求。
- [ ] Desktop、tablet、mobile 下沒有文字或控制重疊。
- [ ] icon-only control 有可存取名稱。
- [ ] 狀態顏色皆搭配文字或圖示。
- [ ] 個人設定語言清單包含 9 種語系與 Arabic RTL。
- [ ] RAG 15 欄位在檔案、答案、上傳完成與回饋中維持一致三分類。
