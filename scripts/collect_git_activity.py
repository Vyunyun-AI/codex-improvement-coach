#!/usr/bin/env python3
"""Collect generic git activity for Codex usage review."""

from __future__ import annotations

import argparse
import json
import shutil
import subprocess
from collections import Counter
from pathlib import Path


def run_git(repo: Path, args: list[str]) -> tuple[bool, str]:
    if not shutil.which("git"):
        return False, "git command is not available"
    try:
        completed = subprocess.run(
            ["git", *args],
            cwd=repo,
            text=True,
            capture_output=True,
            check=False,
            timeout=20,
        )
    except Exception as exc:  # pragma: no cover - defensive for host issues
        return False, str(exc)
    if completed.returncode != 0:
        return False, (completed.stderr or completed.stdout).strip()
    return True, completed.stdout.strip()


def is_git_repo(repo: Path) -> bool:
    ok, out = run_git(repo, ["rev-parse", "--is-inside-work-tree"])
    return ok and out.strip().lower() == "true"


def parse_name_status(text: str) -> list[str]:
    files: list[str] = []
    for line in text.splitlines():
        parts = line.split("\t")
        if len(parts) >= 2:
            files.append(parts[-1])
    return files


def collect(repo: Path, since: str) -> dict:
    repo = repo.resolve()
    result = {
        "repo_path": str(repo),
        "is_git_repo": False,
        "period": since,
        "status_summary": "",
        "commits": [],
        "changed_files": [],
        "diff_summary": {},
        "large_change_signals": [],
        "repeated_change_files": [],
        "commit_message_observations": [],
        "risk_signals": [],
        "limitations": [],
    }

    if not repo.exists():
        result["limitations"].append("Repository path does not exist.")
        return result
    if not is_git_repo(repo):
        result["limitations"].append("Path is not a git repository or git is unavailable.")
        return result

    result["is_git_repo"] = True

    ok, status = run_git(repo, ["status", "--short"])
    result["status_summary"] = status if ok else ""
    if not ok:
        result["limitations"].append(f"Could not collect git status: {status}")

    ok, log_text = run_git(
        repo,
        ["log", f"--since={since}", "--date=iso", "--pretty=format:%H%x09%ad%x09%s"],
    )
    if ok:
        for line in log_text.splitlines():
            parts = line.split("\t", 2)
            if len(parts) == 3:
                result["commits"].append({"hash": parts[0], "date": parts[1], "message": parts[2]})
    else:
        result["limitations"].append(f"Could not collect git log: {log_text}")

    ok, name_status = run_git(repo, ["diff", "--name-status", "HEAD"])
    changed = parse_name_status(name_status) if ok else []
    if not changed:
        ok_cached, cached = run_git(repo, ["diff", "--cached", "--name-status"])
        changed = parse_name_status(cached) if ok_cached else []
    result["changed_files"] = sorted(set(changed))

    ok, stat = run_git(repo, ["diff", "--stat", "HEAD"])
    result["diff_summary"] = {
        "stat": stat if ok else "",
        "changed_file_count": len(result["changed_files"]),
    }
    if not ok:
        result["limitations"].append(f"Could not collect git diff summary: {stat}")

    if len(result["changed_files"]) > 5:
        result["large_change_signals"].append("More than 5 files changed; review change control and checkpoint discipline.")
        result["risk_signals"].append("Too many files changed at once.")
    if len(result["changed_files"]) > 15:
        result["large_change_signals"].append("Very large changed-file count; consider phased review.")

    per_commit_files: list[str] = []
    for commit in result["commits"][:50]:
        ok, files = run_git(repo, ["show", "--name-only", "--pretty=format:", commit["hash"]])
        if ok:
            per_commit_files.extend([line.strip() for line in files.splitlines() if line.strip()])
    repeated = [file for file, count in Counter(per_commit_files).items() if count >= 3]
    result["repeated_change_files"] = sorted(repeated)
    if repeated:
        result["risk_signals"].append("Repeated changes to the same files may indicate rework or unstable debugging.")

    vague_words = {"fix", "update", "change", "misc", "wip", "temp"}
    for commit in result["commits"]:
        message = commit["message"].strip()
        lower = message.lower()
        if len(message) < 12 or lower in vague_words:
            result["commit_message_observations"].append(
                {"hash": commit["hash"], "message": message, "observation": "Commit message is too vague or short."}
            )

    if result["status_summary"]:
        result["risk_signals"].append("Working tree has uncommitted changes; review checkpoint discipline.")
    if not result["commits"]:
        result["risk_signals"].append("No commits found in selected period; trend evidence may be weak.")

    return result


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--repo", default=".")
    parser.add_argument("--since", default="7 days ago")
    parser.add_argument("--output")
    args = parser.parse_args()

    data = collect(Path(args.repo), args.since)
    text = json.dumps(data, ensure_ascii=False, indent=2)
    if args.output:
        out = Path(args.output)
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(text + "\n", encoding="utf-8")
    else:
        print(text)


if __name__ == "__main__":
    main()

