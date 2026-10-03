---
name: falsifiable-design-loop
description: "Explicit-only falsifiable design workflow for subjective behavior, tuning, LLM quality, product interaction, game balance, or cross-module capability acceptance. Use only when the user invokes $falsifiable-design-loop or explicitly asks to use the falsifiable design loop; do not activate implicitly."
---

# Falsifiable Design Loop

## Activation

Use this Skill only when the user explicitly invokes `$falsifiable-design-loop` or explicitly asks for the falsifiable design loop. Do not activate it from topic similarity alone. Without explicit invocation, answer normally or let the applicable focused Skill own the workflow.

## Overview

Turn "this seems reasonable" into a design loop that can be challenged, implemented, replayed, and accepted or rejected with evidence.

Treat tests as a baseline. Do not claim that behavior is reasonable, human-like, balanced, or production-ready unless the answer names evidence proving that specific claim.

## Fit Check

After explicit invocation, use the loop for:

- Subjective behavior claims: natural, reasonable, balanced, expressive, careful, safe, useful, or high quality.
- Parameter or policy tuning: thresholds, multipliers, weights, cooldowns, decay, rewards, costs, gates, or ranking.
- Cross-module capability acceptance where one module emits evidence and another must consume it.
- Agent, game, product, or LLM behavior where tests prove the chain but not quality.
- Reviews that must distinguish proven, inferred, and unproven claims.

Do not force the full loop onto deterministic syntax fixes, formatting, or direct factual questions even when explicitly invoked; report that the workflow adds no material value.

## Core Loop

```text
明确问题和接受标准
  -> 生成假设
  -> 多视角评估
  -> 中立反证
  -> 吸收反馈并修改设计
  -> 工程落地
  -> 固定场景回放
  -> 行为复评
  -> 固化文档、trace、测试和风险结论
```

Keep user-facing summaries concrete: say what changes, where, what evidence is needed, and what remains outside scope.

## Step Guide

1. Define the problem and acceptance standard. Name the behavior, owning package or layer, public proof, and non-goals.
2. Write target scenarios and expected observable behavior in plain language, not only numeric directions.
3. Generate hypotheses, not final answers. Use ranges, bounds, cooldowns, decay, guardrails, and known risks.
4. Review through domain-matched lenses. For agent tuning consider engineering, psychology or behavior, social/common sense, sandbox or game balance, data/statistics, and a neutral reviewer. For product work use user and workflow expertise.
5. Hunt neutral counterexamples: overpowered actions, unrealistic behavior, bypassed constraints, missing trace, owner violations, repeated-use exploits, and tests that pass while capability is absent.
6. Absorb each valid concern as a design change, guardrail, or explicit not-adopted note with scope reason.
7. Land the engineering change across policy, executor/writeback, public export, trace, documentation, tests, and replay summary while preserving ownership boundaries.
8. Validate with unit and regression tests, one-variable counterfactuals, fixed replay, and long or repeated replay for dominance and drift.
9. Conclude with what changed, why it is reasonable, what proves the execution chain, what proves behavior, and what remains open.

## Evidence Rules

Separate facts, plans, and judgments.

- `已确认`: code, tests, replay, live run, or a named artifact proves the claim.
- `推断`: evidence supports the conclusion but it has not been directly tested.
- `还没证明`: behavior quality, live-provider quality, downstream consumption, or long-run balance lacks evidence.
- `下一步验证`: the smallest follow-up that closes the gap.

Never use a passed unit test alone to claim behavior is natural, balanced, emotionally plausible, or user-validated. State exactly what each test proves and does not prove.

## Output Shape

For design or tuning work:

```text
结论
已确认
推断
还没证明
建议提炼/修改
验证入口
风险和边界
```

For implementation, add concrete paths, code targets, trace fields, tests, and replay cases. For reviews, lead with blocking risks and missing evidence.

## Anti-Patterns

- Change a global parameter to make one scenario look good.
- Treat field existence as downstream consumption.
- Treat a provider call as LLM quality acceptance.
- Treat a recoverable suggestion as a currently available action.
- Update policy without updating golden tables, trace, replay, or defining docs.
- Ask only engineering reviewers when the claim concerns behavior quality.
- Record neutral-review feedback without changing design, constraints, or scope.
