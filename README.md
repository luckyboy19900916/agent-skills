# Agent Skills

Shared Skills and an experimental Product Design Harness for Codex and Claude Code. Every Skill is a folder under `skills/` with a `SKILL.md`; the installer currently installs them into Codex (`~/.codex/skills`).

This repository is the single home of our working methods. Product repositories (Sleep, Focus, Dot, ai-minigames) only link here; improvements to a method are made here, then picked up by every product.

[跨设备设计入口](DESIGN.md) · [产品设计 Harness](harnesses/product-design/HARNESS.md) · [共享游戏商用资产与工具链](docs/game-assets-pipeline.md) · [项目技能与插件评估](docs/research/2026-11-24-project-skill-fit.md)

| Skill | Invocation | What it does | Details |
| --- | --- | --- | --- |
| [task-orchestrator](skills/task-orchestrator/SKILL.md) | implicit, lightweight | Decides whether work stays in the main thread or is delegated, and with which role and runtime | [docs](docs/task-orchestrator/README.md) |
| [falsifiable-design-loop](skills/falsifiable-design-loop/SKILL.md) | explicit only | Turns subjective design or tuning claims into falsifiable, replayable acceptance (incl. cross-model visual/source audit) | [evidence](skills/falsifiable-design-loop/references/evidence.md) |
| [ui-draft-pipeline](skills/ui-draft-pipeline/SKILL.md) | explicit only | Drafts a 0-to-1 new UI before code: mood-matched semantic `DESIGN.md` with tokens and ASCII wireframes, fit-and-anti-wireframe critique, tactile responsive build, desktop/mobile screenshot self-audit with craft-preserving de-noise and `Kept` review | [evidence](skills/ui-draft-pipeline/references/evidence.md) |
| [reference-video-to-threejs](skills/reference-video-to-threejs/SKILL.md) | explicit only | Reconstructs a filmed camera path, scene depth and moving effects in Three.js, with offline playback and timed frame comparisons | [evidence](skills/reference-video-to-threejs/references/evidence.md) |
| [screen-motion-qa](skills/screen-motion-qa/SKILL.md) | explicit only | Reviews app screens and transitions against the source design and the product's aesthetic rules | [evidence](skills/screen-motion-qa/references/evidence.md) |
| [app-design-pipeline](skills/app-design-pipeline/SKILL.md) | explicit only | Raises the taste of an existing app screen: audit, three image directions, blind pick, implement in the real client, design-qa gate | [evidence](skills/app-design-pipeline/references/evidence.md) |
| [game-release-playtest](skills/game-release-playtest/SKILL.md) | explicit only | Has an independent agent play a browser game build like a player before release | [evidence](skills/game-release-playtest/references/evidence.md) |
| [sprite-animation-pipeline](skills/sprite-animation-pipeline/SKILL.md) | explicit only | Adds a short 2D sprite animation to a shipped browser game: one-strip generation from the shipped sprite, anchor registration, bake, step-check in the real build | [evidence](skills/sprite-animation-pipeline/references/evidence.md) |
| [tripo-3d-web-pipeline](skills/tripo-3d-web-pipeline/SKILL.md) | explicit only | Produces commercial web 3D GLBs via concept-first Tripo Studio MCP, 3dassets.dev CC0 props, Blender normalization, and Draco/Meshopt compression | [evidence](skills/tripo-3d-web-pipeline/references/evidence.md) |
| [game-art-2d-pipeline](skills/game-art-2d-pipeline/SKILL.md) | explicit only | Locks 2D art direction and delivers verified sprites, seamless 3x3 tiles, parallax layers, and decorated 9-slice UI art from one hero seed | [evidence](skills/game-art-2d-pipeline/references/evidence.md) |
| [game-audio-soundscape](skills/game-audio-soundscape/SKILL.md) | explicit only | Builds bus mixing (-18 LUFS web/mobile), dedicated MusicDuck ducking, randomized SFX pools, seamless loops, and adaptive music stems | [evidence](skills/game-audio-soundscape/references/evidence.md) |
| [game-feel-juice-opt](skills/game-feel-juice-opt/SKILL.md) | explicit only | Layers event-driven tiered feedback, real-time trauma-squared shake, ID-guarded hit-stop, input buffering, and WCAG 2.3.1 motion accessibility | [evidence](skills/game-feel-juice-opt/references/evidence.md) |
| [game-mechanics-balance-opt](skills/game-mechanics-balance-opt/SKILL.md) | explicit only | Measures real controllers headlessly, verifies sawtooth pacing and soft-lock graphs, runs Monte Carlo balance bots, and builds Day-2+ loops | [evidence](skills/game-mechanics-balance-opt/references/evidence.md) |
| [web-game-perf-mobile-opt](skills/web-game-perf-mobile-opt/SKILL.md) | explicit only | Profiles simulated mobile perf (3x DPR, 4x CPU), eliminates GC/shader hitches, enforces <= 20 MB streaming boot, and checks 5-viewport ergonomics | [evidence](skills/web-game-perf-mobile-opt/references/evidence.md) |
| [atmospheric-micro-experience](skills/atmospheric-micro-experience/SKILL.md) | explicit only | Crafts non-gamified interactive ambient scenes and vignettes with diegetic zero-HUD restraint, onboarding preservation, focal quietness, and portrait spatial fidelity | [evidence](skills/atmospheric-micro-experience/references/evidence.md) |
| [devin-test-machine](skills/devin-test-machine/SKILL.md) | explicit only | Runs checks the host cannot run (real-GPU WebGL frame time and renderer, WebKit/Safari smoke, macOS/Xcode) on a throwaway Devin cloud session: ships only build artifacts, keeps the box awake while it works, pulls results back by SHA-256, and shuts it down when the job ends | [evidence](skills/devin-test-machine/references/evidence.md) |
| [concept-to-print](skills/concept-to-print/SKILL.md) | explicit only | Takes an approved concept image to a gated, printable 3D model and drawings | [evidence](skills/concept-to-print/references/evidence.md) |
| [product-loop](skills/product-loop/SKILL.md) | explicit only | Product planning template: rough needs → constitution → detailed design → implementation → feedback loop, with problems sent back to the layer that caused them; sets up or overhauls a product repo's documents | [evidence](skills/product-loop/references/evidence.md) |
| [product-concept-design](skills/product-concept-design/SKILL.md) | explicit only | Designs product mechanisms, nontechnical product structure and complete App journeys; stops at the requested design artifact | [evidence](skills/product-concept-design/references/evidence.md) |
| [industrial-concept-design](skills/industrial-concept-design/SKILL.md) | explicit only | Explores function/form, physical interaction, ergonomic assumptions and soft/hard concept coherence before engineering | [evidence](skills/industrial-concept-design/references/evidence.md) |

## Product Design Harness (experimental V1)

Open [HARNESS.md](harnesses/product-design/HARNESS.md) explicitly from this checkout to design product functions, complete App journeys or industrial concepts. Example: “启用产品设计 Harness，先读取当前产品事实和批准设计，设计核心使用旅程，按需选择方法与独立评审，交付停在产品设计。”

The Harness is a peer of `skills/`, with five documents and no separate role registry or scheduler. Two candidate read-only generators (`product_designer`, `industrial_designer`) join task-orchestrator; existing experience/creative/critical reviewers retain their contracts. Simple tasks stay with the main Agent. Actual runtime dispatch must be supported and observed; same-context role rotation is not independent review.

Use Harness, roles and methods from one checkout/revision. The installer still copies only Skills and existing native templates; it does not install the Harness. Both clients can read the source entry, but runtime and tool support must be checked per client. The [evaluation protocol](harnesses/product-design/evaluation.md) separates integration, design capability and controlled quality gains. V1 does not yet establish superior design.

## Layout

```text
harnesses/<name>/  not installed: explicit source entry, workflows and evaluation
skills/<name>/   installed: SKILL.md, agents/openai.yaml, references/ (incl. short evidence), scripts/
docs/<name>/     not installed: design notes for one Skill
docs/research/   not installed: dated trial records and the research agenda
tests/<name>/    not installed: tests, eval cases and eval scripts for one Skill
tests/repository/  tests for the installer and repository checks
scripts/         repository tools: install.py, validate_repository.py
archive/         superseded material kept for reference only
```

Research on adapting these methods to each product, and to producing many apps and games, is tracked in [docs/research](docs/research/README.md). Product findings from running a method belong to that product's repository, not here.

The installation manifest keeps its historical file name, `~/.codex/skill-installations/codex-skills.json`, so existing installations stay managed after the repository rename.

## Install

Keep `[agents] max_depth = 1` in `~/.codex/config.toml` when overriding the platform default, then run:

```bash
python3 scripts/install.py
python3 scripts/install.py --check
```

The installer preflights configuration and ownership before writing, refuses to replace unmanaged same-name Skills, replaces each managed target atomically, preserves unrelated personal files, and supports Python 3.9+ offline. Use `--adopt-existing` only when intentionally moving a hand-installed Skill under repository management; the previous directory is retained under `~/.codex/skill-installations/backups/adopted-*`.

If a managed installation has local edits, preserve and reconcile those edits before updating; do not use adoption or a forced reinstall to hide drift. Harness branch trials can use a disposable `--codex-home` and must not overwrite personal installations.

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
python3 tests/task-orchestrator/live_eval.py
python3 tests/task-orchestrator/live_dispatch_eval.py
python3 tests/task-orchestrator/quality_eval.py
```

All eval commands default to dry-run. `live_eval.py --live` validates parent-authored choices without tool calls. `live_dispatch_eval.py --live` authorizes ordinary read-only agents in disposable fixtures and verifies actual spawn/completion events; it never creates top-level tasks. `quality_eval.py --score RUN_ROOT` compares no-Skill, ignition-main, and ignition-Subagent result bundles without claiming that a single smoke run proves quality superiority.
