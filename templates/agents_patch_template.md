# Suggested AGENTS.md Patch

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

If additional files appear necessary, explain why before modifying them.

### Testing and Validation

Before modifying code, identify the smallest relevant validation method.

After modifying code, report:

1. Tests run
2. Validation result
3. Any tests that could not be run
4. Manual validation steps, if needed

### Completion Report

After each task, summarize:

1. Files changed
2. Why they were changed
3. Tests or validations performed
4. Remaining risks
5. Suggested next step

### Large Change Rule

For large changes, architecture changes, or modifications affecting more than 5 files:

1. Stop before editing
2. Propose a phased plan
3. Wait for user confirmation
4. Create or recommend a git checkpoint

### Do-Not-Touch Rule

Do not modify unrelated files, generated files, credentials, environment files, lock files, database migrations, public APIs, or configuration files unless explicitly requested.

If such files must be changed, explain why and wait for confirmation.

