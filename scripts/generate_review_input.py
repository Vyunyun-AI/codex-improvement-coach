#!/usr/bin/env python3
"""Combine collected evidence into one review_input.json."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

from collect_codex_sessions import collect as collect_sessions
from collect_git_activity import collect as collect_git
from collect_project_structure import collect as collect_structure
from collect_review_history import collect as collect_history


PERIOD_TO_SINCE = {
    "today": "midnight",
    "yesterday": "2 days ago",
    "this-week": "7 days ago",
    "last-week": "14 days ago",
    "recent-7-days": "7 days ago",
    "this-month": "30 days ago",
}


def evidence_quality(git_data: dict, structure: dict, sessions: dict, history: dict) -> dict:
    available = []
    missing = []

    if git_data.get("is_git_repo"):
        available.extend(["git status", "git log", "git diff summary"])
    else:
        missing.append("git repository evidence")
    if structure.get("has_readme"):
        available.append("README.md")
    else:
        missing.append("README.md")
    if structure.get("has_agents_md"):
        available.append("AGENTS.md")
    else:
        missing.append("AGENTS.md")
    if sessions.get("prompts_found"):
        available.append("original Codex prompts or session clues")
    else:
        missing.append("original Codex prompts/session logs")
    if history.get("previous_reports"):
        available.append("historical review outputs")
    else:
        missing.append("historical review outputs")

    if "original Codex prompts/session logs" not in missing and git_data.get("is_git_repo"):
        level = "Strong"
        confidence = 85
    elif git_data.get("is_git_repo") or structure.get("has_agents_md") or structure.get("has_readme"):
        level = "Medium"
        confidence = 68
    else:
        level = "Weak"
        confidence = 40

    return {
        "evidence_level": level,
        "confidence_level": "High" if confidence >= 80 else "Medium" if confidence >= 60 else "Low",
        "confidence_score": confidence,
        "available_evidence": available,
        "missing_evidence": missing,
        "confirmed_facts": [],
        "inferred_observations": [],
        "uncertain_items": missing,
    }


def combine(args: argparse.Namespace) -> dict:
    repo = Path(args.repo).resolve()
    skill_root = Path(args.skill_root).resolve()
    since = args.since or PERIOD_TO_SINCE.get(args.period, args.period)

    git_data = collect_git(repo, since)
    structure = collect_structure(repo)
    sessions = collect_sessions(
        args.session_root,
        max_files=args.session_max_files,
        include_home_codex=args.include_home_codex,
        since_days=args.session_since_days,
        redact_paths=not args.keep_session_paths,
    )
    history = collect_history(skill_root)
    quality = evidence_quality(git_data, structure, sessions, history)

    risk_signals = []
    risk_signals.extend(git_data.get("risk_signals", []))
    risk_signals.extend(structure.get("observations", []))
    if not structure.get("has_agents_md"):
        risk_signals.append("Missing AGENTS.md.")
    if structure.get("has_agents_md"):
        health = structure.get("agents_md_health", {})
        for key, present in health.items():
            if not present:
                risk_signals.append(f"AGENTS.md missing {key}.")
    if not sessions.get("prompts_found"):
        risk_signals.append("Original prompts unavailable; prompt quality should be treated as inferred.")

    return {
        "review_period": args.period,
        "improvement_focus": args.improvement_focus,
        "project_scope": args.project_scope,
        "evidence_source_scope": args.evidence_source_scope,
        "report_depth": args.report_depth,
        "projects": [{"repo_path": str(repo)}],
        "evidence_quality": quality,
        "git_activity": git_data,
        "project_structure": structure,
        "codex_sessions": sessions,
        "history": history,
        "missing_evidence": quality["missing_evidence"],
        "risk_signals": sorted(set(risk_signals)),
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--repo", default=".")
    parser.add_argument("--period", default="this-week")
    parser.add_argument("--since")
    parser.add_argument("--improvement-focus", default="auto")
    parser.add_argument("--project-scope", default="current-project")
    parser.add_argument("--evidence-source-scope", default="current-project")
    parser.add_argument("--report-depth", default="auto")
    parser.add_argument("--skill-root", default=Path(__file__).resolve().parents[1])
    parser.add_argument("--session-root", action="append", default=[])
    parser.add_argument("--include-home-codex", action="store_true")
    parser.add_argument("--session-max-files", type=int, default=20)
    parser.add_argument("--session-since-days", type=int)
    parser.add_argument("--keep-session-paths", action="store_true")
    parser.add_argument("--output", default="outputs/review_input.json")
    args = parser.parse_args()

    data = combine(args)
    text = json.dumps(data, ensure_ascii=False, indent=2)
    out = Path(args.output)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text + "\n", encoding="utf-8")
    print(text)


if __name__ == "__main__":
    main()
