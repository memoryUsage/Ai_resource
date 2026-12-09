# Antigravity_Usage

存放**維護這個知識庫用的技能定義與自動化腳本**。

與其他目錄不同：這裡放的不是知識內容，而是「讓檔案能被整理、歸檔、推送」的工具本身。

---

## 放什麼

| 類型 | 常見格式 | 例子 |
|---|---|---|
| 技能／指令定義（Skill） | `SKILL.md` | `/gh-sync` 的觸發條件與執行步驟 |
| 自動化腳本 | `.py` `.sh` | 複製 artifacts、轉檔、`git add`、產生 commit message |
| 工具的設定說明、參數文件 | `.md` `.json` | 腳本參數對照、環境需求 |

## 不放什麼

| 內容 | 改放 |
|---|---|
| 一般報告、指引、Prompt | 對應的主題目錄 |
| 單次任務的歸檔包（`SUMMARY.md`／`CONVERSATION.md`） | `../tasks/` |
| 圖片、素材 | `../素材/` |
| 個人憑證、Token、`.env` | **不要進倉庫**，見 `.gitignore` |

---

## 現有檔案

| 檔案 | 內容 |
|---|---|
| `SKILL.md` | `/gh-sync` 技能定義：決定歸檔目錄、產出任務總結、執行整合腳本、確認後推送 |
| `scripts/sync_to_github.py` | 整合腳本：複製 artifacts、將 `transcript.jsonl` 轉為 `CONVERSATION.md`、執行 `git add`，並依 `git diff --cached --name-status` 自動產生標註每個檔案狀態（A／M／D／R／C）的 commit message |

---

## `/gh-sync` 流程摘要

1. 決定歸檔目錄：`../tasks/YYYY-MM-DD_<英文短名>/`
2. 在該目錄產出 `SUMMARY.md`（任務目標、完成項目、結論）
3. 執行 `./scripts/sync_to_github.py`，帶入 `--conversation-id`、`--artifact-dir`、`--archive-dir`、`--note`
4. 檢查 `git status`（確認未誤納入 `.env` 或金鑰），再 `git commit` 與 `git push`
5. 回報 commit hash、遠端分支與各檔案狀態清單

> 這個流程正是本倉庫預留 `../tasks/` 目錄的依據。

---

## 維護提醒

- 推送用的 SSH key 放在本機 `~/.ssh/id_ed25519_github`，**不要把私鑰或任何憑證寫進倉庫**。
- 連線時需帶 `GIT_SSH_COMMAND="ssh -i ~/.ssh/id_ed25519_github -o IdentitiesOnly=yes"`。
- 腳本會自動 `git add`，執行前請先確認工作區沒有不想提交的暫存檔。
