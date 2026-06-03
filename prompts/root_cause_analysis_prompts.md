# Root Cause Analysis Prompts

## RCA Before Editing

```text
Please perform root cause analysis before modifying any files.

First explain:
1. What is failing
2. The most likely root cause
3. Evidence supporting this diagnosis
4. Relevant files or modules
5. The smallest safe fix
6. Validation steps

Do not edit files until I confirm the diagnosis and plan.
```

## Error Log Analysis

```text
Please analyze this error log first.

Do not change code yet.

Identify:
1. The exact error
2. The failing component
3. The likely trigger
4. The upstream and downstream impact
5. The minimum fix path
6. The validation method

Wait for my confirmation before editing.
```

## Avoid Random Trial Debugging

```text
Do not try random fixes.

Before editing, list the possible causes, rank them by likelihood, identify what evidence would confirm each cause, and recommend the smallest diagnostic step.
```

