# Product

Status: CURRENT
Lifecycle: ACTIVE

## Repository Role

This repository is the source, release, installation, and lifecycle Owner for the agent Skills under `skills/`: `task-orchestrator`, `falsifiable-design-loop`, the automatic `design-translator`, `on-contradiction`, and `on-practice`, and the explicit-only workflow Skills `decision-flow`, `capability-delivery`, `ui-draft-pipeline`, `reference-video-to-threejs`, `screen-motion-qa`, `app-design-pipeline`, `game-release-playtest`, `sprite-animation-pipeline`, `tripo-3d-web-pipeline`, `game-art-2d-pipeline`, `game-audio-soundscape`, `game-feel-juice-opt`, `game-mechanics-balance-opt`, `web-game-perf-mobile-opt`, `atmospheric-micro-experience`, `interactive-picture-book`, `devin-test-machine`, `concept-to-print`, and `product-loop`. It owns their invocation boundaries, routing and role contracts, managed installation copies, uninstall/restore behavior, and the dated evidence behind the workflow Skills.

It is also the single place where these methods are improved. Product repositories (Sleep, Focus, Dot, ai-minigames) link to the Skills here and keep only their own product parameters and findings; they do not fork or rewrite a method. The long-term purpose is that the same methods carry from one product to many apps and games, so research on adapting them lives in `docs/research/`.

## User or Downstream Consumer

- Codex and Claude Code users who install and invoke these Skills.
- The Codex runtime that discovers installed Skill metadata and instructions.
- Maintainers who publish, validate, migrate, or remove managed Skill installations.
- Product repositories that link to these Skills as their working methods.

## Intended Outcome

A user can install the Skills and receive their declared behavior without losing authority over scope or delegation: explicit-only Skills run only when explicitly requested, while design feedback can invoke design-translator automatically and task orchestration may perform its lightweight implicit ignition but delegates only when platform policy and user authorization permit it and the independent work is worth its coordination cost.

For product development, the team can follow the user's goal through the current design, implementation and observed outcome, even across delegation. When the intended behavior needs to change, its authorized owner updates the governing design first. A correction that restores the existing design needs no specification churn. If a faithful implementation fails in use, reconsider the design assumption against the original goal. Reuse existing sources, roles and approvals.

## Scope / Non-Goals

This repository owns:

- canonical Skill instructions, references, role/output contracts, and supporting scripts;
- explicit and implicit invocation boundaries;
- managed-copy consistency between source and installation;
- atomic install, check, adoption, uninstall, backup, and restore semantics;
- evaluation fixtures that make routing and lifecycle claims inspectable;
- short evidence for each workflow Skill in `skills/<name>/references/evidence.md`, and the full dated records and research agenda in `docs/research/`.

It does not own the Codex or Claude Code platforms, models, account permissions, user repositories, product findings discovered while running a workflow, or delegated work products. A Skill may narrow authority but cannot expand the user's request, platform permissions, write scope, or permission to create agents. Repository checks and evaluations do not by themselves prove that the Skills improve every real task.

## Ownership and Dependencies

- This repository is the only source and release Owner for every Skill under `skills/`.
- Installed copies are managed derivatives, not an independent source of truth; their content must match the owned source version and installation manifest.
- `capability-delivery` is the self-contained development workflow from prioritization through research, design, implementation, review and actual use to the next decision. `decision-flow` can be used separately for communication and research uptake. Both require explicit invocation and confer no authority to contact others, delegate, change scope, or approve work.
- `falsifiable-design-loop`, `ui-draft-pipeline`, `reference-video-to-threejs`, `screen-motion-qa`, `app-design-pipeline`, `game-release-playtest`, `sprite-animation-pipeline`, `tripo-3d-web-pipeline`, `game-art-2d-pipeline`, `game-audio-soundscape`, `game-feel-juice-opt`, `game-mechanics-balance-opt`, `web-game-perf-mobile-opt`, `atmospheric-micro-experience`, `interactive-picture-book`, `devin-test-machine`, `concept-to-print`, and `product-loop` are explicit-only and must not activate from topic similarity.
- `task-orchestrator` may activate implicitly under its declared ignition rule, but repository size, complexity, or cheaper workers never authorizes delegation.
- The Codex runtime owns actual tool availability and platform authorization; the Skill must report unsupported capabilities honestly.

- `on-practice` may activate when asked to apply 《实践论》, revise a working explanation against observed outcomes, or check whether a success transfers to new conditions. It preserves read-only requests and grants no additional authority. Literary queries and routine mechanical edits are outside this trigger.
- `on-contradiction` may activate for requests to analyze principal contradictions and their development or for ongoing observation already assigned this method. It grants no action authority. Ordinary status checks and consistency checks are outside this trigger.
- `design-translator` automatically interprets informal design feedback in context. It grants no execution or delegation authority. Exclude unrelated status checks, debugging, and literal translation.

## Authority

1. This `PRODUCT.md` defines the repository outcome, ownership, and hard boundaries.
2. Each `skills/<name>/SKILL.md` defines that Skill's current user-visible behavior.
3. Their linked references and schemas define detailed routing, role, evidence, and lifecycle contracts.
4. Installer and lifecycle scripts define current managed-copy behavior.
5. Tests, live evaluations, reports, and hashes are evidence only; they do not expand authority or prove universal quality.

## One Observable Acceptance

A user can install the Skills, invoke each only through its declared boundary, observe that any delegation remains within user and platform authorization, verify that managed installed copies match the owned source, and uninstall or restore them without changing unrelated personal files.
