# QA 團隊 AI 工具比較:免費版 vs. 訂閱版

價格查詢日期:2026-11-30 · 整理:Claude(Anthropic)

本文所稱「免費版」僅指永久免費方案,不含限時試用。AI 工具的方案與額度變動頻繁,部分價格在第三方網站之間有出入,已標示「待查證」,請以官方頁面為準。

## 一、免費版(永久免費)

### 各工具的免費方案現況

**Qase Free(團隊協作型)**

- 上限 3 位使用者、2 個專案、500 MB 儲存、30 天測試歷史。
- 適合 3 人內小團隊管理案例庫、測試執行與缺陷。
- Qase 於 2026 年 7 月公告方案與包裝調整,免費版的 AI 點數與限制請至 https://qase.io/pricing 確認(待查證)。

**Jira Free / Confluence Free(團隊協作型)**

- Atlassian 的用量計價文件仍列有 Jira Free、Confluence Free 的自動化額度,可見免費方案仍然存在。
- 可用來放 Checklist、Test Plan 範本與缺陷追蹤。
- 完整的 Rovo AI(搜尋、聊天、Agent、Studio)需 Standard 以上雲端方案,免費版主要作為文件與流程載體。使用者上限等細節待查證。

**Playwright(含 Test Agents)(個人應用型)**

- 框架本身開源免費,內建 planner、generator、healer 三個代理,可從計畫產出腳本並協助修復失敗測試。
- 代理需搭配 AI 用戶端(Claude Code、Copilot、Codex 等),LLM 費用另計。

**GitHub Copilot Free(個人應用型)**

- 提供有限的補全與聊天,不需信用卡。
- 資安提醒:個人方案(含免費版)自 2026 年 4 月起,互動資料預設可能用於模型訓練,需自行選擇退出。

**Cursor Hobby(個人應用型)**

- 起價為 0 美元,但 Agent 請求與 Tab 補全皆有限額。
- 適合偶爾寫腳本的個人嘗試,不適合日常重度使用。

**Claude Free(個人應用型)**

- 可在網頁與行動裝置聊天、產生程式碼、撰寫與編輯內容、分析文字與圖片。
- 不含 Claude Code,且用量有限。適合整理文件、產出 Checklist 與 Test Plan 初稿,不適合在 repo 內持續維護腳本。

**沒有永久免費方案的工具:** TestRail 目前只看到免費試用;Copilot Business、Cursor Teams、Claude Team 皆為付費方案。

### 免費版適合與不適合的工作

| 工作 | 免費版可行性 | 說明 |
| --- | --- | --- |
| Checklist 撰寫與維護 | 可行 | Claude Free 產出草稿,Confluence Free 或 Git(Markdown)保存 |
| Test Plan 建立與更新 | 可行,規模受限 | 草稿由 AI 產出,人審後存入 Confluence Free 或 repo |
| 案例庫與測試執行管理 | 3 人內可行 | Qase Free |
| 自動化腳本 | 可行,額度受限 | Playwright + 免費 AI 額度,產量與穩定度較低 |
| 跨專案報表、稽核、SSO | 不可行 | 屬於付費方案 |

### 免費版組合(0 美元起)

- 案例與缺陷:Qase Free(上限 3 人)。
- 文件:Confluence Free,或 Git repo 的 Markdown。
- AI 草稿:Claude Free(必要時搭配 Copilot Free)。
- 自動化:Playwright + CI 免費額度。

**使用條件:**

- 不得輸入未去識別化的需求、客戶資料或正式環境資料。
- 一律由人審查後才進入團隊流程。
- 免費版額度與保留期限制明確,適合 PoC 或小團隊,不適合需要稽核的組織。

**升級訊號:** 人數超過 3 人、需要案例審核流程、測試歷史超過保留期、AI 額度頻繁用完,或資安要求需要 SSO、稽核日誌、禁止訓練的合約保證。

## 二、訂閱版

### 各工具的訂閱價格與重點

**團隊協作型**

- **Atlassian(Jira + Confluence + Rovo):** Rovo 額度含在 Standard、Premium、Enterprise 方案內,Jira 與 Confluence 每位使用者每月分別為 25、70、150 點。額度與計費自 2026 年 12 月 3 日生效,深度 AI 互動會消耗點數;行內摘要、改寫與搜尋仍免費。座位費請查 https://www.atlassian.com/licensing/rovo
- **TestRail:** Essentials 為每人每月 22 美元(上限 5 人);Professional 約 35–38 美元(來源不一,待查證);Enterprise 洽詢。所有方案都含 AI 功能,管理員可停用。https://www.testrail.com/pricing/
- **Qase:** 2026 年 11 月的第三方頁面顯示入門付費方案為 Teams,每人每月 42 美元,舊版 Startup、Business 已移除;其他來源仍列舊價(待查證)。https://qase.io/pricing

**個人應用型**

- **Claude:** Pro 每月 20 美元(年繳約 17 美元),Max 為 100 或 200 美元,皆含 Claude Code。Team 標準席約 20–25 美元、高階席約 100–125 美元。Claude Code 是否含在標準席,來源說法不一,請查 https://claude.com/pricing
- **GitHub Copilot:** 自 2026 年 6 月 1 日起改用量計費,Business 每人每月 19 美元、Enterprise 39 美元。Business 與 Enterprise 在合約上保證互動資料不用於訓練。https://docs.github.com/en/copilot/get-started/plans
- **Cursor:** Pro 約每月 20 美元;Teams Standard 月繳 40 美元、年繳 32 美元。
- **Playwright:** 仍為免費,訂閱成本在搭配的 AI 工具。https://playwright.dev/docs/test-agents

### 訂閱版相對免費版多了什麼

- 人數與專案上限放寬,測試歷史保留更久。
- 案例審核流程、角色權限、稽核日誌、SSO(視方案)。
- 更高的 AI 額度,以及 Claude Code、Copilot agent 等進階能力。
- 組織級資料政策,例如 Business/Enterprise 的不訓練保證,以及管理員可停用 AI。

### 訂閱版組合與概估成本(以 10 位 QA 為例,牌價概估)

| 項目 | 方案 A(團隊協作) | 方案 B(個人產出) |
| --- | --- | --- |
| 測試管理 | TestRail Professional 約 350–380 美元/月 | Qase 免費或最低付費方案,或沿用 Jira |
| AI 助手 | 以 Rovo 為主(已含在 Atlassian 方案內) | Claude Team 標準席 10 人約 200–250 美元/月 |
| 腳本輔助(4 位 SDET) | Copilot Business 約 76 美元/月 | Copilot Business 約 76 美元/月 |
| 合計(不含 Atlassian 座位、CI、超量) | 約 430–460 美元/月 | 約 280–330 美元/月 |

以上為牌價概估,實際金額會受用量計費、年繳折扣、匯率與稅金影響。

## 三、免費版與訂閱版直接對照

| 面向 | 免費版 | 訂閱版 |
| --- | --- | --- |
| 適合規模 | 1–3 人或 PoC | 5 人以上或需協作與稽核 |
| 案例與計畫管理 | Qase Free、Confluence Free、Git | TestRail/Qase 付費、Confluence + Rovo |
| AI 額度與能力 | 有限,多為草稿用途 | 較高,含 agent 與 CLI 工具 |
| 自動化腳本 | Playwright + 免費額度,量小 | Playwright + Claude Code/Copilot/Cursor,可日常維護 |
| 資安與治理 | 較弱,需靠規範與資料去識別化 | 可有 SSO、稽核、不訓練合約、管理員控制 |
| 主要風險 | 額度與保留期限制、資料外流、品質不穩 | 用量計費超支、座位成本隨人數成長 |
| 建議用途 | 試辦、驗證價值、建立範本與流程 | 正式導入、跨專案管理、受稽核環境 |

## 四、建議的導入路徑

1. **先以免費版試辦 4–6 週。** 用 Qase Free、Playwright 與 Claude Free,建立範本、提示庫與審查流程,並記錄工時、退回率與覆蓋率作為基準。
2. **以指標決定是否升級。** 若人數增加、需要審核與稽核,或 AI 額度成為瓶頸,再升到訂閱版。
3. **訂閱版優先升級最有價值的部分。** 通常是測試管理(TestRail 或 Qase 付費)與少數 SDET 的 AI 腳本工具,而不是全員一次升級。
4. **全程維持人工審查與資料分級規範。** 免費版與訂閱版都需要這個前提。

## 五、利益揭露與注意事項

- 本文由 Anthropic 的 Claude 整理,比較對象包含 Claude 本身,建議以 PoC 實測結果為準。
- 價格皆為 2026-11-30 前後查得的牌價或第三方整理,Atlassian 12 月 3 日的用量計費、Qase 的方案調整,以及 Copilot 與 Cursor 的用量模式,都可能影響實際成本。
- AI 不能取代測試策略、風險判斷、業務規則理解與最終驗收責任,這些仍須由人承擔。
