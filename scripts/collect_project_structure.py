#!/usr/bin/env python3
"""Collect generic project structure and AGENTS.md health."""

from __future__ import annotations

import argparse
import json
from pathlib import Path


COMMON_CONFIGS = {
    "package.json",
    "pyproject.toml",
    "requirements.txt",
    "Cargo.toml",
    "go.mod",
    "pom.xml",
    "build.gradle",
    "Makefile",
    "Dockerfile",
    ".github",
}


def read_lower(path: Path) -> str:
    try:
        return path.read_text(encoding="utf-8", errors="ignore").lower()
    except OSError:
        return ""


def agents_health(text: str) -> dict:
    checks = {
        "has_project_structure": ["project structure", "directory", "module", "项目结构", "目录"],
        "has_setup_commands": ["setup", "install", "bootstrap", "安装", "初始化"],
        "has_test_commands": ["test", "pytest", "npm test", "验证", "测试"],
        "has_code_style": ["style", "lint", "format", "coding", "代码风格"],
        "has_change_control": ["change control", "minimal change", "scope", "修改范围", "最小修改"],
        "has_do_not_touch_rules": ["do not touch", "do-not-touch", "不要修改", "禁止修改"],
        "has_completion_report_format": ["completion report", "summary", "tests run", "完成报告"],
        "has_large_change_rule": ["large change", "more than 5 files", "approval", "大型修改", "确认"],
    }
    return {key: any(token in text for token in tokens) for key, tokens in checks.items()}


def count_todo_fixme(repo: Path) -> int:
    count = 0
    skip_dirs = {".git", "node_modules", ".venv", "venv", "dist", "build", "__pycache__"}
    for path in repo.rglob("*"):
        if any(part in skip_dirs for part in path.parts):
            continue
        if not path.is_file() or path.stat().st_size > 1_000_000:
            continue
        try:
            text = path.read_text(encoding="utf-8", errors="ignore")
        except OSError:
            continue
        upper = text.upper()
        count += upper.count("TODO") + upper.count("FIXME")
    return count


def collect(repo: Path) -> dict:
    repo = repo.resolve()
    readme = next((p for p in [repo / "README.md", repo / "readme.md"] if p.exists()), None)
    agents = repo / "AGENTS.md"
    top = []
    configs = []
    observations = []

    if repo.exists():
        for child in sorted(repo.iterdir(), key=lambda p: p.name.lower()):
            if child.name == ".git":
                continue
            top.append({"name": child.name, "type": "dir" if child.is_dir() else "file"})
            if child.name in COMMON_CONFIGS:
                configs.append(child.name)
    else:
        observations.append("Repository path does not exist.")

    text = read_lower(agents) if agents.exists() else ""
    health = agents_health(text)

    if not readme:
        observations.append("README.md was not found.")
    if not agents.exists():
        observations.append("AGENTS.md was not found; Codex lacks project-specific working rules.")
    else:
        missing = [key for key, present in health.items() if not present]
        if missing:
            observations.append("AGENTS.md exists but is missing: " + ", ".join(missing))

    data = {
        "repo_path": str(repo),
        "has_readme": bool(readme),
        "has_agents_md": agents.exists(),
        "common_config_files": configs,
        "top_level_structure": top,
        "todo_fixme_count": count_todo_fixme(repo) if repo.exists() else 0,
        "agents_md_health": health,
        "observations": observations,
    }
    return data


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--repo", default=".")
    parser.add_argument("--output")
    args = parser.parse_args()

    data = collect(Path(args.repo))
    text = json.dumps(data, ensure_ascii=False, indent=2)
    if args.output:
        out = Path(args.output)
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(text + "\n", encoding="utf-8")
    else:
        print(text)


if __name__ == "__main__":
    main()

