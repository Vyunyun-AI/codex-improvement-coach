#!/usr/bin/env python3
"""Read previous review outputs and user profile files."""

from __future__ import annotations

import argparse
import csv
import json
from pathlib import Path


def snippets(folder: Path, limit: int = 10) -> list[dict]:
    if not folder.exists():
        return []
    items = []
    for path in sorted(folder.glob("*"), key=lambda p: p.stat().st_mtime, reverse=True)[:limit]:
        if not path.is_file():
            continue
        try:
            text = path.read_text(encoding="utf-8", errors="ignore")
        except OSError:
            text = ""
        items.append({"path": str(path), "snippet": text[:1200]})
    return items


def read_csv_rows(path: Path, limit: int = 20) -> list[dict]:
    if not path.exists():
        return []
    try:
        with path.open("r", encoding="utf-8", newline="") as handle:
            return list(csv.DictReader(handle))[-limit:]
    except OSError:
        return []


def collect(skill_root: Path) -> dict:
    skill_root = skill_root.resolve()
    history = skill_root / "history"
    outputs = skill_root / "outputs"
    profile = skill_root / "user_profile"

    data = {
        "previous_reports": snippets(history / "reports") + snippets(outputs, limit=3),
        "score_trends": read_csv_rows(outputs / "score_trend.csv") + [
            row for file in (history / "score_trends").glob("*.csv") for row in read_csv_rows(file)
        ] if (history / "score_trends").exists() else read_csv_rows(outputs / "score_trend.csv"),
        "recurring_issues": snippets(profile, limit=4) + snippets(history / "cases"),
        "previous_training_goals": snippets(history / "training_plans") + snippets(profile, limit=2),
        "prompt_library_changes": snippets(history / "prompts") + snippets(outputs, limit=3),
        "maturity_history": [],
        "limitations": [],
    }

    profile_file = profile / "codex_user_profile.md"
    if profile_file.exists():
        text = profile_file.read_text(encoding="utf-8", errors="ignore")
        for line in text.splitlines():
            if "Level" in line or "Maturity" in line or "成熟" in line:
                data["maturity_history"].append(line.strip())
    else:
        data["limitations"].append("User profile file was not found.")

    return data


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--skill-root", default=Path(__file__).resolve().parents[1])
    parser.add_argument("--output")
    args = parser.parse_args()

    data = collect(Path(args.skill_root))
    text = json.dumps(data, ensure_ascii=False, indent=2)
    if args.output:
        out = Path(args.output)
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(text + "\n", encoding="utf-8")
    else:
        print(text)


if __name__ == "__main__":
    main()

