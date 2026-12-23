# 11 类游戏参考与资源选择

配合[第 2 步](../SKILL.md)使用。类别与[两级评分表](repo-table-template.md)逐项对应。资源与工具列仅供后续实施任务查阅。第 2 步只定方向。每个候选方向都要附实际案例、一手出处和可行性依据。使用 X 资料时保留对应 X 原帖直链。优先查项目已有的 X Demo 索引和用户收藏。

各类先按第 2 步核对同类成品、AI 改变的制作环节和实际体验差距。优先近期作者原帖、制作拆解与可操作版本。经典作品可作质量参照。没有实测时注明依据范围。

定方向时只看本类的核心问题。把两问换成本作的一次具体选择，保留能左右取舍的证据。01 沿用游戏三问，03、04 的两问见主文。

后两列只供获准实施后查阅，参数示例不构成本轮要求。届时核对可用技能，用户选用后再调用显式技能。

## 1. 11 维游戏打磨分类 -> 共享技能匹配与缺口

| # | 分类 | 定方向要回答的问题 | 匹配共享技能（`agent-skills`） | 能力缺口与补证提示 |
| --- | --- | --- | --- | --- |
| 1 | **核心玩法** | 按[游戏三问](../SKILL.md)沿一次完整游玩审视选择、后果和再玩理由，保住已验证核心。现版对照与局部实验见[实施指引](implementation.md) | [game-mechanics-balance-opt](../../game-mechanics-balance-opt/SKILL.md)、[falsifiable-design-loop](../../falsifiable-design-loop/SKILL.md)、[on-practice](../../on-practice/SKILL.md)、[design-translator](../../design-translator/SKILL.md) | **低缺口**：数值平衡与可反证验证覆盖完整；参考案例仍需补齐含胜负、重试与策略变化的完整单局对照（具体玩法原型配合项目本地 Demo 流程）。 |
| 2 | **操作与手感** | 亲手做哪个动作，反馈好到让人想再来一次？ 临时改主意时，怎样让玩家始终掌握主动，尤其在有辅助或搭档时？ | [game-feel-juice-opt](../../game-feel-juice-opt/SKILL.md)、[design-translator](../../design-translator/SKILL.md)、[falsifiable-design-loop](../../falsifiable-design-loop/SKILL.md) | **无技能缺口**：`game-feel-juice-opt` 覆盖分级反馈、实时 Trauma 抖动、防重叠顿帧与光敏红线；最终手感必须由真人实机裁定。 |
| 3 | **角色与动画** | [人设与如何表现](../SKILL.md)。用局内选择区分角色意愿与玩家指令，检查在游玩视角下可能的误读 | [sprite-animation-pipeline](../../sprite-animation-pipeline/SKILL.md)（已有 2D 角色短动作条带）、[game-art-2d-pipeline](../../game-art-2d-pipeline/SKILL.md)（2D 种子图与静态资产）、[tripo-3d-web-pipeline](../../tripo-3d-web-pipeline/SKILL.md)（3D 建模／绑骨／动作重定向）、[design-translator](../../design-translator/SKILL.md) | **明确技能缺口**：缺少针对 **2D/3D 角色可打断动作状态机与动画混合**（待机/跑跳/受击/落地连续衔接、2D 骨骼绑定）的专用工艺技能；后续实施时按需用参考视频与原型补证。 |
| 4 | **场景与世界** | [用世界表现 01 的独特玩法，用 AI 突破传统美术的限制](../SKILL.md)。联看 03、05、06、08，在游玩视角核对构图、遮挡和视觉层次 | [game-art-2d-pipeline](../../game-art-2d-pipeline/SKILL.md)（3×3 无缝瓦片、视差层）、[tripo-3d-web-pipeline](../../tripo-3d-web-pipeline/SKILL.md)（3D 场景与 CC0 道具）、[atmospheric-micro-experience](../../atmospheric-micro-experience/SKILL.md)（无 HUD 氛围品类配方）、[reference-video-to-threejs](../../reference-video-to-threejs/SKILL.md)（参考短片 Three.js 重建）、[design-translator](../../design-translator/SKILL.md) | **局部缺口**：同一视角比对概念与实玩，标明角色动作、可变布局或跨设备表现中仍缺的证据。后续实施按风险补验。 |
| 5 | **光影与特效** | 哪一瞬间，光影能帮玩家更早看懂局势？ 哪一个结果值得放大，最热闹时仍要看清什么？ | 局部复用：[game-feel-juice-opt](../../game-feel-juice-opt/SKILL.md)（受击特效与 WCAG 闪屏红线）、[atmospheric-micro-experience](../../atmospheric-micro-experience/SKILL.md)（天气与焦点静默保护）、[game-art-2d-pipeline](../../game-art-2d-pipeline/SKILL.md)（多时段地标对齐）、[web-game-perf-mobile-opt](../../web-game-perf-mobile-opt/SKILL.md)（着色器预热与 GPU 耗时） | **明确技能缺口**：尚无专职**游戏光影、着色器、天气与特效分级预算**的工艺技能；本维度须先做同场景高低档效果与帧耗对照。 |
| 6 | **镜头与运镜** | 玩家做决定前，哪些对象和退路必须同时看见？ 突然反向或换目标时，镜头要守住哪个空间参照？ | 局部复用：[reference-video-to-threejs](../../reference-video-to-threejs/SKILL.md)（短片运镜重建）、[game-feel-juice-opt](../../game-feel-juice-opt/SKILL.md)（镜头抖动与微推）、[web-game-perf-mobile-opt](../../web-game-perf-mobile-opt/SKILL.md)（横竖屏构图防裁切） | **明确技能缺口**：尚无专职**游戏镜头控制与运镜**工艺技能（跟随阻尼、死区、遮挡避让回位、多目标取景）；须以固定场景录屏／逐帧条带配合真人晕动复核。 |
| 7 | **关卡与成长** | 哪一次变化让玩家发现自己会了新本事，失败后想换什么做法？ 过关后还想解什么新问题，还是就此收束更好？ | [game-mechanics-balance-opt](../../game-mechanics-balance-opt/SKILL.md)（控制器实测、锯齿节拍表、可达性防软锁、蒙特卡洛机器人、章节演化与次日循环）、[falsifiable-design-loop](../../falsifiable-design-loop/SKILL.md) | **轻微缺口**：节奏与数值平衡覆盖充分；跨局解锁与存档续玩闭环需联动第 11 维（游戏工程）联合验收。 |
| 8 | **游戏 UI** | 做决定的那一刻，玩家最需要知道什么？ 结果出乎意料时，怎样看懂原因并找回主动权？ | [game-art-2d-pipeline](../../game-art-2d-pipeline/SKILL.md)（9-slice 装饰框件）、[screen-motion-qa](../../screen-motion-qa/SKILL.md)（独立画面动效评审与 S05 可访问性）、[web-game-perf-mobile-opt](../../web-game-perf-mobile-opt/SKILL.md)（5 视口与 `>= 44×44 px` 触控热区）、[design-translator](../../design-translator/SKILL.md)；按需参考 [ui-draft-pipeline](../../ui-draft-pipeline/SKILL.md) / [app-design-pipeline](../../app-design-pipeline/SKILL.md) | **局部缺口**：`ui-draft-pipeline` 与 `app-design-pipeline` 偏重 App／工具界面，缺少专职**游戏局内 HUD、叙事化界面与触控背包／商店流**的工艺技能；启用时切勿把 App 排版模板硬套进游戏画面。 |
| 9 | **互动叙事与绘本** | 哪次亲手做的选择值得玩家讲给别人听？ 作品怎样回应这次选择，省掉叙述还会失去什么？ | [interactive-picture-book](../../interactive-picture-book/SKILL.md)（3–6 岁无输赢离线睡前互动绘本品类配方）、[atmospheric-micro-experience](../../atmospheric-micro-experience/SKILL.md)（静谧微体验品类配方） | **局部缺口**：`interactive-picture-book` 强限定 3–6 岁无输赢睡前题材；通用游戏的**分支对话、章节回看与断点续读**尚无专用工艺或配方技能。 |
| 10 | **音效与音乐** | 眼睛顾不过来时，声音能帮玩家判断什么？ 哪段声音让玩家记住自己的行动，何时安静更好？ | [game-audio-soundscape](../../game-audio-soundscape/SKILL.md)（混音总线、网页 `-18 LUFS` / 桌面 `-24 LUFS`、`MusicDuck`、多变体 SFX、过零无缝循环、纵向／横向自适应分轨、`pointerup` 解锁）、[design-translator](../../design-translator/SKILL.md) | **无技能缺口**：方法与工程链路完备；最终织体平衡、情绪贴合与外放听感必须由真人耳机／手机外放听审裁定。 |
| 11 | **游戏工程** | 在目标设备和不利条件下，玩家最不能失去哪一刻？ 中断、重返或版本更替后，哪份进展或结果必须仍然可信？ | [web-game-perf-mobile-opt](../../web-game-perf-mobile-opt/SKILL.md)（模拟手机 3× DPR / 4× CPU 剖析、零 GC、着色器预热、流式首屏预算、5 视口）、[devin-test-machine](../../devin-test-machine/SKILL.md)（云端真 GPU / WebKit / macOS 执行设施）、[game-release-playtest](../../game-release-playtest/SKILL.md)（生产包独立 AI 盲测） | **局部缺口**：缺少专职**存档结构迁移、云端／本地冲突合并与弱网分包回退**的工艺技能；涉及存档变更须单独做新旧档、断网重连与两次刷新回归。 |

---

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

## 3. 与产品仓的分工

立项阶段先定方向与标准，后续实施轮以可玩版本验证。项目沿用自己的立项、核心原型、试玩记录与发布流程。在已有进度页记录主类、确认的参考链接和资源、预期体验、本轮版本与证据、待验项及下一步。新会话从这里继续，无需复制全库清单。
