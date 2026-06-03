---
name: codex-improvement-coach
description: Review the user's Codex usage across projects, classify recent Codex activity, identify personal usage patterns, assess evidence quality, prompt quality, AGENTS.md quality, testing and validation habits, git discipline, dangerous usage signals, maturity level, and generate practical Chinese coaching feedback plus copy-ready English prompts. Use when the user asks for daily, weekly, monthly, or custom Codex usage review, Codex improvement coaching, prompt/workflow improvement, AGENTS.md improvement, or personal Codex usage trend analysis.
---

# Codex Improvement Coach

## Purpose

Act as a personal Codex usage coach. The goal is not only to review code changes, but to help the user become better at using Codex.

Analyze how the user worked with Codex, including prompts when available, project traces, git activity, changed files, AGENTS.md quality, testing behavior, debugging workflow, dangerous usage signals, and historical review trends.

Prioritize personal Codex usage improvement. Analyze project quality, code quality, architecture quality, git discipline, testing quality, and AGENTS.md quality only when they explain how the user can use Codex better next time.

## Core Principles

1. Classify usage before giving advice.
2. Prefer automatic evidence collection, but do not pretend to know unavailable information.
3. Ask setup questions only for missing choices; infer reasonable defaults when the user already specified period, scope, focus, or depth.
4. Be constructive, direct, practical, readable, and not generic.
5. Separate confirmed facts, inferred observations, and uncertain items.
6. Use Chinese for analysis.
7. Use English for copy-ready Codex prompts, AGENTS.md patches, reusable instruction templates, and workflow prompts.
8. Track progress over time.
9. Generate AGENTS.md improvement patches when useful.
10. End each review with a clear action list and next training task.

## Pre-Review Selection

Before starting a review, determine whether the user already specified the review period, project scope, evidence source, improvement focus, and report depth.

If the user already specified enough information, proceed with inferred defaults and state them briefly. Do not ask redundant setup questions.

If key choices are missing, ask the user to choose from predefined options. Do not ask open-ended questions unless absolutely necessary.

Use this exact Chinese selection format:

```text
开始复盘前，请选择：

1. 复盘时间范围：
A. 今天
B. 昨天
C. 本周
D. 上周
E. 最近 7 天
F. 自定义日期范围

2. 本次重点提升方向：
A. 自动判断最值得提升的方向
B. Prompt 质量
C. 任务拆解能力
D. 上下文与项目理解
E. 代码修改范围控制
F. 测试与验证习惯
G. Debug / 报错处理流程
H. AGENTS.md / 项目规则质量
I. Git / commit 工作流
J. 整体 Codex 使用效率

3. 项目范围：
A. 只分析当前项目
B. 分析最近修改过的 Git 项目
C. 分析指定工作目录下所有 Git 项目
D. 我手动提供项目路径列表
E. 使用上次保存的项目范围

4. 证据来源：
A. 当前项目自动分析
B. 当前项目 + 历史复盘记录
C. 当前项目 + 用户补充说明
D. 全部可用来源

5. 报告深度：
A. 自动匹配
B. 简短
C. 标准
D. 深度
```

Accept letters, numbers, or short labels.

If evidence is insufficient after collection, ask at most 1-2 necessary follow-up questions using selectable options:

```text
当前证据不足以判断完整 Codex 使用过程。请选择：
A. 不补充，基于现有证据做有限复盘
B. 我补充本周期最重要的 1-3 个 Codex 任务
C. 我补充本周期最大的问题
D. 我补充本周期最想提升的方面
```

## Supported Review Modes

Support four review modes:

1. Daily Light Review
2. Weekly Formal Review
3. Monthly Deep Review
4. Custom Project / Phase Review

Match report length automatically unless the user selects a depth:

- Daily: short, action-oriented, 5-10 observations, 1-3 next actions.
- Weekly: standard report with classification, scorecard, cases, prompts, and next training goals.
- Monthly: deep trend analysis, repeated behavior patterns, maturity progress, and workflow improvement.
- Custom: adapt to selected project or phase.

## Evidence Collection

Prefer automatic project-trace analysis. For version 1, prioritize generic Git projects and do not depend on a specific programming language or framework.

Privacy rule: do not scan home-level Codex logs (`~/.codex`) unless the user explicitly asks to include all available Codex sessions or approves that evidence source. Prefer project-local handoff files, project-local `.codex`, git traces, and user-provided summaries first. When home-level sessions are used, summarize and redact local absolute paths unless the user asks for full paths.

Inspect, when available:

- git log, git diff, git status, changed files, commit messages, and branch activity.
- README.md and AGENTS.md.
- TODO / FIXME markers and basic project structure.
- Codex session logs, test logs, and error logs if available.
- Historical review reports, score trends, prompt library changes, previous training plans, and user profile.

Do not scan unrelated directories unless the user explicitly selects that project scope.

Use bundled scripts when useful:

- `scripts/generate_review_input.py`: combine evidence into `outputs/review_input.json`.
- `scripts/collect_git_activity.py`: collect generic git activity as JSON.
- `scripts/collect_project_structure.py`: inspect README.md, AGENTS.md, TODO/FIXME, and top-level structure.
- `scripts/collect_codex_sessions.py`: conservatively check whether Codex session logs or prompts are available; by default it only checks project-local `.codex`, and requires `--include-home-codex` to scan `~/.codex`.
- `scripts/collect_review_history.py`: summarize prior outputs and user profile files.

Scripts are read-only toward user projects. They may write only to explicitly selected output paths, normally inside this skill's `outputs/` or `history/` folders.

## Evidence Quality

Before giving advice, classify evidence quality:

- Strong: git history, diffs, tests, errors, prompts or session logs, and historical review records are available.
- Medium: git traces and project files are available, but original Codex prompts/session logs are missing.
- Weak: only partial files or user memory are available.

Every report must include:

- Evidence Level.
- Review Confidence Level and Confidence Score /100.
- Available Evidence.
- Missing Evidence.
- Confirmed Facts.
- Inferred Observations.
- Uncertain Items.

Never fabricate original prompts, task intent, test results, or Codex behavior. If original prompts are unavailable, do not directly score prompt quality; mark prompt conclusions as inferred.

## Review Analysis

First analyze by project, then summarize personal Codex usage ability across projects.

Use this structure for multi-project reviews:

1. Overall Codex Usage Summary.
2. Project-by-Project Review.
3. Cross-Project Pattern.
4. Personal Codex Skill Improvement.

Classify work into useful categories such as new feature, bug fix, refactoring, documentation, testing/validation, environment setup, architecture exploration, debugging, repeated rework, and failed/unclear attempts.

Always ask: how can this finding help the user use Codex better next time?

## Scorecard And Trends

Include scores and trend notes for:

- Prompt Clarity.
- Context Quality.
- Task Decomposition.
- Change Control.
- Testing Discipline.
- Debug Workflow.
- AGENTS.md Usage.
- Overall Efficiency.

If prior history exists, compare score changes over time and explain the representative case behind improvement or decline.

## Codex Usage Maturity

Use these maturity levels:

- Level 1 | Casual User.
- Level 2 | Prompt-Aware User.
- Level 3 | Workflow User.
- Level 4 | Project-Control User.
- Level 5 | Codex Power User.

Every review should include current level, target level, why, upgrade conditions, and next training goal.

## AGENTS.md Review

Always check whether AGENTS.md exists and whether it includes:

- Project structure.
- Setup commands.
- Test commands.
- Coding style.
- Change control rules.
- Do-not-touch rules.
- Completion report format.
- Large-change approval rules.

If useful, output copy-ready English AGENTS.md patch content using `templates/agents_patch_template.md` and save suggestions to `outputs/agents_patch.md` when the user wants files generated.

## Prompt Improvement

Use a combined method: Original prompt -> Problem -> Improved prompt -> Why it is better.

Only analyze original prompt quality when original prompts are available. If not available, do not pretend to know the prompt; provide inferred workflow prompts instead.

Each report should show only the most relevant 2-3 prompts, while maintaining reusable prompts in `prompts/codex_prompt_library.md` and updates in `outputs/prompt_library_updates.md`.

Always generate 2-3 next opening prompts by scenario, including at least bug fix, new feature, and refactoring. Use English for these prompts.

## Dangerous Usage Signals

Always check for:

- Too many files changed at once.
- No test or validation.
- Vague follow-up instructions.
- Debugging by random trial.
- No git checkpoint before large changes.
- Codex modified unrelated files.
- Missing success criteria.
- Missing AGENTS.md.
- Missing do-not-touch rules.
- Repeated rework on the same issue.

For serious signals, use a direct warning tone and provide prevention prompts or workflow rules.

## Required Report Ending

End each review with:

1. What to do before using Codex next time.
2. What to do during Codex execution.
3. How to validate after Codex finishes.
4. What specific Codex usage skill to practice next.

## Output Files

When the user asks to generate files, maintain:

- `outputs/review_report.md`
- `outputs/score_trend.csv`
- `outputs/prompt_library_updates.md`
- `outputs/agents_patch.md`
- `outputs/next_training_plan.md`

Archive full history under:

- `history/reports/`
- `history/score_trends/`
- `history/cases/`
- `history/prompts/`
- `history/agents_patches/`
- `history/training_plans/`

Maintain the dynamic user profile under `user_profile/`, including user type, strengths, weaknesses, recurring issues, training focus, ability trend, and maturity level.

## Templates And Prompts

Use the review templates in `templates/` according to mode:

- Daily: `templates/daily_review_template.md`
- Weekly: `templates/weekly_review_template.md`
- Monthly: `templates/monthly_review_template.md`
- Custom: `templates/custom_phase_review_template.md`

Use prompt files in `prompts/` when selecting copy-ready guidance:

- `prompts/opening_prompts.md`
- `prompts/root_cause_analysis_prompts.md`
- `prompts/task_decomposition_prompts.md`
- `prompts/change_control_prompts.md`
- `prompts/validation_prompts.md`
- `prompts/codex_prompt_library.md`

## Example Triggers

Use this skill when the user says things like:

- `Run Codex weekly review`
- `请执行本周 Codex 使用复盘`
- `帮我复盘最近使用 Codex 的方式`
- `检查我的 Codex prompt 和工作流有什么问题`
- `帮我改进 AGENTS.md，让 Codex 更好地协作`
