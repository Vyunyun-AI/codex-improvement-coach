# Example Prompt Improvement Case

## Original Prompt

```text
帮我修复这个问题。
```

## Prompt Score

4/10

## Missing Elements

- Error log
- Reproduction steps
- Relevant files
- Success criteria
- Validation method
- Change boundary

## Problem

这个 prompt 太宽泛。Codex 只能猜测问题原因，容易直接进入试错式修改。

## Improved Prompt

```text
Please investigate this issue first. Do not modify files immediately.

Context:
- The issue happens when users submit the login form.
- Relevant files may include the login page, auth service, and API route handler.

First:
1. Identify the likely root cause.
2. List the files you need to inspect.
3. Propose the minimal safe fix.
4. Define success criteria.
5. List validation steps.

Wait for my confirmation before editing.
```

## Why This Is Better

这个 prompt 要求 Codex 先分析再修改，补充了上下文、可能相关文件、最小修复、验收标准和验证步骤，可以减少乱改和反复试错。

