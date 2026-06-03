# Example AGENTS.md Patch

## Codex Working Rules

### Analyze Before Editing

For non-trivial tasks, Codex should not edit files immediately. First provide:

1. Task understanding
2. Relevant files
3. Minimal change plan
4. Expected risks
5. Success criteria
6. Validation steps

Wait for confirmation before editing.

### Change Control

Prefer minimal, focused changes. Do not refactor unrelated files unless explicitly requested.

### Testing and Validation

Before modifying code, identify the smallest relevant validation method. After modifying code, report tests and validation results.

### Completion Report

After each task, summarize:

1. Files changed
2. Why they were changed
3. Tests or validations performed
4. Remaining risks
5. Suggested next step

