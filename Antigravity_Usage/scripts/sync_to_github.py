import argparse
import json
import shutil
import subprocess
from pathlib import Path

STATUS_LABELS = {
    "A": "Added / 新增",
    "M": "Modified / 修改",
    "D": "Deleted / 刪除",
    "R": "Renamed / 重新命名",
    "C": "Copied / 複製",
}

def export_transcript(transcript_path: Path, output_md: Path) -> bool:
    if not transcript_path.exists():
        return False
    lines = ["# Conversation Transcript\n"]
    with transcript_path.open("r", encoding="utf-8") as f:
        for raw in f:
            raw = raw.strip()
            if not raw:
                continue
            try:
                entry = json.loads(raw)
            except json.JSONDecodeError:
                continue
            # 依實際欄位擷取角色與文字內容（省略過長的系統或工具原始雜訊）
            role = entry.get("role") or entry.get("type") or "event"
            content = entry.get("content") or entry.get("text") or ""
            if isinstance(content, str) and content.strip():
                lines.append(f"## {role}\n\n{content.strip()}\n")
    output_md.write_text("\n".join(lines), encoding="utf-8")
    return True

def copy_artifacts(artifact_dir: Path, target_dir: Path) -> list[str]:
    copied = []
    if not artifact_dir.exists():
        return copied
    dest = target_dir / "artifacts"
    dest.mkdir(parents=True, exist_ok=True)
    for item in artifact_dir.iterdir():
        if item.name == ".system_generated":
            continue
        target = dest / item.name
        if item.is_file():
            shutil.copy2(item, target)
            copied.append(item.name)
    return copied

def build_commit_message(archive_dir: Path, conversation_id: str, note: str, msg_file: Path) -> None:
    subprocess.run(["git", "add", "-A"], check=True)
    result = subprocess.run(
        ["git", "diff", "--cached", "--name-status"],
        capture_output=True,
        text=True,
        encoding="utf-8",
        check=True,
    )
    status_lines = []
    for line in result.stdout.splitlines():
        parts = line.split("\t")
        if len(parts) >= 2:
            code = parts[0][0]  # 取首字母 (A/M/D/R/C)
            label = STATUS_LABELS.get(code, code)
            file_path = " -> ".join(parts[1:])
            # 額外標示屬於對話歸檔或產物
            category = " [對話/產物歸檔]" if str(archive_dir).replace("\\", "/") in file_path else ""
            status_lines.append(f"- [{code}: {label}]{category} {file_path}")

    title = f"chore(sync): integrate task {conversation_id[:8]}"
    if note:
        title += f" - {note}"

    body = [title, "", "### File Status Summary"]
    body.extend(status_lines if status_lines else ["- (No staged file changes)"])
    msg_file.write_text("\n".join(body), encoding="utf-8")

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--conversation-id", required=True)
    parser.add_argument("--artifact-dir", required=True)
    parser.add_argument("--archive-dir", required=True)
    parser.add_argument("--note", default="")
    args = parser.parse_args()

    archive_path = Path(args.archive_dir)
    archive_path.mkdir(parents=True, exist_ok=True)

    artifact_dir = Path(args.artifact_dir)
    copy_artifacts(artifact_dir, archive_path)

    transcript = artifact_dir / ".system_generated" / "logs" / "transcript.jsonl"
    export_transcript(transcript, archive_path / "CONVERSATION.md")

    msg_file = Path(".git") / "SYNC_COMMIT_MSG.txt"
    build_commit_message(archive_path, args.conversation_id, args.note, msg_file)
    print(f"Prepared commit message at: {msg_file}")

if __name__ == "__main__":
    main()
