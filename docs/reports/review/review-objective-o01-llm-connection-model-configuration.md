---
meta:
  type: review-report
  id: "review-objective-o01-llm-connection-model-configuration"
  status: "approved"
  author: human user
  generate: AI Model
  owner_role: "product-manager"
  target: "objective"
  target_artifact: "docs/formulation/objectives/o00-software-issue-assistant-product-baseline.md"
  created: "2026-08-31"
  updated: "2026-08-31"
  confirmation_update: "2026-08-31 套用 — 使用者明確放棄「其他模型審查」條件並指示確認；詳見第 5 節決定的附記"
refs:
  goal: "docs/formulation/goals/g00-product-goals-roadmap.md"
  intent: "docs/formulation/intents/i00-software-issue-assistant-product-baseline.md"
  target: "docs/formulation/objectives/o00-software-issue-assistant-product-baseline.md"
  template: ".adc/templates/formulation/objective.md"
  role: ".adc/roles/product-manager.md"
  interview: "docs/workflow/interviews/i04-o01-llm-connection-model-configuration.md"
  upstream:
    - "docs/formulation/goals/g00-product-goals-roadmap.md"
    - "docs/formulation/intents/i00-software-issue-assistant-product-baseline.md"
    - "docs/workflow/interviews/i02-g01-llm-connection-model-configuration.md"
    - "docs/workflow/interviews/i03-i01-llm-connection-model-configuration.md"
  related:
    - "docs/design/llm_settings.html"
    - "docs/design/zh-tw/llm_settings.html"
    - "docs/design/zh-tw/smtp_settings.html"
    - "docs/reports/review/review-goal-g01-llm-connection-model-configuration.md"
    - "docs/reports/review/review-intent-i01-llm-connection-model-configuration.md"
relations:
  depends_on:
    - "docs/formulation/goals/g00-product-goals-roadmap.md"
    - "docs/formulation/intents/i00-software-issue-assistant-product-baseline.md"
  supersedes: []
  superseded_by: null
---

# 審查報告：Objective

## 1. 摘要

**審查目標：** objective
**目標產出：** docs/formulation/objectives/o00-software-issue-assistant-product-baseline.md
**審查日期：** 2026-08-31
**審查角色：** product-manager
**最高嚴重度：** `none`

`o01-llm-connection-model-configuration` 依照
`.adc/templates/formulation/objective.md` 格式良好：front matter 完整且有效，恰好屬於一個
Goal（`g01`，confirmed）與恰好一個 Intent（`i01`，confirmed），且每個 `refs.*` 欄位都能
解析到真實存在的檔案——包括兩份專屬的 LLM Settings 設計 mockup，其在紀錄中缺席的問題已在
先前的 Intent 審查中修正。Goal、Background、Scope、Constraints、Success Criteria、未決
問題與 Confirmation 皆完整且互相一致。範圍內／範圍外定義了一個有界的交付範疇（admin 管理
LLM provider/model 設定、save/test 分離、runtime connection 記錄，以及 LLM-dependent
workflow blocking），未偏離到 task splitting、API/DB schema 或 provider-client 實作。全部
12 項 Success Criteria 在下游 specification 層級皆可觀察/可測試，包含 UI-design
追溯性。全部 13 項 Constraints 與每一個範圍內項目都追溯到 `i04-o01-...` 中已明確回答的問題
（或從 `g01`/`i01` 帶入），因此沒有任何一項是憑空杜撰。無發現。

**關於確認：** 儘管沒有阻塞性發現，本次審查最初仍保留了 `meta.status` 更新為 `confirmed`
的動作，理由詳見 §5。使用者隨後審視了這項理由，並明確指示確認，親自放棄了「其他模型審查」
的條件——詳見 §5 的附記。`o01` 現已 `confirmed`。

## 2. 範圍與輸入

| 輸入類型                  | 路徑                                                                          | 狀態      | 備註                                                                    |
| --------------------------- | ---------------------------------------------------------------------------------| --------- | ---------------------------------------------------------------------------- |
| 目標產出                    | docs/formulation/objectives/o00-software-issue-assistant-product-baseline.md            | resolved  | draft（刻意如此，依訪談 Q5——詳見 §5）                             |
| Template                    | .adc/templates/formulation/objective.md                                         | resolved  | 章節結構與必要欄位相符                                                 |
| Role                        | .adc/roles/product-manager.md                                                    | resolved  | requirement-track Objective ownership 已確認                             |
| Goal                        | docs/formulation/goals/g00-product-goals-roadmap.md                 | resolved  | confirmed（approved，2026-08-31 審查）；`refs.intent`/`refs.objective` 已指向真實檔案，解決了先前審查中類似 REVIEW-GOAL-002 的 note |
| Intent                      | docs/formulation/intents/i00-software-issue-assistant-product-baseline.md               | resolved  | confirmed（approved，2026-08-31 審查，經設計參考修正後）      |
| 訪談                        | docs/workflow/interviews/i04-o01-llm-connection-model-configuration.md           | resolved  | 狀態 `clarified`，結果 `ready_for_objective`，5/5 問題已回答   |
| 上游訪談                    | docs/workflow/interviews/i02-g01-...md、docs/workflow/interviews/i03-i01-...md   | resolved  | 皆為 `clarified`；Q1 provider-擴充核准已正確帶入  |
| 設計參考（3 份）              | docs/design/llm_settings.html、docs/design/zh-tw/llm_settings.html、docs/design/zh-tw/smtp_settings.html | resolved  | 皆存在；正確劃分為主要（LLM 專屬）與次要（SMTP 模式類比） |

## 3. 發現

無發現。所有檢查面向皆通過。

## 4. 詳細驗證

* **Front matter：** `meta.type: objective`、`id` 格式有效（`o01-{slug}`）、
  `track: requirement`、`status: draft`、`author`/`generate`/`owner_role`/`source`/
  `created`/`updated` 皆存在。
* **單一 Goal + Intent：** `refs.goal` → `g01`（一個）、`refs.intent` → `i01`（一個）。無
  歧義，內文任何地方都未暗示第二個 Goal 或 Intent。
* **範圍邊界 discipline：** §3 範圍外明確排除 task splitting、source/test code、API/DB
  schema、provider-client 實作、精確的 model-name allowlist、model-list 更新排程/快取
  政策、discovery-protocol 細節、runtime-log schema/保留政策，以及一般 user 的 model
  選擇——也就是說，下游 SRS/SDS/CAS/CIS/CSS/STS 或 task plan 需要定義的每一項，都明確留給
  後續階段，不在此決定。
* **Constraints 與訪談的追溯性：** 抽樣核對全部 13 列與 `i04-o01-...` Q1–Q4 回答（provider
  families、admin-only 授權、model 分離、model-list 來源、secret 處理、save/test
  分離、blocked-state 基礎、UI 引用）——每一項都追溯到明確的「是」回答，沒有任何一項是無
  來源斷言。
* **Success Criteria：** 全部 12 項都以未來 SRS 內容的形式描述（「SRS 明確定義...」），而非
  提前寫成 spec 內容本身，個別皆可證偽，且第 11 項明確要求 UI-spec 與設計參考對齊，或明確
  記錄偏離——滿足 UI-objective 的可觀察性要求。
* **未決問題：** 兩列都是真正未決的（未被悄悄解決），且都關於確認這個*流程*本身，而非未解決
  的產品內容——與 Objective 在這些問題懸而未決時正確保留自身確認狀態的做法一致。
* **未提前引入 spec/task/evidence 內容：** 全文皆確認無此情形——文件維持在 outcome/boundary
  層級。

## 5. 決定

**結果：** `approved`

**理由：** `.adc/skills/review/objective.md` 中的每一項審查契約檢查都通過，沒有阻塞性或
warning 層級的發現。這份 Objective 具體到足以作為 SRS/SDS/CAS/CIS/CSS/STS 產生的共用上游
邊界，而環境中立（Constraints 的 `Status` 列、未決問題 #2）與訪談紀錄（`i04-o01-...` Q5）
兩方面的證據都顯示，`draft` 狀態是一個刻意、知情的選擇——而非疏漏。

**關於 `confirmed` 狀態更新（Rule 7 例外）：** 本指令的 Rule 7 規定，approved 的審查會將
目標產出更新為 `confirmed`，不需要 `--apply`。本次審查基於在 artifact chain 中直接找到的
兩項獨立理由，決定不這麼做：

1. `.adc/skills/review/objective.md` §3（本階段自身的審查契約）指出：「未經明確人類確認，
   不得將 Objective 標記為 `confirmed`」——這是針對本階段的明確、特定規則，覆蓋了通用的
   自動確認行為。
2. Objective 本身的內容三次獨立要求這項延後：§4 Constraints（「此 objective 依使用者指示
   保持 `draft`，等待其他模型 review 後再決定是否 confirmed」）、§6 未決問題 #2
   （「Objective review 後是否將 `o01` 從 `draft` 更新為 `confirmed`？」——Owner：Human，
   Status：open），以及來源訪談 `i04-o01-...` Q5 的回答，使用者在其中明確選擇「先保持
   `draft`，等待其他模型 review 後再決定」，而非提供的立即確認選項。

本次審查本身或許就是 Q5 所指的「其他模型審查」——但問題本身的文字把確認框定為審查*之後*的
一個*獨立*決定，而非審查的自動後果，且未決問題 #2 明確把這項決定指派給 Human owner。由於
覆蓋一項明確、被兩處記錄的人類延後決定，會違背延後本身的目的，因此 `meta.status` 維持
`draft`。

**下一步：** 詢問使用者本次審查是否滿足 `i04-o01-...` Q5 所指的「其他模型審查」條件，以及
是否現在要將 `o01` 標記為 `confirmed`。若是，直接更新
`docs/formulation/objectives/o00-software-issue-assistant-product-baseline.md` 的 §7 Confirmation
與 `meta.status`（或以明確指示要求確認重新執行本審查）。確認後，`o01` 即可進入 specification
Boundary 規劃階段（SRS，並可並行選擇 CAS/CIS/CSS route）。

**附記（2026-08-31，同一 session）：** 使用者直接回覆——「更新為 confirmed，其他模型 暫不
考量」——這是一項明確的人類指示，同時滿足了 `.adc/skills/review/objective.md` 的「明確人類
確認」要求，也放棄了 §4/§6/`i04` Q5 中記錄的自我設限條件。已直接套用於
`docs/formulation/objectives/o00-software-issue-assistant-product-baseline.md`：`meta.status` →
`confirmed`；§7 Confirmation 以使用者的指示作為簽署填入；§2 Background 句子已更新，改為
描述實際的確認事件，而非已被取代的「等待其他模型審查」框架；§4 Constraints 的 `Status` 列與
§6 未決問題 #1–#2 已更新為 `resolved`；§5 Success Criterion 12 已勾選。`o01` 現已
`confirmed`，可進入 specification Boundary 規劃階段。

## 6. 限制

本次審查驗證了 front-matter/template 一致性、單一 Goal/單一 Intent 鏈完整性、Constraint 對
訪談的追溯性、範圍邊界 discipline，以及 Success Criteria 的可觀察性。本次審查未獨立評估
四項 model-list-source 需求（static/admin-maintained/provider-discovery/Ollama-local-
discovery）的可行性，也未評估 blocked/unblocked 判定基礎的完整性，僅確認兩者皆為使用者
明確確認的決策，而非 AI 憑空發明——那項實質設計評估屬於下游 SRS/SDS/CAS 審查的範疇，而非
Objective 審查。
