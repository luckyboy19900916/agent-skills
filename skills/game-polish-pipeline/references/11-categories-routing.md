# 11 维游戏打磨技能与参考路由表

本文档服务于 [game-polish-pipeline](../SKILL.md) 第 2 步（参考案例与技能匹配），按 `agent-skills` 统一的 **6 类职责分类（全部 25 项共享技能）** 提供产品无关的索引：
1. **11 维游戏打磨分类**与共享技能的精确映射及能力缺口；
2. 跨阶段协作的**判断与决策**、**生命周期工作流**、**独立验收**与**执行设施**；
3. 共享技能库 `agent-skills` 按 **6 类职责**组织的全部 25 项完整清册；
4. 共享技能与各产品仓项目本地生命周期技能的职责边界。

参考案例索引可对照游戏参考库（如 `docs/X-BY-USE.md` 游戏开发 11 分类与 `docs/GAPS.md`）或用户指定参考；调用任何显式技能前，必须先经第 3 步用户拍板。

---

## 1. 11 维游戏打磨分类 -> 共享技能匹配与缺口

| # | 分类 | 核心关注点 | 匹配共享技能（`agent-skills`） | 能力缺口与补证提示 |
| --- | --- | --- | --- | --- |
| 1 | **核心玩法** | 规则、目标、胜负、重试与策略变化 | [game-mechanics-balance-opt](../../game-mechanics-balance-opt/SKILL.md)、[falsifiable-design-loop](../../falsifiable-design-loop/SKILL.md)、[on-practice](../../on-practice/SKILL.md)、[design-translator](../../design-translator/SKILL.md) | **低缺口**：数值平衡与可反证验证覆盖完整；参考案例仍需补齐含胜负、重试与策略变化的完整单局对照（具体玩法原型配合项目本地 Demo 流程）。 |
| 2 | **操作与手感** | 输入缓冲、土狼时间、惯性、命中停顿与碰撞反馈 | [game-feel-juice-opt](../../game-feel-juice-opt/SKILL.md)、[design-translator](../../design-translator/SKILL.md)、[falsifiable-design-loop](../../falsifiable-design-loop/SKILL.md) | **无技能缺口**：`game-feel-juice-opt` 覆盖分级反馈、实时 Trauma 抖动、防重叠顿帧与光敏红线；最终手感必须由真人实机裁定。 |
| 3 | **角色与动画** | 角色资产、绑定、待机／跑跳／受击／落地可打断连续动作与表情 | [sprite-animation-pipeline](../../sprite-animation-pipeline/SKILL.md)（已有 2D 角色短动作条带）、[game-art-2d-pipeline](../../game-art-2d-pipeline/SKILL.md)（2D 种子图与静态资产）、[tripo-3d-web-pipeline](../../tripo-3d-web-pipeline/SKILL.md)（3D 建模／绑骨／动作重定向）、[design-translator](../../design-translator/SKILL.md) | **明确技能缺口**：缺少针对 **2D/3D 角色可打断动作状态机与动画混合**（待机/跑跳/受击/落地连续衔接、2D 骨骼绑定）的专用工艺技能；本维度须先用参考视频与原型补证。 |
| 4 | **场景与世界** | 空间构图、前中后景视差与遮挡、像素／纸艺／三维场景氛围 | [game-art-2d-pipeline](../../game-art-2d-pipeline/SKILL.md)（3×3 无缝瓦片、视差层）、[tripo-3d-web-pipeline](../../tripo-3d-web-pipeline/SKILL.md)（3D 场景与 CC0 道具）、[atmospheric-micro-experience](../../atmospheric-micro-experience/SKILL.md)（无 HUD 氛围品类配方）、[reference-video-to-threejs](../../reference-video-to-threejs/SKILL.md)（参考短片 Three.js 重建）、[design-translator](../../design-translator/SKILL.md) | **局部缺口**：缺少专门面向**横向探索多层视差遮挡与关卡空间叙事构图**的专用工艺技能；须对照同题材参考实机图与双视口截屏核对。 |
| 5 | **光影与特效** | 光照分层、天气、水面、昼夜、打击特效与低端帧耗分级 | 局部复用：[game-feel-juice-opt](../../game-feel-juice-opt/SKILL.md)（受击特效与 WCAG 闪屏红线）、[atmospheric-micro-experience](../../atmospheric-micro-experience/SKILL.md)（天气与焦点静默保护）、[game-art-2d-pipeline](../../game-art-2d-pipeline/SKILL.md)（多时段地标对齐）、[web-game-perf-mobile-opt](../../web-game-perf-mobile-opt/SKILL.md)（着色器预热与 GPU 耗时） | **明确技能缺口**：尚无专职**游戏光影、着色器、天气与特效分级预算**的工艺技能；本维度须先做同场景高低档效果与帧耗对照。 |
| 6 | **镜头与运镜** | 跟随阻尼、预瞄、障碍遮挡避让与平滑回位、视差与转场 | 局部复用：[reference-video-to-threejs](../../reference-video-to-threejs/SKILL.md)（短片运镜重建）、[game-feel-juice-opt](../../game-feel-juice-opt/SKILL.md)（镜头抖动与微推）、[web-game-perf-mobile-opt](../../web-game-perf-mobile-opt/SKILL.md)（横竖屏构图防裁切） | **明确技能缺口**：尚无专职**游戏镜头控制与运镜**工艺技能（跟随阻尼、死区、遮挡避让回位、多目标取景）；须以固定场景录屏／逐帧条带配合真人晕动复核。 |
| 7 | **关卡与成长** | 目标递进、锯齿难度节奏、防软锁、奖励解锁与存档续玩 | [game-mechanics-balance-opt](../../game-mechanics-balance-opt/SKILL.md)（控制器实测、锯齿节拍表、可达性防软锁、蒙特卡洛机器人、章节演化与次日循环）、[falsifiable-design-loop](../../falsifiable-design-loop/SKILL.md) | **轻微缺口**：节奏与数值平衡覆盖充分；跨局解锁与存档续玩闭环需联动第 11 维（游戏工程）联合验收。 |
| 8 | **游戏 UI** | 局内 HUD、信息可读性、可触控背包／冷却、暂停、结算与商店 | [game-art-2d-pipeline](../../game-art-2d-pipeline/SKILL.md)（9-slice 装饰框件）、[screen-motion-qa](../../screen-motion-qa/SKILL.md)（独立画面动效评审与 S05 可访问性）、[web-game-perf-mobile-opt](../../web-game-perf-mobile-opt/SKILL.md)（5 视口与 `>= 44×44 px` 触控热区）、[design-translator](../../design-translator/SKILL.md)；按需参考 [ui-draft-pipeline](../../ui-draft-pipeline/SKILL.md) / [app-design-pipeline](../../app-design-pipeline/SKILL.md) | **局部缺口**：`ui-draft-pipeline` 与 `app-design-pipeline` 偏重 App／工具界面，缺少专职**游戏局内 HUD、叙事化界面与触控背包／商店流**的工艺技能；启用时切勿把 App 排版模板硬套进游戏画面。 |
| 9 | **互动叙事与绘本** | 角色对白、章节推进、分支选择、章节回看与断点续读 | [interactive-picture-book](../../interactive-picture-book/SKILL.md)（3–6 岁无输赢离线睡前互动绘本品类配方）、[atmospheric-micro-experience](../../atmospheric-micro-experience/SKILL.md)（静谧微体验品类配方） | **局部缺口**：`interactive-picture-book` 强限定 3–6 岁无输赢睡前题材；通用游戏的**分支对话、章节回看与断点续读**尚无专用工艺或配方技能。 |
| 10 | **音效与音乐** | 动作拟音、环境声、总线混音、响度规范与自适应分层配乐 | [game-audio-soundscape](../../game-audio-soundscape/SKILL.md)（混音总线、网页 `-18 LUFS` / 桌面 `-24 LUFS`、`MusicDuck`、多变体 SFX、过零无缝循环、纵向／横向自适应分轨、`pointerup` 解锁）、[design-translator](../../design-translator/SKILL.md) | **无技能缺口**：方法与工程链路完备；最终织体平衡、情绪贴合与外放听感必须由真人耳机／手机外放听审裁定。 |
| 11 | **游戏工程** | 弱网分包加载、60/144 Hz 稳定、零 GC、存档迁移、多端输入与真机交付 | [web-game-perf-mobile-opt](../../web-game-perf-mobile-opt/SKILL.md)（模拟手机 3× DPR / 4× CPU 剖析、零 GC、着色器预热、流式首屏预算、5 视口）、[devin-test-machine](../../devin-test-machine/SKILL.md)（云端真 GPU / WebKit / macOS 执行设施）、[game-release-playtest](../../game-release-playtest/SKILL.md)（生产包独立 AI 盲测） | **局部缺口**：缺少专职**存档结构迁移、云端／本地冲突合并与弱网分包回退**的工艺技能；涉及存档变更须单独做新旧档、断网重连与两次刷新回归。 |

---

## 2. 跨阶段配合机制（在 11 维精修中的协作位置）

| 角色类别 | 技能 | 在 11 维精修中的职责 |
| --- | --- | --- |
| **A · 判断与决策（军师）** | [on-contradiction](../../on-contradiction/SKILL.md) | **第 1 步核心**：从一手事实辨别当前制约全局的主要矛盾，决定下一轮攻哪一维。 |
| | [design-translator](../../design-translator/SKILL.md) | **第 4 步高频**：把用户的口语化感受反馈（如“太挤”“动画太硬”“没生活气”）翻译成具体修改动作与 1–3 个可观察检查点。 |
| | [on-practice](../../on-practice/SKILL.md) | **第 5 步核心**：用真实运行与真人结果检验预期，依据结果修正判断或判断经验能否复用。 |
| | [task-orchestrator](../../task-orchestrator/SKILL.md) | 评估任务留主线程还是合理拆给独立代理，守住最小写权与结果由主线程验收。 |
| | [decision-flow](../../decision-flow/SKILL.md) | 多方协作或拆分任务时，区分可合看的普通进展与必须在决策前直达的重大异议。 |
| **B · 生命周期工作流（总包工头）** | [capability-delivery](../../capability-delivery/SKILL.md) | 跨阶段研发工作流：从整体目标与能力实效组织研究、设计、实施、评审与实际使用检验，追查拆分后是否真正办成事。 |
| | [falsifiable-design-loop](../../falsifiable-design-loop/SKILL.md) | 将主观体验、手感或平衡声明转为正反例、固定回放与跨模型视觉／遥测核对闭环。 |
| | [product-loop](../../product-loop/SKILL.md) | 当问题跨轮反复、越修阻力越大时，判断该回到落实层、设计层还是需求／宪章层，并维持仓内单事实源。 |

---

## 3. 共享技能库 `agent-skills` 按 6 类职责完整清册（全部 25 项）

本仓按技能的**最终职责**分为 **6 类**：只有 **B 类（4 项）** 定义多阶段推进与回退循环；其余技能各司其职，不越权接管产品流程。所有显式技能仅在用户点名或第 3 步拍板批准后启用。

### A · 判断与决策（军师，5 个）
只给判断、解释、指令或执行／信息路由选择，不拥有后续阶段推进权。

| # | 技能名 | 触发方式 | 核心能力 | 边界说明 |
| --- | --- | --- | --- | --- |
| 1 | [on-contradiction](../../on-contradiction/SKILL.md) | 自动 / 显式 | 《矛盾论》：辨别主要矛盾、主导方面与转化条件 | 风格与技术中立；不授予行动权限 |
| 2 | [on-practice](../../on-practice/SKILL.md) | 自动 / 显式 | 《实践论》：以实践结果检验预期、修正做法与迁移边界 | 风格与技术中立；保留只读要求 |
| 3 | [design-translator](../../design-translator/SKILL.md) | 自动 / 显式 | 将硬件／App／游戏口语反馈转成可执行设计指令与检查点 | 禁止把示例风格或技术栈移植到目标项目 |
| 4 | [task-orchestrator](../../task-orchestrator/SKILL.md) | 自动（轻量） | 委托决策点火、角色与运行通道选择 | 仅提供分工选项，不扩权 |
| 5 | [decision-flow](../../decision-flow/SKILL.md) | 显式 | 多方协作时按决定受影响的时间分流普通进展与重大异议 | 不新建审批或岗位，不越权发送 |

### B · 生命周期工作流（总包工头，4 个）
仓库中仅有的 4 个真正多阶段工作流，明确规定进入、继续、回退与结束规则。

| # | 技能名 | 触发方式 | 核心能力 | 边界说明 |
| --- | --- | --- | --- | --- |
| 6 | [capability-delivery](../../capability-delivery/SKILL.md) | 显式 | 研发工作流：从目标和实效选题，组织研究、设计、实施与评审，按实际结果决定下一步 | 不替授权方变更目标或替代签收授权 |
| 7 | [product-loop](../../product-loop/SKILL.md) | 显式 | 产品仓文档与规划整改（五阶段推进、单事实源、问题按根源往上回） | 文档与规划治理，不规定具体视觉或引擎 |
| 8 | [falsifiable-design-loop](../../falsifiable-design-loop/SKILL.md) | 显式 | 主观设计／调优／视觉声明 → 假设 → 反证 → 回放 → 跨模型审计闭环 | 风格中立；面向需要可证伪验收的迭代 |
| 9 | [game-polish-pipeline](../SKILL.md) | 显式 | Demo 后 11 维动态精修总流程（主矛盾选维 → 参考与技能匹配 → 用户拍板 → 单项精修 → 实操与真人退场） | 风格、引擎与平台中立的游戏精修总编排 |

### C · 专项工艺（单项师傅，11 个）
生产或优化明确的专业对象，验收标准独立于完整作品品类。

| # | 子类 | 技能名 | 触发方式 | 核心能力 | 适用范围 |
| --- | --- | --- | --- | --- | --- |
| 10 | 游戏工艺 | [game-art-2d-pipeline](../../game-art-2d-pipeline/SKILL.md) | 显式 | 2D 美术圣经、单一种子派生、真透明去溢色、3×3 瓦片、视差层、9-slice UI | 2D 位图／像素工程质检；具体画风由项目拍板锁定 |
| 11 | 游戏工艺 | [sprite-animation-pipeline](../../sprite-animation-pipeline/SKILL.md) | 显式 | 为已上线 2D 网页游戏角色补短动作条带（单图整条、不动锚点对齐、逐格核对） | 仅限 2D 网页短精灵条带，不用于 3D 或复杂状态机 |
| 12 | 游戏工艺 | [tripo-3d-web-pipeline](../../tripo-3d-web-pipeline/SKILL.md) | 显式 | 先设定图后图生 3D（Tripo MCP）+ CC0 道具 + Blender 无头规范化 + Draco/Meshopt 压缩 | Web 3D（Three.js/WebGL）商用 GLB 与体积预算 |
| 13 | 游戏工艺 | [game-audio-soundscape](../../game-audio-soundscape/SKILL.md) | 显式 | 命名总线混音、`-18/-24 LUFS` 响度、`MusicDuck`、多变体 SFX、无缝循环、自适应分轨 | 网页／跨端商用音频工程；音乐风格由项目自定 |
| 14 | 游戏工艺 | [game-feel-juice-opt](../../game-feel-juice-opt/SKILL.md) | 显式 | 分级反馈、实时 Trauma² 抖动、ID 守卫顿帧、归位形变、输入缓冲、WCAG 光敏保护 | 通用手感工程基准；不适用于无打击感静谧微体验 |
| 15 | 游戏工艺 | [game-mechanics-balance-opt](../../game-mechanics-balance-opt/SKILL.md) | 显式 | 控制器无头实测、锯齿节奏表、防软锁可达图、蒙特卡洛平衡机器人、次日留存循环 | 引擎与画风中立；聚焦机制、节奏与数值可证伪性 |
| 16 | 游戏工艺 | [web-game-perf-mobile-opt](../../web-game-perf-mobile-opt/SKILL.md) | 显式 | 16.67 ms 帧预算、模拟手机剖析、零 GC 对象池、着色器预热、高刷解耦、流式首屏与 5 视口触控 | 网页／移动端性能与触控工程 |
| 17 | App / UI 工艺 | [ui-draft-pipeline](../../ui-draft-pipeline/SKILL.md) | 显式 | 0→1 界面起稿（语义 `DESIGN.md`、题材与反线框双审、令牌实现、双视口去噪自审） | 偏 App／工具界面，不硬套游戏局内画面 |
| 18 | App / UI 工艺 | [app-design-pipeline](../../app-design-pipeline/SKILL.md) | 显式 | 已有 App 页面多方向出图重设计、盲评与 `design-qa` 清零 | 面向 App 页面，不用于游戏场景或角色美术 |
| 19 | 跨界转换工艺 | [reference-video-to-threejs](../../reference-video-to-threejs/SKILL.md) | 显式 | 从参考短片重建受限视角的 Three.js 实时场景与同时间双栏抽帧对照 | 限定 Three.js 与短片镜头复刻场景 |
| 20 | 跨界转换工艺 | [concept-to-print](../../concept-to-print/SKILL.md) | 显式 | 已批准硬件外观概念图到可打印 3D 模型与工程图 | 硬件专属，非游戏研发技能 |

### D · 品类配方（固定模板，2 个）
规定完整终端体验的成立条件与受众／规则形态。

| # | 技能名 | 触发方式 | 核心能力 | 品类硬边界 |
| --- | --- | --- | --- | --- |
| 21 | [atmospheric-micro-experience](../../atmospheric-micro-experience/SKILL.md) | 显式 | 无分数、无仪表盘的交互式氛围微体验（零 HUD、误触保轻语、焦点静默、藏而后显） | 仅限非游戏化氛围微景观，禁用在常规胜负数值游戏 |
| 22 | [interactive-picture-book](../../interactive-picture-book/SKILL.md) | 显式 | 把参考帖／视频做成 3–6 岁竖屏离线互动绘本（无输赢、光圈提示、八音盒、字体子集检查） | 仅限 3–6 岁睡前互动绘本 |

### E · 独立验收（质检员，2 个）
输入已有实现，按独立标准输出缺陷／偏差／通过结论，不承担制作修复。

| # | 技能名 | 触发方式 | 核心能力 | 边界说明 |
| --- | --- | --- | --- | --- |
| 23 | [screen-motion-qa](../../screen-motion-qa/SKILL.md) | 显式 | 固定状态同框静帧、动效逐帧条带独立评审与 S05 Web 交互可访问性检查 | 只审不改；真机与审美终审归人 |
| 24 | [game-release-playtest](../../game-release-playtest/SKILL.md) | 显式 | 独立 AI 代理按真实键鼠触控盲测网页游戏生产包（可注入缺陷校准） | 补充确定性冒烟测试；**不替代真人试玩** |

### F · 执行设施（后勤，1 个）
换掉被测产品与标准仍原样提供运行环境与结果回收，自身不定义产品质量。

| # | 技能名 | 触发方式 | 核心能力 | 边界说明 |
| --- | --- | --- | --- | --- |
| 25 | [devin-test-machine](../../devin-test-machine/SKILL.md) | 显式 | 借一次性云端测试机（macOS 真 GPU / WebKit / Ubuntu / Windows）仅传构建产物跑远端验证 | 仅作只读远端验证环境，不传源码与凭证，不改仓库 |

---

## 4. 与产品仓本地生命周期技能的分工边界

- **共享 `agent-skills`（本仓，25 项）**负责跨游戏、跨仓库可复用的工作方法，统一按 **6 类职责** 组织，并支持通过 `scripts/install.py --profile` 按场景按需安装，避免无关品类的技能污染上下文。
- **产品仓本地技能（project-local lifecycle skills）**仅承载与该仓库治理耦合的环节：立项筛选前提、各来源品类调研、项目定义、核心 Demo 组织、真人定性试玩记录、目标分发平台发行授权门禁与项目复盘。产品仓不复制本仓方法正文，统一引用本仓链接。
