# Task Orchestrator

维护者说明：这个 skill 的运行方式、角色与上下文策略，以及下一代设计文档。用户可见的行为以 [SKILL.md](../../skills/task-orchestrator/SKILL.md) 为准；评测脚本和用例在 [tests/task-orchestrator](../../tests/task-orchestrator/)。

## Overview

`task-orchestrator` is a default lightweight ignition Skill. Before expensive work it identifies the concrete loss from a single parent trajectory, decides whether to strengthen that trajectory or add an independent one, and delegates only when the independent loop owns a clear artifact that is cheaper to verify. The parent owns the delegation decision and checks the result. Technical choices within the assigned scope stay with the implementer. The project retains its existing sign-off authority.

```text
execution/mode
  -> main_thread
  -> single_sidecar
  -> parallel_evidence
  -> evidence_judgment_pipeline
  -> independent_review
  -> contrast

orthogonal/state
  -> lifecycle: bounded | sustained | ultra_candidate
  -> execution_loop: one_pass | iterative
  -> contrast_mode: none | solution | expert_perspective

runtime/channel
  -> direct_inherit
  -> relay
  -> mixed

role registry
  -> native agent_type
  -> recommended model and reasoning_effort
  -> authority and context policy
  -> prompt template and output contract

prompt templates
  -> execution roles
  -> independent expert perspectives
```

The Skill may activate implicitly for repository execution tasks. Its ignition is silent and stays in `main_thread` unless the parent consciously selects delegation. It does not expand ordinary conversation, explanation-only questions, or workflows already owned by a focused Skill.

Skill loading, parent choice, platform authorization, accepted spawn, and parent validation are separate facts. The Skill never derives a route or Role from keywords. A delegated choice is eligible only when work is independently sliceable, results are economical to verify, and expected benefit exceeds splitting, coordination, and acceptance cost.

The implicit entrypoint contains only one neutral ignition question, the six execution modes, on-demand references, hard boundaries, and reporting. Role, Relay, Contrast, Pipeline, and Ultra details load only after the parent selects them. Validation enforces a 650-word and 5,000-character entrypoint budget.

Repository size, apparent complexity, or a cheaper worker model never triggers delegation. Large repositories may use parallel evidence or a pipeline only after the parent identifies independent decision questions. Evidence workers return sources, facts, conflicts, and unknowns; critical judgment directly rechecks conclusion-bearing sources.

Material phase transitions may trigger another silent ignition check: analysis to implementation, evidence to judgment, implementation to acceptance, scope expansion, changed runtime needs, or a newly independent slice. Ordinary edits, retries, and tests do not.

Implicit activation does not authorize ordinary Agents when the platform requires explicit permission, broader scope, permission changes, irreversible actions, Relay creation, or a sustained/Ultra task.

It also does not authorize creating a runtime relay. A previously authorized, registered relay may be reused silently when its project, environment, workspace, model, and reasoning depth all match.

## Runtime Policy

Role runtimes are recommendations, not pins. Before a fresh ordinary spawn, the main conversation inspects the actual bound `spawn_agent` schema and authorization policy, then consciously keeps or overrides the Role's `agent_type`, model, and `reasoning_effort` based on ambiguity, consequence, speed, quality, and ease of verification. Interface names such as v1 or v2 are not capability evidence.

The runtime capability gate distinguishes four states: `applied`, `inherited`, `unsupported`, and `verified`. A model or effort is applied only when the current tool schema exposes the field and accepts the request; it is verified only from trusted child runtime metadata. Current v1-style schemas use `fork_context=false`; MultiAgent v2 documents `fork_turns="none"` for zero history. Another value is allowed only when its schema explicitly guarantees the same meaning. Existing tasks can cache older tool schemas, so capability revalidation after an update must use a fresh task.

When platform metadata says `explicitRequestOnly`, the Router cannot convert implicit Skill activation into ordinary-agent authorization. A prompt that explicitly requests agents, multi-agent work, or expert Roles supplies that ordinary authorization. Otherwise a high-value candidate produces one concise authorization question before expensive scanning, then falls back honestly to the main thread if authorization is absent.

When a v2 spawn interface exposes inheritance but not model or effort overrides, the Orchestrator can route through a reusable independent runtime relay. The relay is created once with the selected model and depth, then creates one ordinary agent per request; that agent inherits the relay runtime. This restores runtime choice without pretending the v2 call accepted unavailable fields.

Relay business context is file-backed under `~/.codex/task-orchestrator/jobs/`. The relay receives only absolute paths and a request id, while detailed output is written to `result.md`. Relays rotate after 20 jobs, 40,000 estimated observable tokens, compaction, context leakage, runtime/schema drift, or environment changes. Codex does not expose exact context occupancy or partial history deletion, so estimates and physical thread rotation are deliberate boundaries.

The defaults follow OpenAI's GPT-5.6 positioning:

- Luna for high-throughput, low-ambiguity extraction and consolidation;
- Terra for everyday exploration, implementation, and bounded analysis;
- Sol for high-ambiguity, high-consequence judgment;
- Ultra only for an explicitly authorized separate sustained task, not an ordinary subagent effort.

References: [GPT-5.6 overview](https://openai.com/index/gpt-5-6/), [Sol](https://developers.openai.com/api/docs/models/gpt-5.6-sol), [Terra](https://developers.openai.com/api/docs/models/gpt-5.6-terra), and [Luna](https://developers.openai.com/api/docs/models/gpt-5.6-luna).

## Roles

The machine-readable catalog lives at `skills/task-orchestrator/references/roles.toml`. `skills/task-orchestrator/scripts/resolve_role.py` combines one catalog entry with its prompt and optional runtime overrides.

Execution Roles cover evidence extraction, summarization, code exploration, bounded implementation, test-log analysis, and root-cause debugging. Expert Roles include independent reviewer, security reviewer, performance analyst, researcher, product visionary, principal system architect, senior psychologist, experience architect, creative director, design auditor, critical thinker, scientist, social thinker, game director, and world architect.

Every Role resolves to ordered output fields from `skills/task-orchestrator/references/output-contracts.toml`, so the parent can validate returned evidence without inferring what a contract name means.

Expert Roles are prompt-based perspectives, not claims of identity, credentials, or native Agent types. They run as ordinary read-only subagents unless the user separately authorizes a sustained top-level task.

```bash
python3 skills/task-orchestrator/scripts/resolve_role.py --list
python3 skills/task-orchestrator/scripts/resolve_role.py code_explorer --without-prompt
python3 skills/task-orchestrator/scripts/resolve_role.py code_explorer \
  --model gpt-5.6-sol --reasoning-effort high \
  --runtime-reason "high-consequence cross-module trace"
```

Relay state can be inspected without opening its business context:

```bash
python3 skills/task-orchestrator/scripts/relay_manager.py list
python3 skills/task-orchestrator/scripts/relay_manager.py inspect-job REQUEST_ID
```

Relay Job v3 binds the parent's selected runtime to the matching relay and verifies the child runtime before completion. Job claim is atomic across the registry and manifest, Context authority can only narrow the Role's write authority, and reordered but otherwise exact JSON receipts are accepted.

Expert perspective presets live in `skills/task-orchestrator/references/panels.toml`. New comparison runs use `contrast_manager.py`: `solution` compares implementation paths and may reuse one Role, while experimental `expert_perspective` compares non-substitutable success criteria. Positions are hidden and sealed before the parent resolves conflicts.

## Context Policy

Every ordinary Role uses `fork_context: false`. The parent sends a compact packet with the goal, relevant paths, confirmed decisions, known facts, open questions, non-goals, authority, acceptance criteria, validation, and output contract.

- target: at most 3,000 input tokens;
- hard packet maximum: 8,000 input tokens;
- prefer file and artifact paths over pasted source or logs;
- no full parent history and no unsupported partial-history fields;
- `[agents] max_depth = 1`; at most three read-only evidence Roles, and at most two writers with disjoint scopes.

## 下一代设计文档

本目录描述一个面向未来的 Task Orchestrator 设计。它从目标和使用效果出发，不以当前实现、文件结构或兼容负担为前提。

### 文档地图

- [01-purpose.md](01-purpose.md)：为什么需要编排器，以及它不应做什么。
- [02-routes.md](02-routes.md)：可选路线、适用问题、Agent 数量、模型与推理深度。
- [03-ignition-and-choice.md](03-ignition-and-choice.md)：Skill 如何“点火”，主对话如何自主选择。
- [04-context-and-roles.md](04-context-and-roles.md)：Role、提示词、上下文包与结果契约。
- [05-validation.md](05-validation.md)：如何证明设计提高了答案质量，而不只是增加复杂度。
- [06-subagent-research.md](06-subagent-research.md)：Subagent 的第一性原理、对照案例与工程结论。

### 一句话定义

Task Orchestrator 是主对话的编排思考框架：它先识别单一工作轨迹的具体损失，再判断应增强主线程还是增加独立轨迹；只有独立轨迹能形成可验收闭环时，才按需展示 Subagent 模式。主对话承担最终判断、权限控制、整合与验收。

### 设计状态

当前阶段仅形成设计基线，不承诺实现方式。下一阶段应先用代表性任务验证路线的真实收益，再设计最小协议和代码。
