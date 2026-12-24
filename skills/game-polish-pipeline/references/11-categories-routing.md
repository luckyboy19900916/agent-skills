# 11 类游戏参考与资源选择

先按[技能正文](../SKILL.md)判断本轮范围。01、02、03、07 用实例和反例提炼指导思想。04、05、06、08、09、10、11 只交优秀案例与 AI 技术参照。问题用来选对证据，不要求逐题展开设计。

## 1. 按大类交接

| # | 分类 | 观察玩家的哪个选择 | 默认交付 | 最值得留下的内容 |
| --- | --- | --- | --- | --- |
| 1 | **核心玩法** | 按[游戏三问](../SKILL.md)看整局的选择与后果，核对最高目标和已验证的玩法。 | 指导思想 | 一次完整游玩，比较删去关键选择的代价 |
| 2 | **操作与手感** | 亲手做哪个动作，反馈好到让人想再来一次？ 临时改主意时，怎样让玩家始终掌握主动，尤其在有辅助或搭档时？ | 指导思想 | 让人愿意重复的动作和临时改主意的余地 |
| 3 | **角色与动画** | 角色自己在意什么？离开文字介绍，玩家怎样从行动中看懂并回应它？ | 指导思想 | 角色自己的意愿如何影响玩家的选择 |
| 4 | **场景与世界** | 怎样从游玩画面认出本作？AI 能让哪种独特表现变得可行？ | 案例与 AI 技术参照 | 同视角实景图与创作过程。看空间能否读懂，静帧不能证明动作可控 |
| 5 | **光影与特效** | 哪一瞬间，光影能帮玩家更早看懂局势？ 哪一个结果值得放大，最热闹时仍要看清什么？ | 案例与 AI 技术参照 | 连续变化前后的画面。对照 AI 动效和简单效果的遮挡 |
| 6 | **镜头与运镜** | 玩家做决定前，哪些对象和退路必须同时看见？ 突然反向或换目标时，镜头要守住哪个空间参照？ | 案例与 AI 技术参照 | 同一选择的实录与预演。看转向时丢了哪个目标 |
| 7 | **关卡与成长** | 哪次受挫让人想换打法？精通、通关之后，玩家自己还想做什么，或为何就此收束？ | 指导思想 | 第一次换打法的原因，以及精通后主动回来或满足离开的理由 |
| 8 | **游戏 UI** | 做决定的那一刻，玩家最需要知道什么？ 结果出乎意料时，怎样看懂原因并找回主动权？ | 案例与 AI 技术参照 | 一次操作前后的界面。看提示能否消除误读，能否少画一层 |
| 9 | **互动叙事与绘本** | 哪次亲手做的选择值得玩家讲给别人听？ 作品怎样回应这次选择，省掉叙述还会失去什么？ | 案例与 AI 技术参照 | 作品中一个亲手触发的回应。对照生成演出和留白 |
| 10 | **音效与音乐** | 眼睛顾不过来时，声音能帮玩家判断什么？ 哪段声音让玩家记住自己的行动，何时安静更好？ | 案例与 AI 技术参照 | 可听的动作与声响对照。看 AI 拟音适合哪种接触，何时应当安静 |
| 11 | **游戏工程** | 在目标设备和不利条件下，玩家最不能失去哪一刻？ 中断、重返或版本更替后，哪份进展或结果必须仍然可信？ | 案例与 AI 技术参照 | 目标平台官方要求、真实故障和可复核的 AI 排查案例。分清自动检查与真机证据 |

**参照写法**　把成品或作者原帖链接落到某个操作、图号、原声或时间点，说明借哪一处、哪一点不能照搬。AI 参照给可核查的项目、演示或官方资料，指出比现成办法多做到了什么、尚未证明什么。没有优势可以舍弃。有合适的图、视频或音频就给可打开的出处，不为凑齐形式生成资产。X 资料用原帖直链。

**写入位置**　确认的产品取舍只进项目权威，证据和可换的办法放[状态页分表](repo-table-template.md)或已有参照库。只要案例时在允许的交付位置给案例即可，不补创作方案。

<details>
<summary>获准实施后再查专项技能与缺口</summary>

按[实施指引](implementation.md)核对本机可用技能。参数仅作示例，显式技能须由用户选用。

| 类别 | 相关技能 | 能力缺口与补证提示 |
| --- | --- | --- |
| 01 核心玩法 | [game-mechanics-balance-opt](../../game-mechanics-balance-opt/SKILL.md)、[falsifiable-design-loop](../../falsifiable-design-loop/SKILL.md)、[on-practice](../../on-practice/SKILL.md)、[design-translator](../../design-translator/SKILL.md) | **低缺口**：数值平衡与可反证验证覆盖完整；参考案例仍需补齐含胜负、重试与策略变化的完整单局对照（具体玩法原型配合项目本地 Demo 流程）。 |
| 02 操作与手感 | [game-feel-juice-opt](../../game-feel-juice-opt/SKILL.md)、[design-translator](../../design-translator/SKILL.md)、[falsifiable-design-loop](../../falsifiable-design-loop/SKILL.md) | **无技能缺口**：`game-feel-juice-opt` 覆盖分级反馈、实时 Trauma 抖动、防重叠顿帧与光敏红线；最终手感必须由真人实机裁定。 |
| 03 角色与动画 | [sprite-animation-pipeline](../../sprite-animation-pipeline/SKILL.md)（已有 2D 角色短动作条带）、[game-art-2d-pipeline](../../game-art-2d-pipeline/SKILL.md)（2D 种子图与静态资产）、[tripo-3d-web-pipeline](../../tripo-3d-web-pipeline/SKILL.md)（3D 建模／绑骨／动作重定向）、[design-translator](../../design-translator/SKILL.md) | **明确技能缺口**：缺少针对 **2D/3D 角色可打断动作状态机与动画混合**（待机/跑跳/受击/落地连续衔接、2D 骨骼绑定）的专用工艺技能；后续实施时按需用参考视频与原型补证。 |
| 04 场景与世界 | [game-art-2d-pipeline](../../game-art-2d-pipeline/SKILL.md)（3×3 无缝瓦片、视差层）、[tripo-3d-web-pipeline](../../tripo-3d-web-pipeline/SKILL.md)（3D 场景与 CC0 道具）、[atmospheric-micro-experience](../../atmospheric-micro-experience/SKILL.md)（无 HUD 氛围品类配方）、[reference-video-to-threejs](../../reference-video-to-threejs/SKILL.md)（参考短片 Three.js 重建）、[design-translator](../../design-translator/SKILL.md) | **局部缺口**：同一视角比对概念与实玩，标明角色动作、可变布局或跨设备表现中仍缺的证据。后续实施按风险补验。 |
| 05 光影与特效 | 局部复用：[game-feel-juice-opt](../../game-feel-juice-opt/SKILL.md)（受击特效与 WCAG 闪屏红线）、[atmospheric-micro-experience](../../atmospheric-micro-experience/SKILL.md)（天气与焦点静默保护）、[game-art-2d-pipeline](../../game-art-2d-pipeline/SKILL.md)（多时段地标对齐）、[web-game-perf-mobile-opt](../../web-game-perf-mobile-opt/SKILL.md)（着色器预热与 GPU 耗时） | **明确技能缺口**：尚无专职**游戏光影、着色器、天气与特效分级预算**的工艺技能；本维度须先做同场景高低档效果与帧耗对照。 |
| 06 镜头与运镜 | 局部复用：[reference-video-to-threejs](../../reference-video-to-threejs/SKILL.md)（短片运镜重建）、[game-feel-juice-opt](../../game-feel-juice-opt/SKILL.md)（镜头抖动与微推）、[web-game-perf-mobile-opt](../../web-game-perf-mobile-opt/SKILL.md)（横竖屏构图防裁切） | **明确技能缺口**：尚无专职**游戏镜头控制与运镜**工艺技能（跟随阻尼、死区、遮挡避让回位、多目标取景）；须以固定场景录屏／逐帧条带配合真人晕动复核。 |
| 07 关卡与成长 | [game-mechanics-balance-opt](../../game-mechanics-balance-opt/SKILL.md)（控制器实测、锯齿节拍表、可达性防软锁、蒙特卡洛机器人、章节演化与次日循环）、[falsifiable-design-loop](../../falsifiable-design-loop/SKILL.md) | **轻微缺口**：节奏与数值平衡覆盖充分；跨局解锁与存档续玩闭环需联动第 11 维（游戏工程）联合验收。 |
| 08 游戏 UI | [game-art-2d-pipeline](../../game-art-2d-pipeline/SKILL.md)（9-slice 装饰框件）、[screen-motion-qa](../../screen-motion-qa/SKILL.md)（独立画面动效评审与 S05 可访问性）、[web-game-perf-mobile-opt](../../web-game-perf-mobile-opt/SKILL.md)（5 视口与 `>= 44×44 px` 触控热区）、[design-translator](../../design-translator/SKILL.md)；按需参考 [ui-draft-pipeline](../../ui-draft-pipeline/SKILL.md) / [app-design-pipeline](../../app-design-pipeline/SKILL.md) | **局部缺口**：`ui-draft-pipeline` 与 `app-design-pipeline` 偏重 App／工具界面，缺少专职**游戏局内 HUD、叙事化界面与触控背包／商店流**的工艺技能；启用时切勿把 App 排版模板硬套进游戏画面。 |
| 09 互动叙事与绘本 | [interactive-picture-book](../../interactive-picture-book/SKILL.md)（3–6 岁无输赢离线睡前互动绘本品类配方）、[atmospheric-micro-experience](../../atmospheric-micro-experience/SKILL.md)（静谧微体验品类配方） | **局部缺口**：`interactive-picture-book` 强限定 3–6 岁无输赢睡前题材；通用游戏的**分支对话、章节回看与断点续读**尚无专用工艺或配方技能。 |
| 10 音效与音乐 | [game-audio-soundscape](../../game-audio-soundscape/SKILL.md)（混音总线、网页 `-18 LUFS` / 桌面 `-24 LUFS`、`MusicDuck`、多变体 SFX、过零无缝循环、纵向／横向自适应分轨、`pointerup` 解锁）、[design-translator](../../design-translator/SKILL.md) | **无技能缺口**：方法与工程链路完备；最终织体平衡、情绪贴合与外放听感必须由真人耳机／手机外放听审裁定。 |
| 11 游戏工程 | [web-game-perf-mobile-opt](../../web-game-perf-mobile-opt/SKILL.md)（模拟手机 3× DPR / 4× CPU 剖析、零 GC、着色器预热、流式首屏预算、5 视口）、[devin-test-machine](../../devin-test-machine/SKILL.md)（云端真 GPU / WebKit / macOS 执行设施）、[game-release-playtest](../../game-release-playtest/SKILL.md)（生产包独立 AI 盲测） | **局部缺口**：缺少专职**存档结构迁移、云端／本地冲突合并与弱网分包回退**的工艺技能；涉及存档变更须单独做新旧档、断网重连与两次刷新回归。 |

</details>

## 2. 跨阶段配合机制（在 11 维精修中的协作位置）

| 角色类别 | 技能 | 在 11 维精修中的职责 |
| --- | --- | --- |
| **A · 判断与决策（军师）** | [on-contradiction](../../on-contradiction/SKILL.md) | **第 1 步核心**：从一手事实辨别当前制约全局的主要矛盾，首次选类或本类结束时推荐下一项。 |
| | [design-translator](../../design-translator/SKILL.md) | **后续实施**：把用户的口语化感受反馈（如“太挤”“动画太硬”“没生活气”）翻译成具体修改动作与 1–3 个可观察检查点。 |
| | [on-practice](../../on-practice/SKILL.md) | **实物复验**：用真实运行与真人结果检验预期，依据结果修正判断或判断经验能否复用。 |
| | [task-orchestrator](../../task-orchestrator/SKILL.md) | 评估任务留主线程还是合理拆给独立代理，守住最小写权与结果由主线程验收。 |
| | [decision-flow](../../decision-flow/SKILL.md) | 多方协作或拆分任务时，区分可合看的普通进展与必须在决策前直达的重大异议。 |
| **B · 生命周期工作流（总包工头）** | [capability-delivery](../../capability-delivery/SKILL.md) | 跨阶段研发工作流：从整体目标与能力实效组织研究、设计、实施、评审与实际使用检验，追查拆分后是否真正办成事。 |
| | [falsifiable-design-loop](../../falsifiable-design-loop/SKILL.md) | 将主观体验、手感或平衡声明转为正反例、固定回放与跨模型视觉／遥测核对闭环。 |
| | [product-loop](../../product-loop/SKILL.md) | 当问题跨轮反复、越修阻力越大时，判断该回到落实层、设计层还是需求／宪章层，并维持仓内单事实源。 |
