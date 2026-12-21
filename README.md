# Agent Skills

Skills shared by Codex and Claude Code. Every Skill is a folder under `skills/` with a `SKILL.md`; the installer currently installs them into Codex (`~/.codex/skills`).

This repository is the single home of our working methods. Product repositories (Sleep, Focus, Dot, ai-minigames) only link here; improvements to a method are made here, then picked up by every product.

[跨设备设计入口](DESIGN.md) · [共享游戏商用资产与工具链](docs/game-assets-pipeline.md) · [项目技能与插件评估](docs/research/2026-11-24-project-skill-fit.md)

## 研发工作流

用 [`$capability-delivery`](skills/capability-delivery/SKILL.md) 就能从当前进度接续。不必逐项调用其他技能。

> 用 $capability-delivery 接续现有研发。从整体目标与能力实效判断轻重，依据有效设计正文推进，用实际使用检验设计。

**设计目的 → 有效设计正文 → 代码与实际使用方 → 本人后来的选择与效果 → 重判设计和投入。**

研究先挑战选题和设计假设。主控判断偏差发生在哪一层。设计不合理或缺失，先在原处修订，再据此实施。代码偏离有效设计，直接纠正实现。评审既核是否按设计做，也看做到了是否真有用。

普通进展按能力合看，能改变决定的异议及时直达。只需处理沟通问题时，可单独用 [`$decision-flow`](skills/decision-flow/SKILL.md)。[看一轮完整推演](skills/capability-delivery/references/evidence.md)

## Skills

| Skill | Invocation | What it does | Details |
| --- | --- | --- | --- |
| [task-orchestrator](skills/task-orchestrator/SKILL.md) | implicit, lightweight | Decides whether work stays in the main thread or is delegated, and with which role and runtime | [docs](docs/task-orchestrator/README.md) |
| [decision-flow](skills/decision-flow/SKILL.md) | explicit only | 多方协作时，按决定受影响的时间分流普通进展与重大异议，追查研究是否改变取舍。 | [案例](skills/decision-flow/references/evidence.md) |
| [capability-delivery](skills/capability-delivery/SKILL.md) | explicit only | 研发工作流。从目标和实效选题，组织研究、设计、实施与评审，按实际结果决定下一步。 | [案例](skills/capability-delivery/references/evidence.md) |
| [On Practice](skills/on-practice/SKILL.md) | automatic on requests to test explanations against outcomes | 用《实践论》从成败差异中提出解释，检验预期，修正做法，判断经验能否迁移。 | [案例](skills/on-practice/references/evidence.md) |
| [On Contradiction](skills/on-contradiction/SKILL.md) | automatic on dialectical analysis requests | 用《矛盾论》分析具体过程、主次关系和转化条件，支持持续只读观察；小决策可用三步简版。 | [案例](skills/on-contradiction/references/evidence.md) |
| [design-translator](skills/design-translator/SKILL.md) | automatic on design feedback | 直接描述想调整的设计效果，将硬件、App、游戏反馈转为专业提示词和验收点。未安装时可手动提供技能正文及相关词条。 | [examples](skills/design-translator/references/evidence.md) |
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
| [interactive-picture-book](skills/interactive-picture-book/SKILL.md) | explicit only | Turns a reference post or video into an offline, phone-first picture book for ages 3-6: see the original first, bedtime rewrite with no win or loss, owner-approved main picture before the full build, tap cues, finger-lift audio start, font-subset check and credits | [evidence](skills/interactive-picture-book/references/evidence.md) |
| [devin-test-machine](skills/devin-test-machine/SKILL.md) | explicit only | Runs checks the host cannot run (real-GPU WebGL frame time and renderer, WebKit/Safari smoke, macOS/Xcode) on a throwaway Devin cloud session: ships only build artifacts, keeps the box awake while it works, pulls results back by SHA-256, and shuts it down when the job ends | [evidence](skills/devin-test-machine/references/evidence.md) |
| [concept-to-print](skills/concept-to-print/SKILL.md) | explicit only | Takes an approved concept image to a gated, printable 3D model and drawings | [evidence](skills/concept-to-print/references/evidence.md) |
| [product-loop](skills/product-loop/SKILL.md) | explicit only | Product planning template: rough needs → constitution → detailed design → implementation → feedback loop, with problems sent back to the layer that caused them; sets up or overhauls a product repo's documents | [evidence](skills/product-loop/references/evidence.md) |

## Layout

```text
skills/<name>/   installed: SKILL.md, agents/openai.yaml, references/ (incl. short evidence), scripts/
docs/<name>/     not installed: design notes for one Skill
docs/research/   not installed: dated trial records and the research agenda
tests/<name>/    not installed: tests, eval cases and eval scripts for one Skill
tests/repository/  tests for the installer and repository checks
scripts/         repository tools: install.py, validate_repository.py
archive/         superseded material kept for reference only
```

Research on adapting these methods to each product, and to producing many apps and games, is tracked in [docs/research](docs/research/README.md). Product findings from running a method belong to that product's repository, not here.

Use `$on-practice` for 《实践论》 and `$on-contradiction` for 《矛盾论》. The latter replaces `$contradiction-analysis`. Reinstall to update managed copies and change saved prompts that use the old name.

The installation manifest keeps its historical file name, `~/.codex/skill-installations/codex-skills.json`, so existing installations stay managed after the repository rename.

## Install

Keep `[agents] max_depth = 1` in `~/.codex/config.toml` when overriding the platform default, then run:

```bash
python3 scripts/install.py
python3 scripts/install.py --check
```

The installer preflights configuration and ownership before writing, refuses to replace unmanaged same-name Skills, manages all Skills atomically, preserves unrelated personal files, and supports Python 3.9+ offline. Use `--adopt-existing` only when intentionally moving a hand-installed Skill under repository management; the previous directory is retained under `~/.codex/skill-installations/backups/adopted-*`.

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
