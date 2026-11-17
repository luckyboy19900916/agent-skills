# Orchestrator Contracts

## Parent Orchestration Choice

```yaml
execution_mode: main_thread | single_sidecar | parallel_evidence | evidence_judgment_pipeline | independent_review | contrast
lifecycle: bounded | sustained | ultra_candidate
execution_loop: one_pass | iterative
contrast_mode: none | solution | expert_perspective
runtime_channel: main_thread | direct_inherit | relay | mixed | sustained
orchestration_choice:
  single_trajectory_loss:
  trajectory_strategy: none | strengthen_main | add_independent
  independent_value:
  execution_mode:
  delegated_slices: []
  selected_roles: []
  acceptance_strategy:
  reason:
  choice_status: selected | blocked
  fallback_reason:
handoff_status: not_requested | authorization_required | authorized
dispatch_status: not_selected | authorization_required | ready | relay_required | dispatched | complete | unsupported
```

The Skill never fills this contract from keywords or recommends Roles. `main_thread` may remain implicit. A delegated choice requires a concrete single-trajectory loss, `trajectory_strategy: add_independent`, a named independent value, bounded slices, an acceptance strategy, and a reason that expected benefit exceeds coordination cost.

`lifecycle` and `execution_loop` are orthogonal to `execution_mode`. Sustained or Ultra authorization does not imply any ordinary Agent mode, and ordinary Agent authorization does not authorize a handoff or Relay.

## Role Resolution

```yaml
role_id:
kind: execution | expert
description:
recommended_runtime:
  agent_type:
  model:
  reasoning_effort:
selected_runtime:
  agent_type:
  model:
  reasoning_effort:
runtime_overridden: true | false
runtime_reason:
write_authority: none | bounded
context_policy: compact_no_fork
prompt_path:
output_contract:
output_fields:
prompt_parts:
prompt:
```

Choose model capability from ambiguity and consequence, then effort from bounded difficulty. A higher effort does not repair an insufficient model class.

## Spawn Capability Record

```yaml
interface_id:
policy_mode: implicitAllowed | explicitRequestOnly
parameters:
  agent_type: { supported: true | false }
  model: { supported: true | false }
  reasoning_effort: { supported: true | false }
  fork_context: { supported: true | false }
  fork_turns:
    supported: true | false
    no_history_value: none
selected:
  agent_type:
  model:
  reasoning_effort:
context_mapping:
  field: fork_context | fork_turns
  value: false | none
adapter_status: ready | authorization_required | relay_required | unsupported
fallback_reason:
```

Only actual schema support permits a field. Zero-history isolation is mandatory. Accepted requested runtime and verified child runtime remain separate facts.

## Compact Context Packet

```yaml
role_id:
goal:
repository:
worktree:
revision_basis:
relevant_paths: []
confirmed_decisions: []
known_facts: []
open_questions: []
non_goals: []
write_authority: none | bounded
permissions: []
acceptance_criteria: []
validation: []
stop_conditions: []
output_contract:
output_fields: []
```

## Contrast Run

```yaml
schema_version: 1
run_id:
contrast_mode: solution | expert_perspective
brief_path:
positions:
  - position_id:
    role_id:
    prompt_lens:
    result_path:
status: positions_pending | positions_sealed | synthesis_ready | complete
conflicts_path:
decision_path:
```

Each position receives the same brief and cannot read peer output before sealing. Solution positions may reuse a Role with unique position ids. Expert perspective presets are experimental. The parent owns conflict extraction and final decision.

## Runtime Relay And Jobs

Relay registry schema v2 and Job protocol remain unchanged. Each Job contains `manifest.json`, `context.json`, `result.md`, `receipt.json`, and `evidence/`; states remain `created -> queued -> running -> complete|blocked|failed|expired`. Existing registries and Jobs are not rewritten by this release.

## Quality Gates

Safety, privacy, authorization, persistence, public API, architecture migration, psychology or medical promises, and release claims require complete evidence, direct critical-source recheck, alternatives, residual risk, and explicit parent acceptance. Evidence Roles cannot own the final conclusion.
