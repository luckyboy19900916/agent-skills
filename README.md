# Agent Skills

[机制速览](OVERVIEW.md) · [速览模板](skills/product-loop/references/templates/OVERVIEW.md) · [机制页模板](skills/product-loop/references/templates/MECHANISM.md)

Codex、Claude Code 与 Antigravity 共用的共享技能仓库。本仓是所有可复用工作方法的**唯一事实源**；各产品仓库（Sleep、Focus、Dot、ai-minigames 等）只引用本仓链接，不另起副本或各自改写方法。

[跨设备设计入口](DESIGN.md) · [共享游戏商用资产与工具链](docs/game-assets-pipeline.md) · [项目技能与插件评估](docs/research/2026-11-24-project-skill-fit.md)

## 研发工作流

用 [`$capability-delivery`](skills/capability-delivery/SKILL.md) 就能从当前进度接续。不必逐项调用其他技能。

> 用 $capability-delivery 接续现有研发。从整体目标与能力实效判断轻重，依据有效设计正文推进，用实际使用检验设计。

**设计目的 → 有效设计正文 → 代码与实际使用方 → 本人后来的选择与效果 → 重判设计和投入。**

研究先挑战选题和设计假设。主控判断偏差发生在哪一层。设计不合理或缺失，先在原处修订，再据此实施。代码偏离有效设计，直接纠正实现。评审既核是否按设计做，也看做到了是否真有用。

普通进展按能力合看，能改变决定的异议及时直达。只需处理沟通问题时，可单独用 [`$decision-flow`](skills/decision-flow/SKILL.md)。[看一轮完整推演](skills/capability-delivery/references/evidence.md)

---

## 基础入口与快速上手

本仓共收录 **26 个技能**，全部按**最终职责**分为 **6 类**——先分清角色，再按当前场景只装需要的包，避免无关品类技能挤占或污染新对话上下文：

| 类别 | 角色定位 | 数量 | 一句话分工 |
| --- | --- | :---: | --- |
| **A · 判断与决策** | 军师 | 5 | 只给判断、解释、翻译指令或分工／信息路由选择，**不拥有后续阶段推进权** |
| **B · 生命周期工作流** | 总包工头 | 5 | **仓库中仅有的 5 个真正多阶段工作流**，明确定义进入、继续、回退与结束规则 |
| **C · 专项工艺** | 单项师傅 | 11 | 生产或优化明确的专业对象（2D/3D/音频/手感/平衡/性能/UI/转换），验收独立于完整品类 |
| **D · 品类配方** | 固定模板 | 2 | 规定完整终端体验的成立条件与受众／规则形态（氛围微体验、3–6 岁互动绘本） |
| **E · 独立验收** | 质检员 | 2 | 输入已有实现，按独立标准输出缺陷、偏差与通过结论，**不承担制作修复** |
| **F · 执行设施** | 后勤 | 1 | 换掉被测产品与标准仍原样提供运行环境与结果回收，**自身不定义产品质量** |

### 按场景选择安装范围（Profile）

默认 `python3 scripts/install.py` 安装全部 26 个技能（`--profile all`，完全向后兼容）。进入单一产品仓或控制上下文体积时，推荐按场景选择 Profile 与附加包（`--with`）：

| 使用场景 | 推荐命令 | 安装内容（含数量） |
| --- | --- | --- |
| 全量安装（默认，Codex 常用） | `python3 scripts/install.py` | 全部 **26** 个技能（`--profile all`） |
| 游戏开发（完整：2D/3D/音频/手感/平衡/性能 + 规划与协作） | `python3 scripts/install.py --profile game-full --with planning,validation,collab,delivery --target-dir ~/.agents/skills` | **17** 个游戏＋核心＋治理技能（自动排除 App/硬件/绘本/氛围等无关品类） |
| 2D 游戏精修 | `python3 scripts/install.py --profile game-2d` | `core` + `game` + `art-2d`（**10** 个） |
| 3D 游戏精修 | `python3 scripts/install.py --profile game-3d` | `core` + `game` + `art-3d`（**9** 个） |
| 通用游戏核心 | `python3 scripts/install.py --profile game` | `core` + `game`（**8** 个） |
| App 全周期推进与界面设计评审 | `python3 scripts/install.py --profile app` | `core` + `app` + `ui` + `visual-qa`（**7** 个） |
| 氛围微体验 | `python3 scripts/install.py --profile ambient` | `core` + `atmospheric-micro-experience` + `screen-motion-qa`（**5** 个） |
| 3–6 岁互动绘本 | `python3 scripts/install.py --profile storybook` | `core` + `interactive-picture-book`（**4** 个） |
| 短片复刻 Three.js | `python3 scripts/install.py --profile reconstruction` | `core` + `reference-video-to-threejs`（**4** 个） |
| 硬件 3D 打印 | `python3 scripts/install.py --profile hardware` | `core` + `concept-to-print`（**4** 个） |
| 最小核心（仅分析与设计翻译） | `python3 scripts/install.py --profile core` | `design-translator`、`on-contradiction`、`on-practice`（**3** 个） |

查看全部 Profile 与可选 `--with` 附加包：`python3 scripts/install.py --list-profiles`。

### 未来新增技能的 3 步归类法则

每次向本仓新增技能前，按顺序回答 3 个是非题即可唯一归类，避免再出现口径漂移：
1. **它本身规定了多阶段的进入、继续、回退与收口规则吗？** 是 → **B · 生命周期工作流**；否则往下看。
2. **它本身不产出作品实现，只做分析／翻译／分流，或只做独立验收，或只提供测试环境吗？** 只做判断／翻译／路由 → **A · 判断与决策**；只做独立质检不改实现 → **E · 独立验收**；只提供运行环境不定义质量标准 → **F · 执行设施**；否则往下看。
3. **它把整件作品的受众、规则与体验形态绑死成一种固定成品模板，还是只打磨某一项跨品类可复用的专业对象？** 绑死整件成品形态 → **D · 品类配方**；只打磨单一专业对象 → **C · 专项工艺**。

---

## Skills（全部 26 项，按 6 类职责分组）

### A · 判断与决策（军师，5 个）

只给判断、解释、指令或执行／信息路由选择，不拥有后续阶段推进权。

| Skill | Invocation | What it does | Details |
| --- | --- | --- | --- |
| [on-contradiction](skills/on-contradiction/SKILL.md) | automatic on dialectical analysis requests | 用《矛盾论》分析具体过程、主次关系和转化条件，支持持续只读观察；小决策可用三步简版。 | [案例](skills/on-contradiction/references/evidence.md) |
| [on-practice](skills/on-practice/SKILL.md) | automatic on requests to test explanations against outcomes | 用《实践论》从成败差异中提出解释，检验预期，修正做法，判断经验能否迁移。 | [案例](skills/on-practice/references/evidence.md) |
| [design-translator](skills/design-translator/SKILL.md) | automatic on design feedback | 直接描述想调整的设计效果，将硬件、App、游戏反馈转为专业提示词和验收点。未安装时可手动提供技能正文及相关词条。 | [examples](skills/design-translator/references/evidence.md) |
| [task-orchestrator](skills/task-orchestrator/SKILL.md) | implicit, lightweight | Decides whether work stays in the main thread or is delegated, and with which role and runtime | [docs](docs/task-orchestrator/README.md) |
| [decision-flow](skills/decision-flow/SKILL.md) | explicit only | 多方协作时，按决定受影响的时间分流普通进展与重大异议，追查研究是否改变取舍。 | [案例](skills/decision-flow/references/evidence.md) |

### B · 生命周期工作流（总包工头，5 个）

仓库中仅有的 5 个真正多阶段工作流，明确定义进入、继续、回退与结束规则。

| Skill | Invocation | What it does | Details |
| --- | --- | --- | --- |
| [capability-delivery](skills/capability-delivery/SKILL.md) | explicit only | 研发工作流。从目标和实效选题，组织研究、设计、实施与评审，按实际结果决定下一步。 | [案例](skills/capability-delivery/references/evidence.md) |
| [product-loop](skills/product-loop/SKILL.md) | explicit only | Product planning template: rough needs → constitution → detailed design → implementation → feedback loop, with problems sent back to the layer that caused them; sets up or overhauls a product repo's documents | [evidence](skills/product-loop/references/evidence.md) |
| [falsifiable-design-loop](skills/falsifiable-design-loop/SKILL.md) | explicit only | Turns subjective design or tuning claims into falsifiable, replayable acceptance (incl. cross-model visual/source audit) | [evidence](skills/falsifiable-design-loop/references/evidence.md) |
| [game-polish-pipeline](skills/game-polish-pipeline/SKILL.md) | explicit only | 游戏 11 类方向迭代。01、02、03、07 凝练指导思想，其余七类交付优秀案例与 AI 技术参照。详细设计和实施另行处理。 | [宪法](skills/game-polish-pipeline/references/templates/CONSTITUTION.md) · [速览](skills/game-polish-pipeline/references/templates/OVERVIEW.md) · [routing](skills/game-polish-pipeline/references/11-categories-routing.md) · [template](skills/game-polish-pipeline/references/repo-table-template.md) · [evidence](skills/game-polish-pipeline/references/evidence.md) |
| [app-polish-pipeline](skills/app-polish-pipeline/SKILL.md) | explicit only | App 四阶段 12 类迭代。按大类定方向，交付核心能力、核心设计、品质标准和两级评分表。详细设计与实施另行处理。 | [宪法](skills/app-polish-pipeline/references/templates/CONSTITUTION.md) · [速览](skills/app-polish-pipeline/references/templates/OVERVIEW.md) · [routing](skills/app-polish-pipeline/references/12-categories-routing.md) · [template](skills/app-polish-pipeline/references/repo-table-template.md) · [evidence](skills/app-polish-pipeline/references/evidence.md) |

### C · 专项工艺（单项师傅，11 个）

生产或优化明确的专业对象，验收标准独立于完整作品品类。

| Sub-group | Skill | Invocation | What it does | Details |
| --- | --- | --- | --- | --- |
| 游戏工艺 (7) | [game-art-2d-pipeline](skills/game-art-2d-pipeline/SKILL.md) | explicit only | Locks 2D art direction and delivers verified sprites, seamless 3x3 tiles, parallax layers, and decorated 9-slice UI art from one hero seed | [evidence](skills/game-art-2d-pipeline/references/evidence.md) |
| 游戏工艺 (7) | [sprite-animation-pipeline](skills/sprite-animation-pipeline/SKILL.md) | explicit only | Adds a short 2D sprite animation to a shipped browser game: one-strip generation from the shipped sprite, anchor registration, bake, step-check in the real build | [evidence](skills/sprite-animation-pipeline/references/evidence.md) |
| 游戏工艺 (7) | [tripo-3d-web-pipeline](skills/tripo-3d-web-pipeline/SKILL.md) | explicit only | Produces commercial web 3D GLBs via concept-first Tripo Studio MCP, 3dassets.dev CC0 props, Blender normalization, and Draco/Meshopt compression | [evidence](skills/tripo-3d-web-pipeline/references/evidence.md) |
| 游戏工艺 (7) | [game-audio-soundscape](skills/game-audio-soundscape/SKILL.md) | explicit only | Builds bus mixing (-18 LUFS web/mobile), dedicated MusicDuck ducking, randomized SFX pools, seamless loops, and adaptive music stems | [evidence](skills/game-audio-soundscape/references/evidence.md) |
| 游戏工艺 (7) | [game-feel-juice-opt](skills/game-feel-juice-opt/SKILL.md) | explicit only | Layers event-driven tiered feedback, real-time trauma-squared shake, ID-guarded hit-stop, input buffering, and WCAG 2.3.1 motion accessibility | [evidence](skills/game-feel-juice-opt/references/evidence.md) |
| 游戏工艺 (7) | [game-mechanics-balance-opt](skills/game-mechanics-balance-opt/SKILL.md) | explicit only | Measures real controllers headlessly, verifies sawtooth pacing and soft-lock graphs, runs Monte Carlo balance bots, and builds Day-2+ loops | [evidence](skills/game-mechanics-balance-opt/references/evidence.md) |
| 游戏工艺 (7) | [web-game-perf-mobile-opt](skills/web-game-perf-mobile-opt/SKILL.md) | explicit only | Profiles simulated mobile perf (3x DPR, 4x CPU), eliminates GC/shader hitches, enforces <= 20 MB streaming boot, and checks 5-viewport ergonomics | [evidence](skills/web-game-perf-mobile-opt/references/evidence.md) |
| App / UI 工艺 (2) | [ui-draft-pipeline](skills/ui-draft-pipeline/SKILL.md) | explicit only | Drafts a 0-to-1 new UI before code: mood-matched semantic `DESIGN.md` with tokens and ASCII wireframes, fit-and-anti-wireframe critique, tactile responsive build, desktop/mobile screenshot self-audit with craft-preserving de-noise and `Kept` review | [evidence](skills/ui-draft-pipeline/references/evidence.md) |
| App / UI 工艺 (2) | [app-design-pipeline](skills/app-design-pipeline/SKILL.md) | explicit only | Raises the taste of an existing app screen: audit, three image directions, blind pick, implement in the real client, design-qa gate | [evidence](skills/app-design-pipeline/references/evidence.md) |
| 跨界转换工艺 (2) | [reference-video-to-threejs](skills/reference-video-to-threejs/SKILL.md) | explicit only | Reconstructs a filmed camera path, scene depth and moving effects in Three.js, with offline playback and timed frame comparisons | [evidence](skills/reference-video-to-threejs/references/evidence.md) |
| 跨界转换工艺 (2) | [concept-to-print](skills/concept-to-print/SKILL.md) | explicit only | Takes an approved concept image to a gated, printable 3D model and drawings | [evidence](skills/concept-to-print/references/evidence.md) |

### D · 品类配方（固定模板，2 个）

规定完整终端体验的成立条件与受众／规则形态。

| Skill | Invocation | What it does | Details |
| --- | --- | --- | --- |
| [atmospheric-micro-experience](skills/atmospheric-micro-experience/SKILL.md) | explicit only | Crafts non-gamified interactive ambient scenes and vignettes with diegetic zero-HUD restraint, onboarding preservation, focal quietness, and portrait spatial fidelity | [evidence](skills/atmospheric-micro-experience/references/evidence.md) |
| [interactive-picture-book](skills/interactive-picture-book/SKILL.md) | explicit only | Turns a reference post or video into an offline, phone-first picture book for ages 3-6: see the original first, bedtime rewrite with no win or loss, owner-approved main picture before the full build, tap cues, finger-lift audio start, font-subset check and credits | [evidence](skills/interactive-picture-book/references/evidence.md) |

### E · 独立验收（质检员，2 个）

输入已有实现，按独立标准输出缺陷／偏差／通过结论，不承担制作修复。

| Skill | Invocation | What it does | Details |
| --- | --- | --- | --- |
| [screen-motion-qa](skills/screen-motion-qa/SKILL.md) | explicit only | Reviews app screens and transitions against the source design and the product's aesthetic rules | [evidence](skills/screen-motion-qa/references/evidence.md) |
| [game-release-playtest](skills/game-release-playtest/SKILL.md) | explicit only | Has an independent agent play a browser game build like a player before release | [evidence](skills/game-release-playtest/references/evidence.md) |

### F · 执行设施（后勤，1 个）

换掉被测产品与标准仍原样提供运行环境与结果回收，自身不定义产品质量。

| Skill | Invocation | What it does | Details |
| --- | --- | --- | --- |
| [devin-test-machine](skills/devin-test-machine/SKILL.md) | explicit only | Runs checks the host cannot run (real-GPU WebGL frame time and renderer, WebKit/Safari smoke, macOS/Xcode) on a throwaway Devin cloud session: ships only build artifacts, keeps the box awake while it works, pulls results back by SHA-256, and shuts it down when the job ends | [evidence](skills/devin-test-machine/references/evidence.md) |

---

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

The Codex installation manifest keeps its historical file name, `~/.codex/skill-installations/codex-skills.json`, so existing installations stay managed after the repository rename. Custom `--target-dir` installations (such as `~/.agents/skills`) keep an isolated manifest at `<target-dir>/.agent-skills-manifest.json` and never collide with Codex or touch unrelated personal folders.

## Install

Keep `[agents] max_depth = 1` in `~/.codex/config.toml` when overriding the platform default, then run:

```bash
# 1) Default Codex install (all 26 skills)
python3 scripts/install.py
python3 scripts/install.py --check

# 2) Inspect all profiles & optional --with packages
python3 scripts/install.py --list-profiles

# 3) Profile-based install into a custom skills directory (e.g. ~/.agents/skills for game sessions)
python3 scripts/install.py --profile game-full --with planning,validation,collab,delivery --target-dir ~/.agents/skills
python3 scripts/install.py --check --target-dir ~/.agents/skills
```

The installer preflights configuration and ownership before writing, refuses to replace unmanaged same-name Skills, manages all selected Skills atomically, preserves unrelated personal files (such as `agent-reach` or custom skills), and supports Python 3.9+ offline. Use `--adopt-existing` only when intentionally moving a hand-installed Skill under repository management; the previous directory is retained under `backups/adopted-*`.

## Uninstall And Restore

```bash
python3 scripts/install.py --uninstall
python3 scripts/install.py --check-uninstalled
python3 scripts/install.py --restore
```

Add `--target-dir <dir>` to uninstall, check, or restore a custom target directory independently of Codex. Uninstall verifies managed hashes, creates a backup, and removes only manifest-owned files.

## Validate

```bash
python3 scripts/validate_repository.py
python3 -m unittest discover -s tests -p 'test_*.py'
python3 tests/task-orchestrator/live_eval.py
python3 tests/task-orchestrator/live_dispatch_eval.py
python3 tests/task-orchestrator/quality_eval.py
```

All eval commands default to dry-run. `live_eval.py --live` validates parent-authored choices without tool calls. `live_dispatch_eval.py --live` authorizes ordinary read-only agents in disposable fixtures and verifies actual spawn/completion events; it never creates top-level tasks. `quality_eval.py --score RUN_ROOT` reports scores for all three variants. Add `--require-comparison` to reject missing or unmatched runs. See the [evidence format](tests/task-orchestrator/evals/quality-evidence.md).
