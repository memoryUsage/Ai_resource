# Ai_resource

AI 工具評估、選型比較與應用指引的個人知識庫。

這裡收錄我在評估 AI 工具、規劃團隊導入流程、以及設計 AI 協作方案時產出的報告與參考資料。多數檔案是實際做決策時用的對照表與分析報告，部分由不同 AI 模型（Claude、ChatGPT、Gemini）分別產出後並列保存，方便交叉比對。

> 檔名尾綴 `_Claude` / `_ChatGPT` / `_Gemini` 標示該檔案由哪個模型產出。同一主題若有多個版本，代表是不同模型的獨立產出，內容不盡相同，**不是重複檔案**。

---

## 目錄結構

```
Ai_resource/
├── README.md                ← 本檔：總覽與歸檔規則
├── .gitignore
│
│  【既有內容目錄】
├── AI分析報告/               AI 工具評估、選型比較、分析報告（15 檔）
├── AI應用指引/               AI 應用能力、協作流程、使用指引（5 檔）
├── AI檔案效果圖/             HTML 視覺稿與版面預覽（2 檔）
├── Antigravity_Usage/        /gh-sync 技能定義與自動化腳本
│
│  【後續目錄｜依既有檔案推測而預留，2026-12-10 起陸續有內容】
├── Prompt庫/                 Prompt 模板、變數與分類定義（已有 1 檔）
├── 參考資料/                 來源清單、官方文件快照、查證紀錄（已有 1 檔）
├── 素材/                     圖片、截圖、匯出圖、附件（已有 1 檔）
├── 歸檔/                     已不適用的舊版主題文件（預留）
└── tasks/                    單次任務的歸檔包（SUMMARY / CONVERSATION，預留）
```

> **每個資料夾都有一份 `README.md`**，寫明該目錄「放什麼／不放什麼／命名規則」。新檔案不知道放哪裡時，先看下面這張表，再看該目錄的 README。
>
> 命名已於 2026-12-09 統一為「**目錄無空格、檔名繁體**」；`Antigravity_Usage/`（產品專有名詞）與 `tasks/`（`SKILL.md` 指定的歸檔路徑）為兩個保留的英文例外。

---

## 新檔案要放哪裡

| 你手上的是… | 放到 | 判斷關鍵 |
|---|---|---|
| 選哪個工具？評分表、比較表、評估結論 | `AI分析報告/` | 回答「**該選哪個 / 現況如何**」 |
| 怎麼用？流程、能力框架、Skill 建置方法 | `AI應用指引/` | 回答「**該怎麼用 / 流程怎麼跑**」 |
| 版面預覽、mockup、可開瀏覽器的 HTML 視覺稿 | `AI檔案效果圖/` | 看的是「**長相**」 |
| 實際的 Prompt 模板、Prompt Statement 本文 | `Prompt庫/` | 看的是「**內容**」，且是給模型用的指令 |
| 來源網址、定價頁快照、查證紀錄 | `參考資料/` | 是**依據**，不是結論 |
| PNG／JPG／SVG、介面截圖、匯出 PDF | `素材/` | 已經是**成品圖檔**，不可再編輯 |
| 技能定義、`SKILL.md`、自動化腳本 | `Antigravity_Usage/` | 是**維護工具**，不是知識內容 |
| 單次任務的 `SUMMARY.md`／`CONVERSATION.md` | `tasks/` | 是**過程紀錄** |
| 被新版取代的舊報告、已結案文件 | `歸檔/` | 是**過時的主題文件** |

**容易混淆的兩組**

- `AI分析報告` vs `AI應用指引`：前者時效性高（價格、版本會過時），後者可長期沿用。兩者兼具時，以主要用途決定，不要複製整份。
- `tasks` vs `歸檔`：前者收每次任務的過程包，後者收不再適用的主題文件。

**命名慣例（2026-12-09 統一）**

- **目錄**：一律無空格；中文目錄用繁體中文。`AI 分析報告/` 已更名為 `AI分析報告/`，與 `AI應用指引/`、`AI檔案效果圖/` 一致。
- **兩個英文例外**：`Antigravity_Usage/` 是產品專有名詞、`tasks/` 是 `Antigravity_Usage/SKILL.md` 裡寫死的規格路徑，兩者保留原樣，不強制中文化。
- **檔名**：簡繁統一為繁體（本次 `QA工具选型指南.html` → `QA工具選型指南.html`、`Cashew-vs-YNAB-对比与一页摘要.html` → `Cashew-vs-YNAB-對比與一頁摘要.html`）；英文檔名沿用 snake_case / kebab-case，不改。
- **中文詞間空格**：既有檔名如 `QA 團隊 AI 工具比較 …` 保留原樣，僅目錄強制無空格。
- 模型尾綴固定 `_Claude` / `_ChatGPT` / `_Gemini`。
- 查證、價格、版本相關資訊，在內文標註**查證日期**。
- 副檔名要與實際內容一致（曾發生 `.md` 其實是完整 HTML，導致 GitHub 渲染錯誤）。

---

## AI分析報告

AI 工具的評估、比較與選型報告。詳見 [`AI分析報告/README.md`](AI分析報告/README.md)。

### 工具選型與比較

| 檔案 | 內容 |
|---|---|
| `AI工具兩類比較逐項核對表.xlsx` | 5 個 AI 工具（Motion、Reclaim.ai、Gemini、Claude、ChatGPT）在「日程分配」與「詳盡學習方案」兩類任務下的加權評分。8 個工作表、7 個評分維度、13 筆一級來源、70 行逐項核對明細 |
| `QA 團隊 AI 工具比較 免費版 vs. 訂閱版_Claude.md` | QA 工具的永久免費版與訂閱版對照（價格查詢日 2026-11-30） |
| `QA_AI_Tool_Selection_Report_2026-12-01_ChatGPT.docx` | QA 團隊 AI 工具選型報告 |
| `QA 團隊 AI 工具導入評估與選型建議報告_Gemini.pdf` | QA 團隊 AI 工具導入評估（3.2 MB） |
| `QA工具選型指南.html` | QA 工具選型決策流程、工具速查表、場景範例、落地建議 |
| `Cashew-vs-YNAB-對比與一頁摘要.html` | 記帳工具 Cashew 與 YNAB 的決策對比表與一頁摘要 |

> `Cashew-vs-YNAB` 是本倉庫唯一的非 AI 主題檔案，屬個人工具選型參考。

### 模型選型（WorkBuddy）

| 檔案 | 內容 |
|---|---|
| `WorkBuddy-Model-Selection-Guide.md` | WorkBuddy 內建模型使用指引／選型報告 v1.0（文字版，查證截止 2026-12-09）：兩層決策框架、十個考量維度、任務 × 檔位 × 最優／次選對照表、16 款模型速查、證據分級、操作 SOP 與來源清單 |
| `WorkBuddy-Model-Selection-Guide.html` | 同一報告的排版版（含目錄與深色模式），可直接用瀏覽器開啟；兩者皆保留 |

### 消費電子配件選型（2026-12-10）

| 檔案 | 內容 |
|---|---|
| `electronics-screening-review-2026-12-10.md` | 日常電子配件同價位篩選分析報告（複檢版 v2）：來源逐項核對、8 項明確保留／10 項修正／8 項補足、資料衝突登錄、A／B／C 來源分級、查驗作業鏈 |
| `CCC_recall_query_comparison_2026-12-10.xlsx` | CCC 證書與產品召回查詢逐步指南：16 列查詢比較表（渠道／所需資料／操作步驟／判讀重點／注意事項）＋ 7 種結果判讀速查 |
| `one-page-summary-2026-12-10.html` | 手機一頁式摘要，可另存 PDF／列印（同主題 PNG 長圖見 `素材/`） |

> 查核基準日 2026-12-10，全部不含品牌或型號推薦。`.md` 內文提及的 v1 指南 `consumer-accessory-selection-guide-2026-12-10.html` 未上傳、僅存本機；庫內查無此檔並非缺漏。

### 開發流程與技術指引

| 檔案 | 內容 |
|---|---|
| `SDD_TDD_AIDD_團隊一頁版.html` | SDD × TDD × AI-DD 三種開發流程的定位、整合與落地案例（AI Agent／ChatBot 開發） |
| `SDD_TDD_AIDD_流程與測試集.xlsx` | 上述流程的詳細步驟與測試集 |
| `playwright_guide_final.md` | Playwright 前端自動化測試指引（Python + pytest-playwright，本機留存版） |
| `cross_platform_file_transfer_report.md` | 跨平台免費免註冊檔案傳輸工具的功能與資安分析（LocalSend、PairDrop 等） |

---

## AI應用指引

AI 應用能力、協作流程與平台整合的指引文件。詳見 [`AI應用指引/README.md`](AI應用指引/README.md)。

| 檔案 | 內容 |
|---|---|
| `AI應用能力與協作流程整合資訊檔案.md` / `.html` | 個人 AI 應用場景整理、串聯流程判斷框架、語言偏好（中文繁體）。`.md` 為文字版，`.html` 為排版版，內容相近但不完全相同 |
| `analyst-report-builder-skill-report.md` | 跨平台（Claude、ChatGPT、Gemini、Perplexity、WorkBuddy）建立「分析報告專家」技能的方法 |
| `QA團隊AI工具評估與選型分析報告_Claude.docx` | QA 團隊 AI 工具評估分析 |
| `測試任務類型與 AI 工具選型分析報告_Gemini.pdf` | 依測試任務類型對應 AI 工具選型（1.9 MB） |

---

## AI檔案效果圖

HTML 視覺稿，可直接在瀏覽器開啟。詳見 [`AI檔案效果圖/README.md`](AI檔案效果圖/README.md)。

| 檔案 | 內容 |
|---|---|
| `notion_prompt_library_preview.html` | Notion Prompt 庫版面預覽：頂部導覽、三個檢視、分類篩選、卡片編輯與即時變數替換 |
| `prompt-library-notion-mockup.html` | 個人化 Prompt Statement 庫的 Notion 配置效果圖 |

---

## Antigravity_Usage

Antigravity 環境的 `/gh-sync` 技能，用來把工作區產出與對話紀錄歸檔並推送到 GitHub。詳見 [`Antigravity_Usage/README.md`](Antigravity_Usage/README.md)。

| 檔案 | 內容 |
|---|---|
| `SKILL.md` | `/gh-sync` 技能定義：決定歸檔目錄、產生任務總結、執行整合腳本、推送 |
| `scripts/sync_to_github.py` | 整合腳本：複製 artifacts、轉換 `transcript.jsonl` 為 `CONVERSATION.md`、執行 `git add`、依 `git diff --cached` 自動產生標註檔案狀態的 commit message |

---

## 使用說明

**HTML 檔案**：直接點開即可在瀏覽器檢視。部分檔案設計為 A4 列印排版，可用瀏覽器列印功能另存 PDF。

**xlsx 檔案**：建議用 Excel 或 Google Sheets 開啟以保留公式與格式。

**價格與規格**：報告中的工具價格、配額、功能可能已變動，特別是標註「待查證」的項目。訂閱或導入前請以官方頁面為準，查證紀錄可放 `參考資料/`。

**容量**：兩個 PDF 合計約 5.1 MB 仍是最大宗；2026-12-10 新增的 PNG 長圖約 620 KB，另三檔合計約 56 KB，全庫仍遠低於 GitHub 建議值。新增大型檔案前請先評估壓縮或外部存放；單檔超過 100 MiB 會被 GitHub 拒絕推送。

---

## 維護記錄

| 日期 | 變更 |
|---|---|
| 2026-12-06 | 移除 6 個空白 `template.md` 佔位檔；上傳 2 個檔案至 `AI分析報告/`；移除與 `AI檔案效果圖/` 完全重複的 `AI生成工具/` 目錄；撰寫根 `README.md` |
| 2026-12-09 | 為 4 個既有資料夾各補一份 `README.md`（用途／收什麼／不收什麼）；依現有檔案推測後續需求，預留 `Prompt庫/`、`參考資料/`、`素材/`、`歸檔/`、`tasks/` 五個目錄並各附說明；新增歸檔決策表與 `.gitignore` |
| 2026-12-09 | **命名統一**：`AI 分析報告/` → `AI分析報告/`；`QA工具选型指南.html` → `QA工具選型指南.html`、`Cashew-vs-YNAB-对比与一页摘要.html` → `Cashew-vs-YNAB-對比與一頁摘要.html`；同步更新全部 README 的路徑引用，並覆核 5 個預留目錄的說明。備份標籤 `backup-before-naming-20261209` |
| 2026-12-09 | 上傳 `WorkBuddy-Model-Selection-Guide.md` / `.html`（模型選型報告 v1.0，文字版＋排版版）至 `AI分析報告/`；同步更新根 README、該目錄 README 與 `參考資料/` 的說明。SHA-256 與來源逐一比對一致。備份標籤 `backup-before-upload-20261209` |
| 2026-12-10 | 上傳日常電子配件篩選系列 3 份交付（`electronics-screening-review-2026-12-10.md`、`CCC_recall_query_comparison_2026-12-10.xlsx`、`one-page-summary-2026-12-10.html`）至 `AI分析報告/`；長圖 `.png` 依規則放 `素材/`。同步更新根 README、`AI分析報告/`、`素材/`、`參考資料/` 四份索引；4 檔 SHA-256 與本機逐一比對一致。備份標籤 `backup-before-upload-20261210` |

每次整理前都會建立備份標籤（`backup-before-cleanup-20261206`、`backup-before-upload-20261206`、`backup-before-folder-readme-20261209`、`backup-before-naming-20261209`、`backup-before-upload-20261209`、`backup-before-upload-20261210`），可用 `git checkout <tag>` 還原。
