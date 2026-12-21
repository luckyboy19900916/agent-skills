# Ordinary Delegation

Read this file only after the parent has chosen a non-main execution mode.

## Parent Choice

The Skill does not discover or recommend a route. After lightweight orientation, the parent records only what is useful:

```yaml
orchestration_choice:
  single_trajectory_loss:
  trajectory_strategy: add_independent
  independent_value:
  execution_mode:
  delegated_slices: []
  acceptance_strategy:
  reason:
```

The parent may keep `main_thread` silently. A delegated choice is valid only after identifying a concrete single-trajectory loss, selecting `add_independent` over `strengthen_main`, and naming the value supplied by the independent trajectory. Each slice must be independent from the parent's immediate critical path, compactly representable, permission-bounded, and economically verifiable. Return to the main thread whenever expected benefit disappears.

## Execution Modes

- `single_sidecar`: exactly one bounded slice and one Agent.
- `parallel_evidence`: two independent evidence slices by default; a third requires a real third evidence question. Evidence workers report sources, facts, conflicts, and unknowns, not final judgment.
- `evidence_judgment_pipeline`: one or two evidence slices, then one judgment slice. The judgment worker reads artifacts and directly rechecks conclusion-bearing sources.
- `independent_review`: exactly one reviewer. For artifact review send the objective, evidence, candidate and acceptance criteria. For a blind assessment of the problem, withhold the proposed solution and verdict until the reviewer records a first judgment. Disclose prior exposure. Keep binding constraints in both cases.
- `contrast`: two sealed positions by default. Use `solution` for alternative implementation paths and `expert_perspective` for competing success criteria. Three positions require explicit authorization.

An iterative implement-test-fix loop is `execution_loop: iterative`, not another Agent mode. `lifecycle: sustained|ultra_candidate` does not authorize a new task.

## Role And Runtime Selection

Resolve [roles.toml](roles.toml) and [output-contracts.toml](output-contracts.toml), preferably with:

```bash
python3 scripts/resolve_role.py --list
python3 scripts/resolve_role.py ROLE_ID
```

Choose the Role only after defining a slice. Role recommendations are capability reminders, not pins:

1. Determine the minimum model class from ambiguity, consequence, and verification difficulty.
2. Choose effort from the amount of bounded search, checking, and revision required.
3. Do not replace a required frontier judgment with a weaker model at higher effort.
4. Inspect the actual `spawn_agent` schema and authorization mode; never infer support from an interface version label.
5. Prefer intentional inheritance. Use Relay only when a material runtime difference changes quality, throughput, or reusable value.

Normalize capabilities with `scripts/spawn_adapter.py`. Use `fork_context=false` when supported; current MultiAgent v2 documents `fork_turns="none"` as zero history. Unsupported context isolation stops delegation. Under `explicitRequestOnly`, an explicit request for agents or expert comparison authorizes ordinary spawn, not Relay, top-level tasks, or Ultra.

After a valid choice and adapter `ready`, the next task action is the real spawn. Track each returned Agent id, collect and validate its result, and close it when supported. Wait only where the result is a dependency. Never substitute parent work for a claimed child result.

## Compact Context Packet

Send only:

```text
role_id
goal
repository
worktree
revision_basis
relevant_paths
confirmed_decisions
known_facts
open_questions
non_goals
write_authority
permissions
acceptance_criteria
validation
stop_conditions
output_contract
output_fields
```

For product work, connect `goal` to the whole capability. Point `relevant_paths` and `revision_basis` to the governing passage and code actually available to the worker. Put settled behavior in `confirmed_decisions` and proposals in `open_questions`. Derive `acceptance_criteria` from what the user can do, including choices a shared change must preserve.

If the passages together leave the intended behavior undecided, commission only the comparison or design proposal for that part. The authorized owner resolves and updates the source before dependent implementation. Hand off the revised text, even if the old checkout has the same branch name. A fix that restores settled behavior can proceed directly.

Prefer artifact paths over pasted sources. Target 3,000 input tokens and treat 8,000 as a hard maximum. Split by decision question, not directory. Never attach full parent history.

Convert the selection only to fields exposed by the current schema. Do not pass `role_id` as an agent type or claim a model/effort field the tool did not accept. Default to one Agent, at most two concurrent writers with disjoint scopes, and parent verification within existing sign-off rights.

## Receiving work

Use the requested return contract. Keep ordinary results together by outcome. Revisit them before the affected decision, sooner if a change in scope makes them material. For receipt-only channels, open the result before relying on it. Check for serious dissent even when the overall verdict is positive. Respect disclosure limits and use only authorized channels.

The delegator compares the return with the original purpose and the cited design. Check what behavior the change introduces, whether the design supports it, and what actual use revealed. If a design decision changed, verify the text led the implementation. Mark missing evidence unknown. State what would reopen a deferred finding. A new finding can overturn the question itself. If successive attempts mainly repair their predecessors, count them across renames and reassess the approach before another retry.
