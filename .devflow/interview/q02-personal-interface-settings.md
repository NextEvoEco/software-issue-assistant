# Interview: 個人化介面設定

**ID:** g02-personal-interface-settings  
**Intent Ref:** `.devflow/intent/g02-personal-interface-settings.md`  
**Date:** 2026-07-30  
**Status:** ready-for-discussion

---

## 1. Interview Objective

確認以下方面，降低 objective 定義時的歧義：

1. **頭像上傳與驗證流程** — 前端/後端驗證責任、錯誤提示文案
2. **語言選項管理** — 硬編碼 vs API 驅動、擴展新語系的流程
3. **主題跨分頁同步** — 多分頁瀏覽器上的行為期望
4. **狀態轉移邊界** — Cancel、Save、錯誤恢復的精確流程
5. **無障礙驗收標準** — 鍵盤導航、屏幕閱讀器支援的具體要求

---

## 2. Key Questions & Assumptions

### 2.1 頭像上傳與驗證

**Q1.1:** 頭像上傳驗證應在前端或後端進行？

- **前端驗證：** 大小檢查（≤2 MB）、格式檢查（PNG/JPG）、尺寸檢查。
- **後端驗證：** 重複檢查上述項目，以防前端被繞過。

**假設：** 前端負責即時反饋，後端負責終局驗證；兩端均應檢查。

---

**Q1.2:** 頭像上傳失敗時的錯誤訊息應由誰決定（產品 / 設計 / 工程）？

**現有候選訊息：**
- "檔案大小不能超過 2 MB"（超過大小）
- "只支援 PNG 或 JPG 格式"（格式錯誤）
- "上傳失敗，請重試"（網路或伺服器錯誤）
- "頭像格式不支援"（客戶端側驗證）

**待確認：**
- [ ] 產品端是否已有統一的錯誤訊息指南？
- [ ] 上傳失敗時是否顯示 toast 或 inline 錯誤？
- [ ] 失敗後是否允許立即重試或需要等待？

---

**Q1.3:** 頭像上傳是否應支援圖片裁剪或預覽？

**假設：** 不支援；直接上傳，後端可進行圖片優化或縮放。

**待確認：**
- [ ] 需要圖片裁剪功能嗎？
- [ ] 上傳後是否在本地預覽或等待伺服器返回？

---

### 2.2 語言選項管理

**Q2.1:** 介面語言選項應硬編碼還是由 API 提供？

**硬編碼方案：**
```javascript
const locales = [
  { label: "繁體中文", value: "zh-Hant" },
  { label: "English", value: "en" },
  { label: "日本語", value: "ja", disabled: true, soon: true }
];
```

**API 驅動方案：**
```javascript
GET /api/locales → { locales: [...], supported: ["zh-Hant", "en"] }
```

**假設：** 短期硬編碼（維護簡單），長期可切換至 API 驅動。

**待確認：**
- [ ] 目前支援的語系是否會經常變更？
- [ ] 是否需要 feature flag 來控制語系可見性？
- [ ] 新增語系時是否需要翻譯檔案的動態載入？

---

**Q2.2:** 語言變更是否應立即生效（無頁面重載）？

**假設：** 是；使用 React state 或 context 切換 i18n provider，介面標籤立即更新。

**待確認：**
- [ ] 是否會導致某些動態內容未被翻譯（例如從 API 返回的文案）？
- [ ] 語言切換時是否應顯示短暫的載入指示？

---

**Q2.3:** 新增語言支援時應更新哪些檔案？

**候選清單：**
1. 前端 i18n 設定檔（翻譯鍵值對）
2. SegmentedControl 選項資料
3. 後端 API 或設定檔（supported locales）
4. 文件（README、i18n 貢獻指南）

**待確認：**
- [ ] 翻譯檔案的儲存位置和格式？（JSON、YAML、專業 i18n 工具）
- [ ] 誰負責提供翻譯內容？（工程師、翻譯團隊、社群）

---

### 2.3 主題跨分頁同步

**Q3.1:** 使用者在一個瀏覽器分頁改變主題，是否應在其他分頁同步？

**方案 A — 無同步（獨立狀態）：**
- 每個分頁維護自己的主題狀態。
- 刷新頁面後，再從 `GET /api/me` 載入最新設定。

**方案 B — 本機同步（LocalStorage 事件）：**
- 主題變更時寫入 localStorage。
- 其他分頁監聽 `storage` 事件，自動更新。

**方案 C — 伺服器同步（WebSocket 或 Polling）：**
- 主題變更時立即推送至伺服器，其他分頁輪詢或透過 WebSocket 接收。

**假設：** 方案 B（本機同步）；簡單且無伺服器負荷。

**待確認：**
- [ ] 產品期望的跨分頁同步程度？
- [ ] 是否需要支援跨裝置同步（例如桌面和手機）？

---

**Q3.2:** 使用者在一個分頁點擊 Save，另一個分頁應如何反應？

**假設：** 另一分頁監聽 storage 事件，自動重新整理主題（如果變更）；不需顯示通知。

**待確認：**
- [ ] 是否需要用戶通知（例如 "Settings saved on another tab"）？

---

### 2.4 狀態轉移與錯誤處理

**Q4.1:** 若 Save 中點擊 Cancel，是否允許？

**方案 A — 禁用：**
- Save 中時 Cancel 按鈕禁用，防止狀態混亂。

**方案 B — 允許：**
- 允許取消進行中的 PATCH 請求（使用 AbortController）。
- 使用者改變主意可立即復原。

**假設：** 方案 A（禁用）；避免競態條件。

**待確認：**
- [ ] 使用者期望的取消能力？
- [ ] 如果 Save 卡住（例如網路延遲），應等待多久後才逾時？

---

**Q4.2:** API 失敗後（例如 500 錯誤），如何復原？

**方案 A — 保留表單值：**
- 表單值不變；顯示錯誤訊息。
- 使用者修正後重試。

**方案 B — 重新載入：**
- 點擊「重試」時，重新呼叫 `GET /api/me` 恢復上次保存值，清除錯誤。

**假設：** 方案 A；保留使用者輸入，允許局部修正後重試。

**待確認：**
- [ ] 錯誤訊息應如何呈現？（banner / inline / toast）
- [ ] 「重試」按鈕應何時出現？

---

**Q4.3:** 使用者修改欄位值後，是否應自動清除之前的錯誤訊息？

**假設：** 是；表示「狀態已改變」，之前的錯誤不再相關。

**待確認：**
- [ ] 是否有特定欄位的驗證規則（例如 displayName 長度限制）？

---

### 2.5 無障礙驗收標準

**Q5.1:** SegmentedControl 應支援哪些鍵盤操作？

**標準無障礙模式：**
- `Tab` — 進入/離開控制項。
- `Left Arrow` / `Right Arrow` — 在選項間移動。
- `Space` / `Enter` — 選擇當前項目。

**假設：** 上述三項均應支援。

**待確認：**
- [ ] 是否需要迴圈導航（最後項目 → Right Arrow → 第一項目）？
- [ ] 是否需要 `Home` / `End` 鍵支援？

---

**Q5.2:** TextField 與 read-only 欄位的無障礙標籤如何區分？

**假設：**
- 可編輯欄位：`<input aria-label="Display name">`
- 唯讀欄位：`<div role="region" aria-label="Email (read-only)">...` 或 lock icon `aria-label="Email is read-only, managed by SSO"`。

**待確認：**
- [ ] 是否使用原生 `<input>` 或客製組件？
- [ ] 唯讀欄位是否應標記為 `aria-disabled` 或類似屬性？

---

**Q5.3:** 語言與主題變更時，是否需要屏幕閱讀器宣告？

**假設：** 是；使用 `aria-live` 或類似機制宣告 "Language changed to English" / "Theme changed to Dark"。

**待確認：**
- [ ] 宣告時機與文案由誰決定？（設計 / UX / 無障礙團隊）

---

### 2.6 效能與載入

**Q6.1:** Personal Settings 頁面首次載入時，應如何處理？

**流程：**
1. 使用者導航至 `/settings`。
2. 頁面顯示骨架屏或空白狀態。
3. `GET /api/me` 返回使用者資料。
4. 表單填入資料。

**假設：** 無須預先快取；每次進入頁面都重新載入。

**待確認：**
- [ ] 是否需要快取使用者資料以加快後續進入？
- [ ] 若 `GET /api/me` 失敗，應顯示什麼？

---

**Q6.2:** 主題預覽是否應在使用者每次點擊時重新渲染？

**假設：** 是；預覽為靜態 SVG 或 DOM 副本，點擊選項時立即切換。

**待確認：**
- [ ] 是否需要過渡動畫（例如淡入/淡出）？

---

## 3. Confirmed Decisions

以下決策已在 intent 中確認，無須重新討論：

| 決策       | 確認內容                                                             |
| ---------- | -------------------------------------------------------------------- |
| 路由       | `/settings`                                                          |
| 身份識別   | 僅修改登入使用者資料；電子郵件唯讀                                   |
| 語言預設   | `zh-Hant`（繁體中文）                                                |
| 主題選項   | Light / Dark / System                                                |
| UI 元件    | SegmentedControl（語言 & 主題）；TextField（顯示名稱）；ThemePreview |
| 頭像大小   | 56×56 圓形；上傳限制 ≤2 MB、PNG/JPG                                  |
| 佈局       | 三個卡片（Account / Language / Appearance）；max-width 740px         |
| 顏色系統   | 全部透過 token 層；支援淺色與深色                                    |
| 資料持久化 | 跨工作階段保留；與登入使用者 ID 綁定                                 |

---

## 4. Open Questions & Handoff Items

### 已確認的事項

- [x] **Q1.1** — 頭像驗證責任 → **前端驗證**
- [x] **Q1.2 ~ Q1.5** — 頭像規格與上傳流程 → **256×256、自動縮放/裁剪、Inline 錯誤、可立即重試**
- [x] **Q2.1 ~ Q2.5** — 語言選項管理 → **i18n 對照檔、初期全部語言、儲存後 reload**
- [x] **Q3.1 ~ Q3.2** — 跨分頁同步行為 → **重新整理後才同步**
- [x] **Q4.1 ~ Q4.3** — 狀態轉移與錯誤處理 → **Cancel 禁用、保留表單值、錯誤自動清除**
- [x] **Q5.1 ~ Q5.3** — 無障礙支援 → **基本鍵盤操作、暫不實現屏幕閱讀器宣告**
- [x] **Q6.1 ~ Q6.2** — 效能與動畫 → **每次重新載入、淡入/淡出動畫**

---

## 5. Interview Outcomes (To Be Filled In)

### 5.1 Stakeholder Responses

**參與者：** Product Owner / 開發團隊  
**日期：** 2026-07-30  
**摘要：** 已確認個人化介面設定功能的 14 項關鍵決策，涵蓋頭像、語言、主題、狀態管理、無障礙及效能等面向。

**決策記錄：**

#### 🎯 頭像驗證 (Q1.1)
- **決定：** 前端驗證負責
- **理由：** 提供即時反饋給使用者

#### 📐 頭像規格與上傳流程 (Q1.2 ~ Q1.5)
- **決定：** 推薦尺寸 256×256、自動縮放/裁剪；檔案限制 ≤2 MB、PNG/JPG；失敗時卡片內 inline 錯誤、可立即重試
- **理由：** 簡化使用者流程，即時反饋

#### 🌐 語言選項管理 (Q2.1 ~ Q2.5)
- **決定：** 使用 i18n 對照檔案（`src/i18n/locales/{locale}.json`）；初期支援 `zh-TW`、`zh-CN`、`en`、`ja`、`ko` 等常用語言；語言變更後存檔並 reload 頁面
- **理由：** i18n 對照檔是業界標準，便於擴充；儲存後 reload 確保前後端狀態一致

#### 📱 主題跨分頁同步 (Q3.1 ~ Q3.2)
- **決定：** 重新整理後才同步；不自動推播
- **理由：** 避免複雜的跨分頁通訊機制，簡化實作

#### 💾 狀態轉移與錯誤處理 (Q4.1 ~ Q4.3)
- **決定：** Save 中 Cancel 按鈕禁用；API 失敗時保留表單值 + 顯示 inline 錯誤 + 允許重試；修改表單時自動清除錯誤訊息
- **理由：** 防止競態條件、保留使用者輸入、清晰的錯誤恢復流程

#### ♿ 無障礙支援 (Q5.1 ~ Q5.3)
- **決定：** SegmentedControl 支援基本鍵盤操作（Tab、Left/Right、Space/Enter）；暫不實現屏幕閱讀器動態宣告
- **理由：** 優先實現基本無障礙，屏幕閱讀器支援可作為後續改進項

#### ⚡ 效能與動畫 (Q6.1 ~ Q6.2)
- **決定：** 每次進入 Personal Settings 都重新呼叫 `GET /api/me`；Live Preview 採淡入/淡出過渡動畫（200ms）
- **理由：** 確保資料一致性；提升視覺體驗

---

### 5.2 Clarifications & Refinements

*基於涉户反饋，對 intent 的調整或澄清。*

**調整範例：**
- displayName 長度限制改為 50 字（而非無限制）
- 主題預覽應支援即時過渡動畫（200ms）
- 語言選項由 API 提供，支援動態添加

---

## 6. Next Steps

### To Objective

當以下條件滿足時，可進入 objective 定義：

1. ✓ 上述所有 open questions 均獲得確認回答。
2. ✓ 與涉户的訪談已完成並記錄於 §5。
3. ✓ 無須進一步的需求澄清。
4. ✓ 技術團隊已確認實現難度與資源估算。

### Interview 轉 Objective

```markdown
.devflow/objective/o02-personal-interface-settings.md
├── Scope (from intent § 3 + interview outcomes)
├── Tasks (derived from scope)
├── Constraints (from intent § 4 + interview clarifications)
├── Success Criteria (from intent § 5)
└── Reference (intent + interview)
```

---

## 7. Reference

- **Intent:** `.devflow/intent/g02-personal-interface-settings.md`
- **Goal:** `.devflow/goal/g02-personal-interface-settings.md`
- **Design Spec:** `.devflow/design/README.md` §5.2
- **Design Mockup:** `.devflow/design/Personal Settings.html`
