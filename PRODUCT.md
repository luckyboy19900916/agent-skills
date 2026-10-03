# Product

Status: CURRENT
Lifecycle: ACTIVE

## Repository Role

This repository is the source, release, installation, and lifecycle Owner for two Codex Skills: `task-orchestrator` and `falsifiable-design-loop`. It owns their invocation boundaries, routing and role contracts, managed installation copies, and uninstall/restore behavior.

## User or Downstream Consumer

- Codex users who install and invoke either Skill.
- The Codex runtime that discovers installed Skill metadata and instructions.
- Maintainers who publish, validate, migrate, or remove managed Skill installations.

## Intended Outcome

A user can install the two Skills and receive their declared behavior without losing authority over scope or delegation: the falsifiable design loop runs only when explicitly requested, while task orchestration may perform its lightweight implicit ignition but delegates only when platform policy and user authorization permit it and the independent work is worth its coordination cost.

## Scope / Non-Goals

This repository owns:

- canonical Skill instructions, references, role/output contracts, and supporting scripts;
- explicit and implicit invocation boundaries;
- managed-copy consistency between source and installation;
- atomic install, check, adoption, uninstall, backup, and restore semantics;
- evaluation fixtures that make routing and lifecycle claims inspectable.

It does not own the Codex platform, models, account permissions, user repositories, or delegated work products. A Skill may narrow authority but cannot expand the user's request, platform permissions, write scope, or permission to create agents. Repository checks and evaluations do not by themselves prove that the Skills improve every real task.

## Ownership and Dependencies

- This repository is the only source and release Owner for both named Skills.
- Installed copies are managed derivatives, not an independent source of truth; their content must match the owned source version and installation manifest.
- `falsifiable-design-loop` is explicit-only and must not activate from topic similarity.
- `task-orchestrator` may activate implicitly under its declared ignition rule, but repository size, complexity, or cheaper workers never authorizes delegation.
- The Codex runtime owns actual tool availability and platform authorization; the Skill must report unsupported capabilities honestly.

## Authority

1. This `PRODUCT.md` defines the repository outcome, ownership, and hard boundaries.
2. [`task-orchestrator/SKILL.md`](task-orchestrator/SKILL.md) and [`falsifiable-design-loop/SKILL.md`](falsifiable-design-loop/SKILL.md) define current user-visible Skill behavior.
3. Their linked references and schemas define detailed routing, role, evidence, and lifecycle contracts.
4. Installer and lifecycle scripts define current managed-copy behavior.
5. Tests, live evaluations, reports, and hashes are evidence only; they do not expand authority or prove universal quality.

## One Observable Acceptance

A user can install both Skills, invoke each only through its declared boundary, observe that any delegation remains within user and platform authorization, verify that managed installed copies match the owned source, and uninstall or restore them without changing unrelated personal files.
