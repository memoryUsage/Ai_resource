---
name: gh-sync
description: >-
  Integrate generated workspace files, conversation artifacts, and transcript
  for the current task, label each file's Git status in the commit message,
  and push to GitHub when the user runs /gh-sync.
---

# GitHub Task Sync (`/gh-sync`)

當使用者執行 `/gh-sync`（可選填任務簡稱或狀態備註）時，依序執行以下步驟：

## Steps

1. **確定歸檔目錄名稱**：
   - 使用當天日期與任務英文短名稱（例如 `tasks/2026-12-03_feature-auth/`）。
2. **產出任務總結**：
   - 在歸檔目錄中建立 `SUMMARY.md`，簡述本次任務目標、完成的項目與結論。
3. **執行整合腳本**：
   - 執行 `./scripts/sync_to_github.py`，傳入當前的：
     - `--conversation-id`（目前對話 ID）
     - `--artifact-dir`（目前的 Artifact 目錄路徑）
     - `--archive-dir`（步驟 1 決定的歸檔目錄）
     - `--note`（使用者在 `/gh-sync` 後面附加的說明，若無則省略）
   - 腳本會將 Artifacts 複製進歸檔目錄、把 `transcript.jsonl` 轉換為可讀的 `CONVERSATION.md`、執行 `git add`，並依據 `git diff --cached --name-status` 自動產生標註每個檔案狀態的 Commit Message。
4. **確認並推送到 GitHub**：
   - 檢查 `git status` 確認無誤（確保沒有誤納入 `.env` 或敏感金鑰）。
   - 執行 `git commit -F <commit_msg_file>` 與 `git push`。
   - 回報 Commit Hash、遠端分支與各檔案狀態清單。
