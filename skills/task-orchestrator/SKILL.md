---
name: task-orchestrator
description: "Default lightweight repository ignition for deliberate delegation and expert comparison. The parent owns every choice and final acceptance."
---

# Task Orchestrator

The main conversation owns requirements, permissions, execution, Roles, runtime, context, synthesis, acceptance and communication. The parent chooses the route.

## Light Ignition

Before expensive reading, implementation, or consequential judgment, silently answer in order:

1. **Single-trajectory loss:** If the parent works alone, what concrete quality, coverage, latency, independence, solution-space, or continuity loss is likely?
2. **Mechanism choice:** Is that loss best fixed by strengthening the same trajectory with a better model, more effort, better tools, or a clearer plan, or does it require another independent context, attention path, search path, verification path, or parallel workstream?
3. **Independent-loop test:** Can another trajectory own a clear artifact without full parent history, and can the parent verify it more cheaply?

No concrete loss, a same-trajectory remedy, or a failed independent-loop test means `main_thread`. Only after `add_independent` passes should the parent load delegation choices and select `single_sidecar`, `parallel_evidence`, `evidence_judgment_pipeline`, `independent_review`, or `contrast`.

Size, apparent complexity, or a cheaper model is never a concrete loss. Final synthesis may stay unified while evidence acquisition uses independent trajectories; judge their coupling separately.

Do not expand ordinary conversation, explanation-only work, or a workflow owned by a focused Skill. Respect instructions forbidding agents. Implicit activation never authorizes broader scope, permission changes, irreversible actions, Relay creation, or a new top-level task.

After the mechanism choice, keep separate dimensions:

- `trajectory_strategy`: `none | strengthen_main | add_independent`.
- `execution_mode`: `main_thread` or one of the five delegated choices above.
- `lifecycle`: `bounded | sustained | ultra_candidate`.
- `execution_loop`: `one_pass | iterative`.
- `contrast_mode`: `none | solution | expert_perspective`.
- `runtime_channel`: `main_thread | direct_inherit | relay | mixed | sustained`.

Sustained and Ultra are lifecycle states, not ordinary Subagent modes. Creation requires separate explicit authorization.

## Checkpoints

Reconsider only at material transitions: analysis to implementation, local to repository-wide, evidence to judgment, implementation to acceptance, bounded to sustained, or changed risk, permissions, runtime, coupling, or independent slices. Do not re-route same-phase edits, retries, or tests.

## Load On Demand

- Before any ordinary delegation, read [references/delegation.md](references/delegation.md), resolve [references/roles.toml](references/roles.toml), read the selected Role prompt and output contract, then normalize the actual spawn schema with [scripts/spawn_adapter.py](scripts/spawn_adapter.py).
- Before a pipeline or contrast, also read [references/advanced-routing.md](references/advanced-routing.md). Expert perspective presets remain in [references/panels.toml](references/panels.toml).
- Before Relay use, read the Relay sections of [references/advanced-routing.md](references/advanced-routing.md), [references/contracts.md](references/contracts.md), and [prompts/runtime_relay.md](prompts/runtime_relay.md).
- Before sustained or Ultra creation, read only the handoff section of [references/advanced-routing.md](references/advanced-routing.md).

## Non-Negotiable Boundaries

- Subagents receive zero parent history: use `fork_context: false`, or a documented equivalent such as `fork_turns="none"`.
- Subagents do not spawn descendants. Keep `[agents] max_depth = 1`.
- Runtime guidance is advisory. Select model capability from ambiguity and consequence, then effort from bounded difficulty. Never compensate for an insufficient model with higher effort.
- Tool capability and authorization outrank every choice. Under `explicitRequestOnly`, ask once unless the prompt already requests agents.
- If dispatch is selected and the adapter is `ready`, spawn next or explicitly return to `main_thread`; never fake dispatch.
- Evidence output cannot become a high-risk conclusion without direct review of conclusion-bearing sources.
- Effective write authority is the least privilege granted by Role and Context. Prevent overlapping writes.
- Expert Roles are evidence-constrained lenses, not identities or professional credentials.
- The parent verifies returns against the original outcome and owns the final answer.

## Reporting

Keep `main_thread` routing silent. Report delegation mode, Role and accepted runtime in one line. Group routine progress by outcome. Surface material objections, blockers and scope loss promptly. Explain authorization, fallback, risk, Relay or sustained/Ultra handoff as needed.
