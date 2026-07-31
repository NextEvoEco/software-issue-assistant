# Task: SegmentedControl 元件（含鍵盤導航）

**ID:** t01-segmented-control  
**Phase:** 1 - Foundation  
**Priority:** 🔴 Critical  
**Status:** 進行中（核心功能完成，設計 token 與測試警告待處理）
**Objective Ref:** `.devflow/objective/o02-personal-interface-settings.md` §2.1  
**Design Ref:** `.devflow/design/README.md` §3.5  
**Date Created:** 2026-07-30  

---

## 1. Objective

實作可複用的 SegmentedControl 元件，用於 Personal Settings 頁面的語言（Language Card）和主題（Appearance Card）選擇。元件須支援鍵盤導航（Tab、Left/Right 箭鍵、Space/Enter）與無障礙標籤（role、aria-checked）。

---

## 2. Scope

### 2.1 Component API

```typescript
interface SegmentedControlProps {
  options: {
    label: string;      // 選項標籤（例如 "繁體中文"）
    value: string;      // 選項值（例如 "zh-TW"）
    disabled?: boolean; // 是否禁用（例如 "Soon" 語言）
  }[];
  value: string;        // 目前選定的值
  onChange: (value: string) => void; // 值變更回調
  optionSlot?: ReactNode; // 可選的 leading preview swatch (18×13)
  disabledOption?: string; // 禁用選項提示文案（例如 "Soon"）
}
```

### 2.2 Visual Design

- **Track:** `display: flex; gap: 4; padding: 4;` bg `bg.track` (dark: `dark.bg.track` + border)
- **Option base:** `flex: 1`, center, `gap: 7`, padding `9 12`, radius `8`, 12.5px font
- **Selected (light):** bg white, border `1px blue.primary`, text primary, weight 600, shadow
- **Selected (dark):** bg `dark.bg.segActive`, border `1px dark.blue.primary`, text primary, weight 600
- **Unselected:** transparent bg, text `text.body` / `dark.text.muted`, weight 500
- **Disabled:** text `text.disabled`, cursor not-allowed, trailing "Soon" chip

### 2.3 Keyboard Interaction

| Key               | Behavior                             |
| ----------------- | ------------------------------------ |
| `Tab`             | 進入/離開控制項；焦點停在 track 層級 |
| `Left Arrow`      | 在選項間向左移動；改變選定項目       |
| `Right Arrow`     | 在選項間向右移動；改變選定項目       |
| `Space` / `Enter` | 選擇當前聚焦選項（觸發 onChange）    |

**行為規範：**
- 若無迴圈導航，Left Arrow 在第一項時應保持在第一項
- Right Arrow 在最後項時應保持在最後項
- 禁用選項應被跳過（Left/Right 導航不停留在禁用項）

### 2.4 Accessibility

- `role="radiogroup"` 在 track 層級
- 每個選項 `role="radio" aria-checked="true|false"`
- 選定選項 `aria-current="true"` 或 `aria-selected="true"`
- 禁用選項 `aria-disabled="true"`
- 整體 `aria-label` 或 `aria-labelledby`（例如 "Language selection"）

---

## 3. Acceptance Criteria

- ✓ 元件可接收 options 陣列、value 與 onChange callback
- ✓ 選定選項顯示為白色背景 + 藍色邊框（淺色）/ dark token（深色）
- ✓ 點擊選項時觸發 onChange，value 改變，UI 即時反映
- ✓ 支援 `disabled: true` 的選項，顯示為灰色 + "Soon" 標籤，不可點擊
- ✓ `Tab` 鍵可進入控制項，焦點明顯（blue 邊框或 outline）
- ✓ `Left/Right` 箭鍵在選項間移動，禁用選項被跳過，value 隨之改變
- ✓ `Space` / `Enter` 鍵選擇當前聚焦選項
- ✓ ARIA 標籤正確（role、aria-checked、aria-disabled）
- ✓ 淺色和深色主題均正確渲染（使用 token 變數）
- ✓ 支援 optionSlot（預覽色塊，18×13）的可選渲染
- ✓ Unit test 覆蓋渲染、點擊、鍵盤導航

---

## 4. Technical Details

### 4.1 File Location
- Component: `src/components/SegmentedControl.tsx`
- Styles: `src/components/SegmentedControl.module.css` 或 Tailwind
- Tests: `src/components/__tests__/SegmentedControl.test.tsx`

### 4.2 Dependencies
- React 18+
- 設計 token（CSS 變數或 Tailwind config）
- 無需額外 UI 庫（自建或使用既有設計系統）

### 4.3 State Management
- 元件狀態：焦點索引（用於鍵盤導航）
- 父元件狀態：選定值（via props + onChange）

### 4.4 Browser Support
- Chrome / Safari / Firefox（最近 2 版本）
- 鍵盤導航在所有瀏覽器中一致

---

## 5. Implementation Notes

### 5.1 Keyboard Focus Management
使用 `useRef` 追蹤焦點索引，Left/Right 箭鍵時更新索引但不直接改變 value；Space/Enter 時才觸發 onChange。

### 5.2 Disabled Option Handling
Left/Right 導航時，若下一個選項被禁用，繼續向同方向移動直到找到啟用選項；若所有剩餘選項均禁用，保持在目前選項。

### 5.3 Dark Mode
使用 CSS 變數或 Tailwind `dark:` 前綴。檢查設計 token 中的 dark.bg.track、dark.blue.primary 等值。

### 5.4 Preview Swatch
若傳入 optionSlot，在選項標籤前渲染 18×13 的預覽色塊（用於主題選擇時）。color：light/dark/system 各自對應不同漸層。

---

## 6. Deliverables

- [x] SegmentedControl.tsx — 完整元件實作
- [x] SegmentedControl.module.css / Tailwind styles
- [x] SegmentedControl.test.tsx — 單元測試（≥85% coverage）
- [x] Storybook story（可選） — 互動式文件

---

## 7. Dependencies & Blockers

- **依賴：** 設計 token 確認（§3 Primitives）
- **無 blockers** — 獨立實作

---

## 8. Estimation & Timeline

- **估算：1.5 天**
  - 實作：1 天
  - 測試 + 重構：0.5 天

---

## 9. Review Checklist

- [ ] 渲染無誤，淺色/深色均正確；互動狀態已實作，但
      `SegmentedControl.module.css` 仍有 5 處 raw color，未符合設計規範
      「token definitions 以外不得出現 raw hex/color」。
- [x] 點擊選項立即改變 UI；受控元件會呼叫 `onChange`，目前 preview host
      會同步更新父層 state。
- [x] Tab 可進入、Left/Right/Space/Enter 鍵盤導航完整。
- [x] 禁用選項正確顯示與跳過。
- [x] ARIA 標籤正確；包含 `radiogroup`、`radio`、`aria-checked`、
      `aria-disabled`，目前使用端有提供 accessible name。
- [x] Unit test 通過，coverage ≥85%；既有 evidence 記錄 6 passed，
      `SegmentedControl.tsx` statements 98.74%。
- [ ] 無 console 警告或錯誤；既有 evidence 明載 user-event focus update
      仍產生 `act()` warnings。

---

## 10. Notes

- 元件須可在 Language Card（5 個選項）與 Appearance Card（3 個選項）中複用
- Appearance Card 中每個選項帶 18×13 preview swatch
- 若後續需要擴展至其他選擇場景，應保持 API 穩定性
- 2026-07-31 review：本機 Vitest 程序未產生輸出並持續停滯，已停止程序；
  checklist 的 test/coverage 勾選依據既有
  `.devflow/evidence/o02/e01-segmented-control.md`。
- 2026-07-31 review：`npm run build` 未通過，錯誤位於
  `src/hooks/useTranslation.ts` 的 i18next namespace 型別，屬 t02 整合問題，
  不直接否定 SegmentedControl 的既有 unit coverage，但 O02 整體仍不可驗收。
