# Weekly Codex Formal Review｜示例

## 1. 一页总结

本周你主要在 Project A 和 Project B 中使用 Codex，任务集中在 bug fix、新功能收尾和少量重构。整体来看，你已经开始让 Codex 先分析再修改，这是一个明显进步；但在较大改动前，成功标准和验证计划仍然不够稳定。

| 项目 | 结果 |
|---|---|
| 复盘周期 | 最近 7 天 |
| 项目数量 | 2 |
| 主要任务类型 | Bug Fix / New Feature / Refactoring |
| 本周最大进步 | 开始要求 Codex 解释修改范围 |
| 本周最大问题 | 部分任务缺少明确验收标准和测试闭环 |
| 下周训练重点 | Change Control + Validation Discipline |
| 复盘可信度 | Medium, 72/100 |

## 2. Usage Classification

| 类型 | 项目 | 证据 | 评价 |
|---|---|---|---|
| Bug Fix | Project A | git diff, changed files | 范围较集中，但缺少失败前后的验证记录 |
| New Feature | Project B | commit messages, README update | 需求拆解较好，提交信息偏笼统 |
| Refactoring | Project A | diff summary | 有可读性收益，但应提前声明不改变业务行为 |

## 3. Evidence Quality｜证据质量说明

Evidence Level: Medium

Confidence Level: Medium

Confidence Score: 72/100

Available Evidence:

- git log: available
- git diff: available
- git status: available
- README.md: available
- AGENTS.md: missing in Project B

Missing Evidence:

- Original Codex prompts
- Codex session logs
- Complete test logs

Confirmed Facts:

- Project A 本周有多次同一文件反复修改。
- Project B 缺少 AGENTS.md。
- 部分 commit message 只描述结果，没有描述验证。

Inferred Observations:

- Prompt 中可能没有持续要求 Codex 输出成功标准。
- Debug 过程可能存在试错式修改。

Uncertain Items:

- 无法确认原始 prompt 是否清晰。
- 无法确认 Codex 是否曾提出测试计划。

## 4. Scorecard

| 维度 | 分数 | 趋势 | 说明 |
|---|---:|---|---|
| Prompt Clarity | 6 | -> | 无原始 prompt，基于任务痕迹推断 |
| Context Quality | 7 | up | README 与模块边界较清楚 |
| Task Decomposition | 6 | -> | 大任务有拆分，但阶段验收不足 |
| Change Control | 5 | down | 同一文件反复修改较多 |
| Testing Discipline | 5 | -> | 缺少稳定测试记录 |
| Debug Workflow | 5 | -> | 需要先诊断再修改 |
| AGENTS.md Usage | 4 | down | Project B 缺失 AGENTS.md |
| Overall Efficiency | 6 | -> | 能完成任务，但返工成本偏高 |

## 5. Codex Usage Maturity

Current Level: Level 2 | Prompt-Aware User

Target Level: Level 3 | Workflow User

Why: 你已经意识到 prompt 会影响结果，但还没有稳定地把“分析、计划、修改、验证、复盘”变成固定工作流。

Upgrade Conditions:

- 每次非简单任务都先要求 Codex 输出最小改动计划。
- 每次任务开始前定义成功标准。
- 每次结束后记录测试或手动验证。

## 6. Best Codex Usage Case

Project B 的新功能任务是本周最好案例。你让 Codex 先识别影响模块，再逐步实现，减少了一次性大改的风险。

Reusable Method:

```text
Please design the smallest first implementation step before coding. Include affected modules, success criteria, validation steps, and files that should remain untouched.
```

## 7. Most Important Improvement Case

Project A 的 bug fix 出现同一文件多轮反复修改，说明诊断阶段证据不足。下次应先要求 Codex 排列可能原因并说明验证方法。

Improved Prompt:

```text
Please perform root cause analysis first. Do not modify files yet. List possible causes, rank them by likelihood, identify evidence needed to confirm each cause, and recommend the smallest diagnostic step. Wait for my confirmation before editing.
```

## 8. Dangerous Usage Signals

| Signal | Evidence | Risk | Prevention |
|---|---|---|---|
| Missing AGENTS.md | Project B | Codex 缺少项目级规则 | 添加 AGENTS.md 工作规则 |
| Repeated changes to same file | Project A | 容易试错式 debug | 先做 RCA 再修改 |
| Weak validation record | Multiple tasks | 难以判断任务是否真正完成 | 每次结束要求 completion report |

## 9. AGENTS.md Health Check

| Requirement | Status | Suggested Fix |
|---|---|---|
| Project structure | partial | Add top-level module map |
| Setup commands | missing | Add install/run commands |
| Test commands | missing | Add smallest validation commands |
| Change control | missing | Add minimal-change rule |
| Do-not-touch rules | missing | Add protected files rule |

## 10. Recommended Opening Prompts

### Bug Fix

```text
Please investigate this bug first. Do not modify files immediately. Identify the likely root cause, relevant files, minimum safe fix, success criteria, and validation steps. Wait for my confirmation before editing.
```

### New Feature

```text
Please help me design this feature before coding. Summarize the goal, affected modules, implementation options, risks, smallest first step, success criteria, and validation steps. Do not edit files until I confirm the plan.
```

### Refactoring

```text
Please review this code for refactoring opportunities. Focus only on readability, maintainability, and reducing duplication. Do not change business logic, API behavior, database schema, or unrelated files.
```

## 11. Next Action Plan

Before using Codex next time: 先写出任务目标、边界、成功标准和不允许修改的范围。

During Codex execution: 要求 Codex 先诊断、再计划、最后修改；超过 5 个文件时暂停确认。

After Codex finishes: 要求 Codex 报告修改文件、原因、验证结果和剩余风险。

Practice Goal: 下周重点练习“Root Cause First + Minimal Change Plan”。

