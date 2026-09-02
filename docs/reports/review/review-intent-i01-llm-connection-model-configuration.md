---
meta:
  type: review-report
  id: "review-intent-i01-llm-connection-model-configuration"
  status: "approved"
  author: human user
  generate: AI Model
  owner_role: "product-manager"
  target: "intent"
  target_artifact: "docs/formulation/intents/i00-software-issue-assistant-product-baseline.md"
  created: "2026-08-31"
  updated: "2026-08-31"
  confirmation_update: "i01-llm-connection-model-configuration.md meta.status 依 Rule 7 設為 confirmed"
refs:
  goal: "docs/formulation/goals/g00-product-goals-roadmap.md"
  objective: "docs/formulation/objectives/o00-software-issue-assistant-product-baseline.md"
  target: "docs/formulation/intents/i00-software-issue-assistant-product-baseline.md"
  template: ".adc/templates/formulation/intent.md"
  role: ".adc/roles/product-manager.md"
  boundary: null
  interview: "docs/workflow/interviews/i03-i01-llm-connection-model-configuration.md"
  upstream:
    - "docs/formulation/goals/g00-product-goals-roadmap.md"
    - "docs/workflow/interviews/i02-g01-llm-connection-model-configuration.md"
  related:
    - "docs/design/zh-tw/smtp_settings.html"
    - "docs/design/llm_settings.html"
    - "docs/design/zh-tw/llm_settings.html"
    - "docs/reports/review/review-goal-g01-llm-connection-model-configuration.md"
relations:
  depends_on:
    - "docs/formulation/goals/g00-product-goals-roadmap.md"
    - "docs/workflow/interviews/i03-i01-llm-connection-model-configuration.md"
  supersedes: []
  superseded_by: null
---

# 審查報告：Intent

## 1. 摘要

**審查目標：** intent
**目標產出：** docs/formulation/intents/i00-software-issue-assistant-product-baseline.md
**審查日期：** 2026-08-31
**審查角色：** product-manager
**最高嚴重度：** `blocker`（已發現並修正）

`i01-llm-connection-model-configuration` 在結構上是健全的，符合
`.adc/templates/formulation/intent.md`：front matter 完整且有效，恰好屬於一個 Goal
（`g01`），並前向引用恰好一個尚未建立的 Objective，Original Request 保留使用者的原始框架
而未提出解法，Motivation 清楚，boundary discipline 也有遵守（§5 Notes 明確排除
objective/task/API-schema/DB-schema/provider-client/UI-layout 內容）。全部 15 項 Known
Constraints 都清楚追溯到 `i02-g01-...` 與 `i03-i01-...` 中已回答的問題，4 項 Unknowns 也是
真正的未決事項，而非被悄悄解決的決策。Goal 審查中的 `REVIEW-GOAL-001`（調和
multi-provider 決策與 `CON-STACK-001`/`CAS-CON-001`）已正確以 Known Constraint 的形式
帶入，並引用訪談的 Q1 核准。

發現並提出了一項阻塞性問題，目前已修正：這份 Intent 的設計參考，相對於撰寫此 Intent 時
repository 中已存在的狀態而言是陳舊的。一份專屬的 `docs/design/llm_settings.html`
（與 `docs/design/zh-tw/llm_settings.html`）mockup——本身明確交叉引用
`i01-llm-connection-model-configuration`——早於這份 Intent 檔案就已建立，但 Intent 的
`refs.design` 原本只列出 `docs/design/zh-tw/smtp_settings.html`，且其 §3 內文斷言「目前沒有
專屬 LLM settings 設計稿」，在撰寫當下這個說法是不正確的。已直接在目標 artifact 中修正
（詳見 §4）。

## 2. 範圍與輸入

| 輸入類型            | 路徑                                                                          | 狀態      | 備註                                                                    |
| ------------------- | -------------------------------------------------------------------------------- | --------- | --------------------------------------------------------------------------- |
| 目標產出             | docs/formulation/intents/i00-software-issue-assistant-product-baseline.md               | resolved  | draft；15 項 Known Constraints；4 項 Unknowns                              |
| Template            | .adc/templates/formulation/intent.md                                             | resolved  | 章節結構與必要 front matter 欄位相符                    |
| Role                | .adc/roles/product-manager.md                                                    | resolved  | requirement-track Intent ownership 已確認；適用設計引用相關的 Must 規則 |
| Goal                | docs/formulation/goals/g00-product-goals-roadmap.md                 | resolved  | approved（2026-08-31 審查）；單一上游 Goal                          |
| Goal 審查報告        | docs/reports/review/review-goal-g01-llm-connection-model-configuration.md        | resolved  | `REVIEW-GOAL-001` note 已在此 Intent 的 §3 正確處理               |
| 訪談（goal）         | docs/workflow/interviews/i02-g01-llm-connection-model-configuration.md           | resolved  | 狀態 `clarified`，結果 `ready_for_intent`，5/5 問題已回答      |
| 訪談（intent）       | docs/workflow/interviews/i03-i01-llm-connection-model-configuration.md           | resolved  | 狀態 `clarified`，結果 `ready_for_intent`，4/4 問題已回答      |
| Objective           | docs/formulation/objectives/o00-software-issue-assistant-product-baseline.md            | not_yet_created | 前向引用；對全新 Intent 而言正常                          |
| 設計參考（已引用）    | docs/design/zh-tw/smtp_settings.html                                             | resolved  | 存在，但依 Intent 自身描述僅是一個近似的類比參考     |
| 設計參考（未引用但存在） | docs/design/llm_settings.html、docs/design/zh-tw/llm_settings.html         | resolved（未追蹤，磁碟上存在） | 專屬 LLM Settings mockup，在此 Intent 檔案前約 13 分鐘建立；其自身的 draft-status callout 明確點名 `i01-llm-connection-model-configuration` |

## 3. 發現

| ID                | 嚴重度 | 檔案／章節                                                    | 違反的契約                                                                                                   | 追溯性影響                                                                                                                                                                                                                                                    | 修正動作                                                                                                                                                                                                                     |
| ------------------ | -------- | ----------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| REVIEW-INTENT-001  | blocker  | i01-...md front matter `refs.design`（第 18-19 行）與 §3 內文（「目前沒有專屬 LLM settings 設計稿」） | 審查契約：已知關係時 `refs.design` 必須保留/正確；ADC 原則要求先從 repository artifacts 重建狀態，而非斷言未經驗證的說法 | `docs/design/llm_settings.html` 與 `docs/design/zh-tw/llm_settings.html` 在此 Intent 檔案撰寫（14:03）之前就已存在於磁碟上（分別建立於 2026-08-31 13:50 與 14:01），且英文 mockup 在其 UI 文字中明確交叉引用了正是這個 Intent ID。若下游 Objective/spec 作者相信這份 Intent 原本「沒有專屬設計稿」的說法，可能會重複委製設計，或未能納入已草擬的 UI 狀態（per-provider model-list 新增/移除、admin-only banner、點名這個確切的「有效設定」語意未決問題的 draft-status callout）。 | **已套用：** `refs.design` 現已先列出 `docs/design/llm_settings.html` 與 `docs/design/zh-tw/llm_settings.html`；§3 的 Known Constraint 條目現已陳述該專屬設計稿確實存在（UI-draft 狀態，尚未經 spec 確認），且應作為下游 Objective 的主要設計參考，`docs/design/zh-tw/smtp_settings.html` 僅保留作為次要模式參考。 |

## 4. 建議變更

已應使用者要求直接套用於
`docs/formulation/intents/i00-software-issue-assistant-product-baseline.md`：

1. `refs.design`：在既有的 `"docs/design/zh-tw/smtp_settings.html"` 項目之前，新增
   `"docs/design/llm_settings.html"` 與 `"docs/design/zh-tw/llm_settings.html"`。
2. §3 Known Constraint 條目：把「目前沒有專屬 LLM settings 設計稿；
   `docs/design/zh-tw/smtp_settings.html` 只作為...相近模式參考，不直接成為 LLM 規格」，
   替換為正確的陳述：已存在一份專屬的 `docs/design/llm_settings.html` 草稿（依其自身頁內
   callout 為 UI-draft 狀態，尚未經 spec 確認），應作為下游 Objective 的主要設計參考，
   `docs/design/zh-tw/smtp_settings.html` 僅保留作為次要模式參考。

Intent 中其他內容未變更——Original Request、Motivation、其餘 14 項 Known Constraints、4 項
Unknowns 以及 §5 Notes 皆已重新驗證並保持原樣。

## 5. 決定

**結果：** `approved`

**理由：** 所有結構性、鏈完整性與 boundary discipline 檢查皆通過，且每項 Known Constraint
都正確地以已回答的訪談問題為來源。唯一的阻塞性問題——Intent 事實錯誤地宣稱不存在專屬 LLM
settings 設計稿，而事實上撰寫當下 repository 中已存在一份，且該設計稿本身還直接點名這個
Intent——已就地修正。`refs.design` 與對應內文現已正確反映既有的 `docs/design/llm_settings.html`
草稿，作為下游 Objective 的主要 UI 參考。

**下一步：** 依本審查指令的確認規則（Rule 7），此次核准將
`docs/formulation/intents/i00-software-issue-assistant-product-baseline.md` 的 `meta.status` 從
`draft` 更新為 `confirmed`。Intent 現可進入 `o01-llm-connection-model-configuration` 的
Objective 建立階段。

## 6. 限制

本次審查驗證了 front-matter/template 一致性、單一 Goal/單一 Objective 鏈完整性、
Known-Constraint 對訪談的追溯性、boundary discipline，以及設計參考相對於目前 repository
磁碟狀態的正確性。本次審查未評估 LLM Settings 設計稿本身的視覺/互動品質——只確認其存在且
直接相關——也未對照 `i02-g01-...` 與 `i03-i01-...` 以外的任何外部紀錄重新驗證訪談逐字稿。
