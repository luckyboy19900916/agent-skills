# Agent Skills

Skills shared by Codex and Claude Code. Every Skill is a folder under `skills/` with a `SKILL.md`; the installer currently installs them into Codex (`~/.codex/skills`).

| Skill | Invocation | What it does |
| --- | --- | --- |
| [task-orchestrator](skills/task-orchestrator/SKILL.md) | implicit, lightweight | Decides whether work stays in the main thread or is delegated, and with which role and runtime |
| [falsifiable-design-loop](skills/falsifiable-design-loop/SKILL.md) | explicit only | Turns subjective design or tuning claims into falsifiable, replayable acceptance |
| [screen-motion-qa](skills/screen-motion-qa/SKILL.md) | explicit only | Reviews app screens and transitions against the source design and the product's aesthetic rules |
| [game-release-playtest](skills/game-release-playtest/SKILL.md) | explicit only | Has an independent agent play a browser game build like a player before release |
| [concept-to-print](skills/concept-to-print/SKILL.md) | explicit only | Takes an approved concept image to a gated, printable 3D model and drawings |

## Layout

```text
skills/<name>/               one Skill: SKILL.md, agents/openai.yaml, references/, scripts/
docs/orchestrator-design/    design notes for task-orchestrator
docs/workflow-verification/  dated evidence behind the workflow Skills
scripts/                     install, validate and evaluation tools
tests/                       unit tests and evaluation fixtures
archive/                     superseded material kept for reference only
```

The three workflow Skills come from measured trials on our own products; see [2026-11-17 verification](docs/workflow-verification/2026-11-17.md). Product findings from those trials belong to each product repository, not here.

The installation manifest keeps its historical file name, `~/.codex/skill-installations/codex-skills.json`, so existing installations stay managed after the repository rename.

## Falsifiable Design Loop

`falsifiable-design-loop` turns subjective design, tuning, agent behavior, LLM quality, product interaction, game balance, and cross-module acceptance into hypotheses, neutral counterexamples, implementation, replay, and evidence-bounded conclusions.

It is explicit-only. Invoke `$falsifiable-design-loop` or explicitly ask to use the falsifiable design loop. Topic similarity alone does not activate it, and its metadata sets `allow_implicit_invocation: false`.

## Task Orchestrator

`task-orchestrator` is a default lightweight ignition Skill. Before expensive work it identifies the concrete loss from a single parent trajectory, decides whether to strengthen that trajectory or add an independent one, and delegates only when the independent loop owns a clear artifact that is cheaper to verify. The main conversation owns every choice and final acceptance.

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

## Install

Keep `[agents] max_depth = 1` in `~/.codex/config.toml` when overriding the platform default, then run:

```bash
python3 scripts/install.py
python3 scripts/install.py --check
```

The installer preflights configuration and ownership before writing, refuses to replace unmanaged same-name Skills, manages both Skills atomically, preserves unrelated personal files, and supports Python 3.9+ offline. Use `--adopt-existing` only when intentionally moving a hand-installed Skill under repository management; the previous directory is retained under `~/.codex/skill-installations/backups/adopted-*`.

## Uninstall And Restore

```bash
python3 scripts/install.py --uninstall
python3 scripts/install.py --check-uninstalled
python3 scripts/install.py --restore
```

Uninstall verifies managed hashes, creates a backup under `~/.codex/skill-installations/backups/`, and removes only manifest-owned files.

## Validate

```bash
python3 scripts/validate_repository.py
python3 -m unittest discover -s tests -p 'test_*.py'
python3 scripts/live_eval.py
python3 scripts/live_dispatch_eval.py
python3 scripts/quality_eval.py
```

All eval commands default to dry-run. `live_eval.py --live` validates parent-authored choices without tool calls. `live_dispatch_eval.py --live` authorizes ordinary read-only agents in disposable fixtures and verifies actual spawn/completion events; it never creates top-level tasks. `quality_eval.py --score RUN_ROOT` compares no-Skill, ignition-main, and ignition-Subagent result bundles without claiming that a single smoke run proves quality superiority.
