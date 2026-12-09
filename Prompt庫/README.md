# Prompt庫

存放 **Prompt 模板、Prompt Statement 本文，以及變數與分類定義**。

> 本目錄為**預留**：目前尚無內容檔，依現有檔案的使用軌跡推測後續會需要，故先建立。

---

## 為什麼推測會有這個資料夾

`../AI檔案效果圖/` 裡的兩份檔案都是 **Notion Prompt 庫的版面預覽**：

- `notion_prompt_library_preview.html`：頂部導覽、三個檢視、分類篩選、卡片編輯、**即時變數替換**
- `prompt-library-notion-mockup.html`：`個人化 Prompt Statement 庫｜Notion 配置效果圖`

也就是說，**版面已經設計好了，但倉庫裡還沒有實際的 Prompt 內容**。
一旦把預覽中的卡片落成可複製、可帶變數的模板，就需要一個獨立位置，且不能跟效果圖混在一起。

另外 `../AI應用指引/analyst-report-builder-skill-report.md` 記錄了跨平台建立「分析報告專家」技能的方法，這類技能通常也會附帶一組 system prompt / 指令模板。

---

## 放什麼

| 類型 | 常見格式 | 例子 |
|---|---|---|
| Prompt 模板、指令句 | `.md` `.txt` | 報告生成、逐項核對、翻譯、摘要模板 |
| 結構化 Prompt 集（含變數） | `.json` `.yaml` `.csv` | 對應 Notion 卡片的分類、標籤、變數表 |
| 變數說明、使用範例 | `.md` | `{{topic}}`、`{{tone}}` 的定義與填寫範例 |
| 模型差異對照的 Prompt 版本 | `.md` | 同一任務在 Claude／ChatGPT／Gemini 下的寫法 |

## 不放什麼

| 內容 | 改放 |
|---|---|
| 版面預覽、mockup HTML | `../AI檔案效果圖/` |
| 分析報告、評分表 | `../AI 分析報告/` |
| 協作流程、能力框架 | `../AI應用指引/` |
| 圖片、截圖 | `../素材/` |

---

## 建議結構與命名

```
Prompt庫/
├── README.md            ← 本檔
├── 報告生成/
├── 測試與QA/
└── 日常協作/
    └── <用途>_<版本>.md
```

- 變數統一用 `{{variable}}` 雙大括號，與 `notion_prompt_library_preview.html` 的即時替換設計一致。
- 檔名带模型尾綴時沿用 `_Claude` / `_ChatGPT` / `_Gemini`，方便與既有報告對照。
- 分類名稱建議與效果圖中的篩選標籤一致，讓預覽與內容能對得上。
