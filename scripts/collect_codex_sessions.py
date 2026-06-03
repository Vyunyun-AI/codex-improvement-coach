#!/usr/bin/env python3
"""Conservatively collect Codex session-log availability.

By default this script only inspects a project-local `.codex` directory.
Scanning the user's home-level Codex logs must be explicitly enabled because
those logs may contain personal prompts, file paths, and private project data.
"""

from __future__ import annotations

import argparse
import json
from datetime import datetime, timedelta
from pathlib import Path


def candidate_roots(extra: list[str], include_home_codex: bool = False) -> list[Path]:
    roots = [Path.cwd() / ".codex"]
    if include_home_codex:
        roots.append(Path.home() / ".codex")
    roots.extend(Path(item) for item in extra)
    seen = set()
    unique = []
    for root in roots:
        resolved = root.expanduser()
        if str(resolved) not in seen:
            unique.append(resolved)
            seen.add(str(resolved))
    return unique


def collect(
    extra_roots: list[str],
    max_files: int = 20,
    include_home_codex: bool = False,
    since_days: int | None = None,
    redact_paths: bool = True,
) -> dict:
    result = {
        "session_logs_available": False,
        "session_log_paths": [],
        "prompts_found": [],
        "limitations": [],
        "privacy_note": (
            "Session paths are redacted by default. Home-level Codex logs are not scanned "
            "unless include_home_codex is enabled."
        ),
    }

    patterns = ["*.jsonl", "*.json", "*.log", "*.md", "*.txt"]
    cutoff = datetime.now() - timedelta(days=since_days) if since_days else None

    for root in candidate_roots(extra_roots, include_home_codex=include_home_codex):
        if not root.exists():
            result["limitations"].append(f"Candidate Codex log root not found: {root}")
            continue

        candidates = []
        for pattern in patterns:
            candidates.extend(path for path in root.rglob(pattern) if path.is_file())
        candidates = sorted(candidates, key=lambda path: path.stat().st_mtime, reverse=True)

        for path in candidates:
            if len(result["session_log_paths"]) >= max_files:
                break
            if cutoff and datetime.fromtimestamp(path.stat().st_mtime) < cutoff:
                continue
            if ".tmp" in path.parts or "plugins" in path.parts:
                continue
            if path.stat().st_size > 2_000_000:
                continue

            result["session_log_paths"].append(path.name if redact_paths else str(path))
            prompts = extract_prompt_snippets(path)
            result["prompts_found"].extend(prompts[:3])

    result["session_logs_available"] = bool(result["session_log_paths"])
    if not result["session_logs_available"]:
        result["limitations"].append(
            "Codex session logs were not found. Prompt quality analysis should not be scored directly."
        )
    elif not result["prompts_found"]:
        result["limitations"].append(
            "Session-like files were found, but original prompts were not confidently extracted."
        )

    return result


def extract_prompt_snippets(path: Path) -> list[str]:
    try:
        text = path.read_text(encoding="utf-8", errors="ignore")
    except OSError:
        return []

    snippets: list[str] = []
    if path.suffix.lower() in {".jsonl", ".json"}:
        for line in text.splitlines():
            try:
                obj = json.loads(line)
            except json.JSONDecodeError:
                continue
            snippet = extract_user_text(obj)
            if snippet:
                snippets.append(snippet[:500])
        return snippets

    prompt_markers = ["user prompt", "my request for codex", "user request"]
    for line in text.splitlines():
        lower = line.lower()
        if any(marker in lower for marker in prompt_markers):
            snippets.append(line.strip()[:500])
    return snippets


def extract_user_text(obj: object) -> str:
    if not isinstance(obj, dict):
        return ""
    payload = obj.get("payload", obj)
    if not isinstance(payload, dict):
        return ""
    kind = str(obj.get("type", payload.get("type", ""))).lower()
    role = str(payload.get("role", payload.get("author", ""))).lower()
    if role != "user" and "user" not in kind:
        return ""
    for key in ("text", "content", "message", "prompt"):
        value = payload.get(key)
        if isinstance(value, str) and value.strip():
            return value.strip()
    value = payload.get("items")
    if isinstance(value, list):
        parts = []
        for item in value:
            if isinstance(item, dict) and isinstance(item.get("text"), str):
                parts.append(item["text"])
        return "\n".join(parts).strip()
    return ""


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", action="append", default=[])
    parser.add_argument("--include-home-codex", action="store_true")
    parser.add_argument("--max-files", type=int, default=20)
    parser.add_argument("--since-days", type=int)
    parser.add_argument("--keep-session-paths", action="store_true")
    parser.add_argument("--output")
    args = parser.parse_args()

    data = collect(
        args.root,
        max_files=args.max_files,
        include_home_codex=args.include_home_codex,
        since_days=args.since_days,
        redact_paths=not args.keep_session_paths,
    )
    text = json.dumps(data, ensure_ascii=False, indent=2)
    if args.output:
        out = Path(args.output)
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(text + "\n", encoding="utf-8")
    else:
        print(text)


if __name__ == "__main__":
    main()
