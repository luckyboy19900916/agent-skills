# Advanced Execution Patterns

Read only the section required by the parent's selected mode or lifecycle.

## Evidence To Judgment Pipeline

Use `evidence_judgment_pipeline` when acquisition and judgment need different contexts or runtime capability. Evidence workers return verified facts, paths, conflicts, gaps, and unknowns. The judgment worker receives artifact paths, directly rechecks conclusion-bearing sources, considers alternatives, and reports residual risk. Never let a low-cost model read everything while a high model only endorses its summary.

Represent dependencies explicitly. One or two evidence workers may run concurrently; the judgment worker starts only after required artifacts pass their contracts. The parent validates the final judgment.

## Contrast

Use `contrast` only when two positions can share one brief and one acceptance standard.

- `solution`: compare genuinely different implementation or migration paths. Positions may use the same Role but require unique `position_id` values. Each returns assumptions, implementation shape, advantages, failure modes, migration cost, and validation.
- `expert_perspective`: compare non-substitutable success criteria. Published presets provide evidence-constrained lenses. This remains experimental until repeated evaluation shows value over one strong Agent explicitly listing tradeoffs.

Initial positions are mutually hidden and hash-sealed. The parent extracts real conflicts, requests at most one bounded rebuttal, and owns the final decision. Default to two positions; three require explicit authorization. Named-person imitation, invented quotations, and credential claims are forbidden.

For security, privacy, authorization, persistence, public API, architecture migration, psychology or medical promises, and release claims, require complete evidence, direct source recheck, alternatives, residual risk, and explicit parent acceptance.

## Runtime Relay

A Relay is a runtime adapter, not a Role or execution mode. Manage it with `scripts/relay_manager.py` under `~/.codex/task-orchestrator/`. The pool key remains `project_id + environment + workspace_root + model + thinking`. Creating the first Relay for a key is a new top-level task and requires explicit authorization; a healthy previously authorized Relay may be reused.

Relay Jobs retain their existing manifest, context, result, receipt, evidence, locking, lease, hash, runtime verification, retention, and retirement contracts. The lightweight ignition change does not migrate or rewrite existing Relay state.

## Sustained Or Ultra Handoff

`lifecycle: sustained|ultra_candidate` only records that bounded ordinary execution may be insufficient. Use `create_thread` only after explicit authorization for a new, separate, or background task. Before creation, show goal, runtime, project, environment, compact context strategy, ownership transfer, and validation contract. For authorized Ultra, omit model unless the user specified it and set `thinking: ultra`. Without authorization, remain in the current task.
