# Codex Opening Prompts

## Bug Fix Opening Prompt

```text
Please investigate this bug first. Do not modify files immediately.

First, identify:
1. The likely root cause
2. The relevant files
3. The minimum safe fix
4. The success criteria
5. The validation steps

After that, wait for my confirmation before editing.
```

## New Feature Opening Prompt

```text
Please help me design this feature before coding.

First, summarize:
1. Your understanding of the feature goal
2. The affected modules
3. The implementation options
4. The risks
5. The smallest first-step implementation plan
6. The success criteria

Do not edit files until I confirm the plan.
```

## Refactoring Opening Prompt

```text
Please review this code for refactoring opportunities.

Focus only on readability, maintainability, and reducing duplication.

Do not change:
- business logic
- API behavior
- database schema
- unrelated files

Before editing, list the files you plan to modify and explain why.
```

## Minimal Change Control Prompt

```text
Before making any changes, identify the smallest safe change set.

Do not modify unrelated files.

If you think additional files must be changed, explain why and wait for confirmation.
```

## Root Cause Analysis Opening Prompt

```text
Please perform root cause analysis first.

Do not modify files yet.

Analyze:
1. What is failing
2. Where the failure likely starts
3. What evidence supports the diagnosis
4. What files need inspection
5. What minimal fix is likely needed
6. How the fix should be validated

Wait for confirmation before editing.
```

