# Ai_resource

AI 工具評估、選型比較與應用指引的個人知識庫。

這裡收錄我在評估 AI 工具、規劃團隊導入流程、以及設計 AI 協作方案時產出的報告與參考資料。多數檔案是實際做決策時用的對照表與分析報告，部分由不同 AI 模型（Claude、ChatGPT、Gemini）分別產出後並列保存，方便交叉比對。

> 檔名尾綴 `_Claude` / `_ChatGPT` / `_Gemini` 標示該檔案由哪個模型產出。同一主題若有多個版本，代表是不同模型的獨立產出，內容不盡相同，**不是重複檔案**。

---

## 目錄結構

```
Ai_resource/
├── AI 分析報告/          AI 工具評估、選型比較、分析報告
├── AI應用指引/           AI 應用能力、協作流程、使用指引
├── AI檔案效果圖/         HTML 視覺稿與版面預覽
└── Antigravity_Usage/    Antigravity 的 /gh-sync 技能與腳本
```

---

## AI 分析報告

AI 工具的評估、比較與選型報告。

### 工具選型與比較

| 檔案 | 內容 |
|---|---|
| `AI工具兩類比較逐項核對表.xlsx` | 5 個 AI 工具（Motion、Reclaim.ai、Gemini、Claude、ChatGPT）在「日程分配」與「詳盡學習方案」兩類任務下的加權評分。8 個工作表、7 個評分維度、13 筆一級來源、70 行逐項核對明細 |
| `QA 團隊 AI 工具比較 免費版 vs. 訂閱版_Claude.md` | QA 工具的永久免費版與訂閱版對照（價格查詢日 2026-11-30） |
| `QA_AI_Tool_Selection_Report_2026-12-01_ChatGPT.docx` | QA 團隊 AI 工具選型報告 |
| `QA 團隊 AI 工具導入評估與選型建議報告_Gemini.pdf` | QA 團隊 AI 工具導入評估（3.2 MB） |
| `QA工具选型指南.html` | QA 工具選型決策流程、工具速查表、場景範例、落地建議 |
| `Cashew-vs-YNAB-对比与一页摘要.html` | 記帳工具 Cashew 與 YNAB 的決策對比表與一頁摘要 |

> `Cashew-vs-YNAB` 是本倉庫唯一的非 AI 主題檔案，屬個人工具選型參考。

### 開發流程與技術指引

| 檔案 | 內容 |
|---|---|
| `SDD_TDD_AIDD_團隊一頁版.html` | SDD × TDD × AI-DD 三種開發流程的定位、整合與落地案例（AI Agent／ChatBot 開發） |
| `SDD_TDD_AIDD_流程與測試集.xlsx` | 上述流程的詳細步驟與測試集 |
| `playwright_guide_final.md` | Playwright 前端自動化測試指引（Python + pytest-playwright，本機留存版） |
| `cross_platform_file_transfer_report.md` | 跨平台免費免註冊檔案傳輸工具的功能與資安分析（LocalSend、PairDrop 等） |

---

## AI應用指引

AI 應用能力、協作流程與平台整合的指引文件。

| 檔案 | 內容 |
|---|---|
| `AI應用能力與協作流程整合資訊檔案.md` / `.html` | 個人 AI 應用場景整理、串聯流程判斷框架、語言偏好（中文繁體）。`.md` 為文字版，`.html` 為排版版，內容相近但不完全相同 |
| `analyst-report-builder-skill-report.md` | 跨平台（Claude、ChatGPT、Gemini、Perplexity、WorkBuddy）建立「分析報告專家」技能的方法 |
| `QA團隊AI工具評估與選型分析報告_Claude.docx` | QA 團隊 AI 工具評估分析 |
| `測試任務類型與 AI 工具選型分析報告_Gemini.pdf` | 依測試任務類型對應 AI 工具選型（1.9 MB） |

---

## AI檔案效果圖

HTML 視覺稿，可直接在瀏覽器開啟。

| 檔案 | 內容 |
|---|---|
| `notion_prompt_library_preview.html` | Notion Prompt 庫版面預覽：頂部導覽、三個檢視、分類篩選、卡片編輯與即時變數替換 |
| `prompt-library-notion-mockup.html` | 個人化 Prompt Statement 庫的 Notion 配置效果圖 |

---

## Antigravity_Usage

Antigravity 環境的 `/gh-sync` 技能，用來把工作區產出與對話紀錄歸檔並推送到 GitHub。

| 檔案 | 內容 |
|---|---|
| `SKILL.md` | `/gh-sync` 技能定義：決定歸檔目錄、產生任務總結、執行整合腳本、推送 |
| `scripts/sync_to_github.py` | 整合腳本：複製 artifacts、轉換 `transcript.jsonl` 為 `CONVERSATION.md`、執行 `git add`、依 `git diff --cached` 自動產生標註檔案狀態的 commit message |

---

## 使用說明

**HTML 檔案**：直接點開即可在瀏覽器檢視。部分檔案設計為 A4 列印排版，可用瀏覽器列印功能另存 PDF。

**xlsx 檔案**：建議用 Excel 或 Google Sheets 開啟以保留公式與格式。

**價格與規格**：報告中的工具價格、配額、功能可能已變動，特別是標註「待查證」的項目。訂閱或導入前請以官方頁面為準。

---

## 維護記錄

| 日期 | 變更 |
|---|---|
| 2026-12-06 | 移除 6 個空白 `template.md` 佔位檔；上傳 2 個檔案至 `AI 分析報告/`；移除與 `AI檔案效果圖/` 完全重複的 `AI生成工具/` 目錄 |

每次整理前都會建立備份標籤（`backup-before-cleanup-20261206`、`backup-before-upload-20261206`），可用 `git checkout <tag>` 還原。
