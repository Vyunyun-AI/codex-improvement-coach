# Personal Codex Prompt Library

This file stores reusable Codex prompts selected from review reports.

## Core Workflow Prompt

```text
Before editing any files, first summarize the task goal, identify the relevant files, propose a minimal change plan, define success criteria, and list validation steps. Wait for my confirmation before making changes.
```

## Root Cause First Prompt

```text
Please perform root cause analysis first. Do not modify files yet. Identify the likely root cause, supporting evidence, relevant files, minimal fix, and validation steps. Wait for confirmation before editing.
```

## Minimal Change Prompt

```text
Make the smallest safe change needed to achieve the goal. Do not refactor unrelated files or change business logic unless explicitly requested.
```

## Completion Report Prompt

```text
After finishing, summarize the files changed, why they changed, tests or validations performed, remaining risks, and the recommended next step.
```

