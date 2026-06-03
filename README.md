# Codex Improvement Coach

Codex Improvement Coach is a Codex skill for reviewing how a user works with Codex across projects. It classifies recent Codex activity, evaluates evidence quality, identifies workflow patterns, checks AGENTS.md health, scores usage habits, and produces practical coaching feedback in Chinese with copy-ready English prompts.

## What It Helps With

- Daily, weekly, monthly, or custom Codex usage reviews
- Prompt quality and task decomposition feedback
- Change control, validation, debugging, and git discipline coaching
- AGENTS.md health checks and suggested patches
- Reusable opening prompts for bug fixes, new features, refactoring, research, and validation
- Long-term Codex usage maturity tracking

## Install

Copy this folder into your Codex skills directory:

```powershell
Copy-Item -Recurse .\codex-improvement-coach $HOME\.codex\skills\codex-improvement-coach
```

Then start a new Codex thread and use:

```text
Use $codex-improvement-coach to run my weekly Codex usage review.
```

## Suggested Usage

```text
Use $codex-improvement-coach to review my last 7 days of Codex usage.
Focus on task decomposition, validation habits, and change control.
Use current project evidence and any project-local handoff files first.
```

For broader evidence:

```text
Use $codex-improvement-coach to review my last 7 days of Codex usage.
You may include home-level Codex session logs, but summarize and redact local paths.
```

## Privacy Model

This skill is designed to avoid unnecessary private-data collection.

By default, bundled scripts do not scan `~/.codex`. The session collector only checks project-local `.codex` unless `--include-home-codex` is explicitly passed. When session logs are used, local paths are redacted by default.

Do not commit generated personal review outputs to a public repository. The `.gitignore` excludes:

- `outputs/`
- `history/`
- `user_profile/`
- `.codex/`
- Python cache files

## Bundled Resources

- `SKILL.md`: Codex-facing workflow instructions
- `agents/openai.yaml`: UI metadata for Codex
- `scripts/`: evidence collection helpers
- `templates/`: report and AGENTS.md templates
- `prompts/`: reusable prompt library
- `examples/`: sanitized example outputs

## Validation

Compile the Python helper scripts:

```powershell
python -m py_compile .\scripts\*.py
```

Generate a review input JSON from the current project:

```powershell
python .\scripts\generate_review_input.py --repo . --period recent-7-days --output .\outputs\review_input.json
```

To include home-level Codex sessions, opt in explicitly:

```powershell
python .\scripts\generate_review_input.py --repo . --period recent-7-days --include-home-codex --session-since-days 7 --output .\outputs\review_input.json
```

## Limitations

- The scripts collect evidence; Codex still performs the final coaching synthesis.
- Prompt quality should be treated as inferred unless original prompts are available.
- Git analysis depends on the `git` command being available and the target path being a git repository.
- This is coaching support, not legal, financial, medical, security, or compliance advice.

## License

MIT License. See [LICENSE](LICENSE).
