# Task Decomposition Prompts

## Break Down Complex Task

```text
Please break this task into smaller steps before implementation.

For each step, provide:
1. Goal
2. Affected files or modules
3. Risk level
4. Validation method
5. Whether it can be done independently

Do not edit files until I confirm the step plan.
```

## Phase Plan

```text
Please propose a phased implementation plan.

Separate the work into:
1. Safe preparation
2. Minimal first implementation
3. Validation
4. Optional enhancements
5. Cleanup

Wait for confirmation before starting.
```

## First Small Step

```text
Please identify the smallest useful first step for this task.

The first step should:
1. Minimize file changes
2. Avoid unrelated refactoring
3. Be easy to validate
4. Preserve existing behavior
```

