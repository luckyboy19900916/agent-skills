# Product

Status: CURRENT
Lifecycle: ACTIVE

## Repository Role

This repository is the source, release, installation, and lifecycle Owner for all **26** agent Skills under `skills/`, organized by **6 distinct roles**:

- **A · 判断与决策（5）**: `on-contradiction`, `on-practice`, `design-translator`, `task-orchestrator`, `decision-flow` (advisory judgment, translation, or routing only; no ownership of multi-stage progression).
- **B · 生命周期工作流（5）**: `capability-delivery`, `product-loop`, `falsifiable-design-loop`, `game-polish-pipeline`, `app-polish-pipeline` (the only multi-stage lifecycle workflows defining entry, continuation, rollback, and exit rules).
- **C · 专项工艺（11）**: game craft (`game-art-2d-pipeline`, `sprite-animation-pipeline`, `tripo-3d-web-pipeline`, `game-audio-soundscape`, `game-feel-juice-opt`, `game-mechanics-balance-opt`, `web-game-perf-mobile-opt`), App/UI craft (`ui-draft-pipeline`, `app-design-pipeline`), and cross-domain craft (`reference-video-to-threejs`, `concept-to-print`).
- **D · 品类配方（2）**: `atmospheric-micro-experience`, `interactive-picture-book` (complete product recipes binding audience, rules, and interaction grammar).
- **E · 独立验收（2）**: `screen-motion-qa`, `game-release-playtest` (independent evaluation/QA without authoring fixes).
- **F · 执行设施（1）**: `devin-test-machine` (execution/test infrastructure independent of product quality standards).

It owns their invocation boundaries, role/profile packaging, routing and role contracts, managed installation copies, uninstall/restore behavior, and the dated evidence behind each Skill.

It is also the single place where these methods are improved. Product repositories (Sleep, Focus, Dot, ai-minigames) link to the Skills here and keep only their own product parameters and findings; they do not fork or rewrite a method. The long-term purpose is that the same methods carry from one product to many apps and games, so research on adapting them lives in `docs/research/`.

## User or Downstream Consumer

- Codex, Claude Code, and Antigravity users who install and invoke these Skills (full or via `--profile` / `--with` / `--target-dir`).
- Agent runtimes that discover installed Skill metadata and instructions.
- Maintainers who publish, validate, migrate, or remove managed Skill installations.
- Product repositories that link to these Skills as their working methods.

## Intended Outcome

A user can install the Skills (all 26 or a focused profile without unrelated-genre noise) and receive their declared behavior without losing authority over scope or delegation: explicit-only Skills run only when explicitly requested, while design feedback can invoke `design-translator` automatically and `task-orchestrator` may perform its lightweight implicit ignition but delegates only when platform policy and user authorization permit it and the independent work is worth its coordination cost.

For product development, the team can follow the user's goal through the current design, implementation and observed outcome, even across delegation. When the intended behavior needs to change, its authorized owner updates the governing design first. A correction that restores the existing design needs no specification churn. If a faithful implementation fails in use, reconsider the design assumption against the original goal. Reuse existing sources, roles and approvals.

## Scope / Non-Goals

This repository owns:

- canonical Skill instructions, references, role/output contracts, and supporting scripts;
- explicit and implicit invocation boundaries across all 26 Skills;
- the 6-role taxonomy and declarative profile/package installation sets (`scripts/install.py`);
- managed-copy consistency between source and installation (both Codex home and custom `--target-dir` targets);
- atomic install, check, adoption, uninstall, backup, and restore semantics;
- evaluation fixtures that make routing and lifecycle claims inspectable;
- short evidence for each workflow/craft Skill in `skills/<name>/references/evidence.md`, and the full dated records and research agenda in `docs/research/`.

It does not own the Codex, Claude Code, or Antigravity platforms, models, account permissions, user repositories, product findings discovered while running a workflow, or delegated work products. A Skill may narrow authority but cannot expand the user's request, platform permissions, write scope, or permission to create agents. Repository checks and evaluations do not by themselves prove that the Skills improve every real task.

## Ownership and Dependencies

- This repository is the only source and release Owner for every Skill under `skills/`.
- Installed copies are managed derivatives, not an independent source of truth; their content must match the owned source version and that target's installation manifest.
- `capability-delivery` is the self-contained development workflow from prioritization through research, design, implementation, review and actual use to the next decision. `decision-flow` can be used separately for communication and research uptake. Both require explicit invocation and confer no authority to contact others, delegate, change scope, or approve work.
- **Explicit-only Skills (22)** — must not activate from topic similarity alone:
  - Advisory (1): `decision-flow`.
  - Lifecycle workflows (5): `capability-delivery`, `product-loop`, `falsifiable-design-loop`, `game-polish-pipeline`, `app-polish-pipeline`.
  - Specialized craft (11): `game-art-2d-pipeline`, `sprite-animation-pipeline`, `tripo-3d-web-pipeline`, `game-audio-soundscape`, `game-feel-juice-opt`, `game-mechanics-balance-opt`, `web-game-perf-mobile-opt`, `ui-draft-pipeline`, `app-design-pipeline`, `reference-video-to-threejs`, `concept-to-print`.
  - Genre recipes (2): `atmospheric-micro-experience`, `interactive-picture-book`.
  - Independent QA (2): `screen-motion-qa`, `game-release-playtest`.
  - Execution infrastructure (1): `devin-test-machine`.
- **Automatic / implicit Skills (4)**:
  - `task-orchestrator` may activate implicitly under its declared ignition rule, but repository size, complexity, or cheaper workers never authorizes delegation.
  - `on-practice` may activate when asked to apply 《实践论》, revise a working explanation against observed outcomes, or check whether a success transfers to new conditions. It preserves read-only requests and grants no additional authority. Literary queries and routine mechanical edits are outside this trigger.
  - `on-contradiction` may activate for requests to analyze principal contradictions and their development or for ongoing observation already assigned this method. It grants no action authority. Ordinary status checks and consistency checks are outside this trigger.
  - `design-translator` automatically interprets informal design feedback in context. It grants no execution or delegation authority. Exclude unrelated status checks, debugging, and literal translation.
- The host runtime owns actual tool availability and platform authorization; every Skill must report unsupported capabilities honestly.

## Authority

1. This `PRODUCT.md` defines the repository outcome, ownership, 6-role boundary, and hard rules.
2. Each `skills/<name>/SKILL.md` defines that Skill's current user-visible behavior.
3. Their linked references and schemas define detailed routing, role, evidence, and lifecycle contracts.
4. Installer and lifecycle scripts define current managed-copy and profile behavior.
5. Tests, live evaluations, reports, and hashes are evidence only; they do not expand authority or prove universal quality.

## One Observable Acceptance

A user can install all Skills or any declared profile into Codex or a custom `--target-dir`, invoke each Skill only through its declared boundary, observe that any delegation remains within user and platform authorization, verify that managed installed copies match the owned source, and uninstall or restore them without changing unrelated personal files.
