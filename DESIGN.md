# 设计与方法入口

在任一设备上说「启用设计入口」并写明产品和任务。例如：

> 启用设计入口。检查 Owl Sleep 首页第 10 秒的画面与目标图是否一致，列出需要真机复核的地方。

这是 Codex、Claude Code 与 Antigravity 共用的任务入口。先读目标产品的当前设计与状态，写下一句能观察到的验收，再按 **6 类职责** 从下表打开最匹配的一份方法。只要求评估或出方案时，交付停在评估或方案；只说「启用设计入口」时，先让用户选择对象和想看到的变化；多种方法都合适时，先走能回答当前问题的最短一条。

---

## 按 6 类职责速查全部 26 项方法

### A · 判断与决策（军师，5 个）— 只给判断、解释、翻译或分流，不接管后续阶段

| 用户想完成什么 | 打开的方法 | 交付时拿什么验证 |
| --- | --- | --- |
| 辨别当前主要矛盾、主导方面及转化条件（《矛盾论》） | [on-contradiction](skills/on-contradiction/SKILL.md) | 具体事实、竞争解释、可观察预测与可推翻条件 |
| 从成败差异中提出解释、用实践检验并判断经验能否迁移（《实践论》） | [on-practice](skills/on-practice/SKILL.md) | 预期 vs 实际结果分岔点、修正后的下一步与适用边界 |
| 把口语设计反馈（如「太挤」「动画太硬」「没生活气」）转成具体设计指令 | [design-translator](skills/design-translator/SKILL.md) | 保留原约束的可执行中文指令与 1–3 个可观察检查点 |
| 判断任务留在主线程还是拆给独立代理及角色／通道选择 | [task-orchestrator](skills/task-orchestrator/SKILL.md) | 单轨损失判断、最小写权分工方案与主线程验收结论 |
| 多方协作时分流可合看的普通进展与必须在决策前直达的重大异议 | [decision-flow](skills/decision-flow/SKILL.md) | 按决定时间分流清单、异议原意保留及采纳／否决追踪 |

### B · 生命周期工作流（总包工头，5 个）— 多阶段推进、拍板、回退与收口

| 用户想完成什么 | 打开的方法 | 交付时拿什么验证 |
| --- | --- | --- |
| 从整体目标与能力实效出发，组织研究、设计、实施、评审与实际使用检验并决定下一步 | [capability-delivery](skills/capability-delivery/SKILL.md) | 有效设计正文同步、局部作用、后来选择与迁移三层证据及继续／换路／暂停判断 |
| 搭建或整改一个产品仓的文档与规划；判断反复出现的问题该回到哪一层 | [product-loop](skills/product-loop/SKILL.md) | 只读宪章、产品、规划、交接四份就能接手；同一事实只出现一处；无断链 |
| 把「更自然」「更有手感」变成可反证、可回放的验收闭环 | [falsifiable-design-loop](skills/falsifiable-design-loop/SKILL.md) | 正例、反例、固定回放／跨模型审图结论及仍未证明项 |
| 从可玩 Demo 出发按 11 维动态精修游戏（主矛盾选维、用户拍板、单项打磨与真人退场） | [game-polish-pipeline](skills/game-polish-pipeline/SKILL.md) | 主矛盾诊断、参考与技能路由、用户拍板记录、唯一 `DESIGN.md` 同步与五层分离验证结论 |
| 按 4 阶段与 12 类动态重心表全周期推进或精修任意 App（含零起手定调与真机收口） | [app-polish-pipeline](skills/app-polish-pipeline/SKILL.md) | 本仓 100% 活表与主矛盾诊断、冲突受控路由、四行白话用户拍板、同条件改前改后对比、五层证据与真人真机退场 |

### C · 专项工艺（单项师傅，11 个）— 生产或优化单一专业对象

| 用户想完成什么 | 打开的方法 | 交付时拿什么验证 |
| --- | --- | --- |
| 成体系制作或升级 2D 游戏美术、无缝瓦片、视差背景与 9-slice UI | [game-art-2d-pipeline](skills/game-art-2d-pipeline/SKILL.md) | 锁定种子图、真透明与抗毛边校验、3×3 平铺与双视口实机对照 |
| 给已上线的网页游戏加短 2D 精灵动画 | [sprite-animation-pipeline](skills/sprite-animation-pipeline/SKILL.md) | 批准的源帧、锚点一致的动画条带、游戏内逐帧回放 |
| 为网页 3D 游戏生成、清理、绑骨与压缩商用模型 | [tripo-3d-web-pipeline](skills/tripo-3d-web-pipeline/SKILL.md) | 设定图、Blender 规范化与 WebP/Meshopt 压缩预算、实机截屏与来源哈希 |
| 建设游戏音频总线、自适应配乐与多变体拟音音效 | [game-audio-soundscape](skills/game-audio-soundscape/SKILL.md) | `ebur128` 响度与峰值表、独立闪避、唯一 `SHA-256` 清单及待真人听审项 |
| 优化游戏手感、打击感、顿帧、镜头抖动与光敏无障碍 | [game-feel-juice-opt](skills/game-feel-juice-opt/SKILL.md) | 三档反馈表、重叠顿帧与归位断言、逐帧截图及待真人手感验证项 |
| 深化游戏机制、校验关卡节奏与软锁、跑平衡机器人与次日留存 | [game-mechanics-balance-opt](skills/game-mechanics-balance-opt/SKILL.md) | 实测控制器指标、软锁图/蒙特卡洛机器人报告、新机制与每日/无尽验证 |
| 剖析网页与移动端性能、压低首屏包体、稳住高刷与触控热区 | [web-game-perf-mobile-opt](skills/web-game-perf-mobile-opt/SKILL.md) | 3× DPR / 4× CPU 模拟剖析、首屏 `<= 20 MB` 分解、60/144 Hz 与 5 视口验图 |
| 从零起稿一个新页面、新工具或新产品界面 | [ui-draft-pipeline](skills/ui-draft-pipeline/SKILL.md) | 产品级语义 `DESIGN.md`、桌面 `1440×900` 与手机 `390×844` 精修自审、刻意保留（Kept）清单与 P0–P2 清零记录 |
| 重新设计一个已有 App 页面 | [app-design-pipeline](skills/app-design-pipeline/SKILL.md) | 真实页面旅程、候选方向、选定目标及客户端复核，实施范围随任务确定 |
| 按参考短片复刻带运镜的实时 Three.js 场景 | [reference-video-to-threejs](skills/reference-video-to-threejs/SKILL.md) | 浏览器场景、可操作视角范围、原片与导出的同时间对照 |
| 将已批准的硬件概念图做成可打印模型 | [concept-to-print](skills/concept-to-print/SKILL.md) | 正侧轮廓、关键特征、尺寸和切片记录，实物装配单独验证 |

### D · 品类配方（固定模板，2 个）— 完整作品的受众、规则与体验模板

| 用户想完成什么 | 打开的方法 | 交付时拿什么验证 |
| --- | --- | --- |
| 制作或打磨无分数、无仪表盘的交互式氛围微体验与陪伴场景 | [atmospheric-micro-experience](skills/atmospheric-micro-experience/SKILL.md) | 零 HUD 静谧角标、误触保轻语、焦点静默与零漂移守恒、横竖屏空间对照及跨模型审图 |
| 把参考帖或参考视频做成给三到六岁孩子看的互动绘本 | [interactive-picture-book](skills/interactive-picture-book/SKILL.md) | 仓库主人点头的主画面、与原作的同屏对比、竖横两种模拟手机走完一遍、`verify.mjs` 与字体缺字检查、署名与许可表，真手机试玩单列 |

### E · 独立验收（质检员，2 个）— 独立审验不改实现

| 用户想完成什么 | 打开的方法 | 交付时拿什么验证 |
| --- | --- | --- |
| 检查已有画面、转场与定稿的差别及 Web 交互可访问性 | [screen-motion-qa](skills/screen-motion-qa/SKILL.md) | 相同视口、状态和时间的对照图；动效用连续帧，标出须上真机的结论 |
| 发布前从玩家角度盲测网页游戏生产构建 | [game-release-playtest](skills/game-release-playtest/SKILL.md) | 指定构建、输入路径、问题复现及仍需人工或平台验证的项目 |

### F · 执行设施（后勤，1 个）— 远端真机／真 GPU 测试环境

| 用户想完成什么 | 打开的方法 | 交付时拿什么验证 |
| --- | --- | --- |
| 在一次性云端测试机（macOS 真 GPU / WebKit / Ubuntu / Windows）上跑本机做不了的检查 | [devin-test-machine](skills/devin-test-machine/SKILL.md) | 仅传构建产物、拉回 SHA-256 一致的结果文件并确认会话已关机归档 |

---

新产品或新页面若尚无界面或批准视觉稿，直接按 [ui-draft-pipeline](skills/ui-draft-pipeline/SKILL.md) 在目标产品或项目目录落盘产品级语义 `DESIGN.md` 并跑通首版自审；只要求先定方向或用户旅程时，交付停在旅程、草图与待确认选择。本仓根目录的 `DESIGN.md` 始终只作方法路由，不被产品规格覆盖。第三方设计插件可补充出图、取稿或评审，具体接入取决于本机权限。现有方法的触发范围、对执行和独立评审的要求仍以各自的说明为准。

## 在另一台设备或另一个产品使用

- 在本仓开 Codex、Claude Code 或 Antigravity，直接使用上面的句子。
- 已配置的 iMac 和 Linux 共用同一约定路径。在任一产品仓可直接说「读取 `~/.local/share/agent-skills/DESIGN.md`，启用设计入口，试玩某游戏首关」。需要本仓最新版时，先执行 `git -C ~/.local/share/agent-skills pull --ff-only`。
- 在另一个产品仓开会话，把本文件的 GitHub 链接和产品任务放在同一条消息里；客户端没有 GitHub 读取权限时，可提供本机本仓检出的 `DESIGN.md` 文件路径，表内链接都相对它解析。
- 产品仓的 `PRODUCT.md`、已批准设计和状态记录决定验收。尤其是 `ai-minigames/games/<id>/docs/DESIGN.md`，它记的是该游戏该做成什么样。本文件只选择做这项工作的方法。
- 换设备接手同一轮时，带上共享方法的 commit 链接、产品 commit 或构建号、已批准目标和当前证据。新任务可读默认分支最新版。相同版本的文件与路线可跨机复用；真机、模拟器、模型、订阅与第三方授权在执行设备上分别确认。
