# 12 类 App 开发与打磨技能及参考路由表

本文档服务于 [app-polish-pipeline](../SKILL.md) 第 2 步（参照与专业技能匹配），按 **12 个具体 App 大类（`01–07` 全 App 通用，`08–12` 审美／视听／角色按需启用）** 提供产品无关的参考方式、共享技能映射、冲突禁令与明确技能缺口。

第 2 步只定方向。每个候选方向都要附实际案例、对应 X 原帖直链和可行性依据，说明哪些经验适用、哪些仍待验。05 可收集演示、素材与源码供比较，具体采用哪些工具、组件和素材留给实施轮。

各类先按第 2 步核对同类成品、AI 改变的制作环节和实际体验差距。优先近期作者原帖、制作拆解与可操作版本。经典作品可作质量参照。没有实测时注明依据范围。

---

## 1. 12 类 App 开发与打磨 -> 参照方式、共享技能与缺口

| 编号 | 大类 | 核心关注点 | 参照方式（防空壳查视频） | 匹配共享技能（`agent-skills`）与冲突／覆盖提示 | 明确技能缺口（如实标出） |
| --- | --- | --- | --- | --- | --- |
| **01** | **产品定位与核心流程** *(通用)* | 为谁解决什么、进入→进行→收尾／放手主线、不做什么、专属业务／AI／软硬件分工边界；围绕项目已验证的核心定位与用户任务做迭代，不擅自跑偏换产品方向 | 用[产品定位三问](product-positioning.md)对照现有做法与候选方案，拆同类成熟 App 实机操作 + 参考库 `X-BY-USE` App「完整产品流程」「创意交互」；**不硬找 X 炫技视频**，靠真人走通与删减验证 | [product-loop](../../product-loop/SKILL.md)（根因向上回溯、防打补丁）、[design-translator](../../design-translator/SKILL.md)、[on-contradiction](../../on-contradiction/SKILL.md)、[on-practice](../../on-practice/SKILL.md) | 缺少针对 App 核心业务流程与主线删减的专项打磨 Skill |
| **02** | **页面结构与导航** *(通用)* | 信息层级、首页与二级页、弹层／抽屉层级、返回行为、滚动位置恢复与深链 | 成熟原生 App 实机录屏 + `X-BY-USE` App「页面与导航」（库内片段偏少时勿拿无关视频凑数） | [app-design-pipeline](../../app-design-pipeline/SKILL.md)（已有页重设计）、[ui-draft-pipeline](../../ui-draft-pipeline/SKILL.md)（0→1 新页起稿）、[screen-motion-qa](../../screen-motion-qa/SKILL.md)（切页状态核对）；**冲突**：禁把 `ui-draft-pipeline` 强套零 HUD 氛围主舞台 | 缺少原生导航栈、深链与滚动位置恢复专项 Skill |
| **03** | **UI 视觉与排版** *(通用)* | 视觉层次、组件与卡片质感、字体层级与微排版、深浅色与暗室对比、多屏适配 | `X-BY-USE` App「UI 视觉设计」「数据与信息展示」+ 高品位成品 App 实机截屏 | [app-design-pipeline](../../app-design-pipeline/SKILL.md)、[ui-draft-pipeline](../../ui-draft-pipeline/SKILL.md)、[screen-motion-qa](../../screen-motion-qa/SKILL.md)、[design-translator](../../design-translator/SKILL.md)；**冲突**：同屏禁混用 `ui-draft-pipeline`（露出屏底续滚线索）与 `atmospheric-micro-experience`（全屏零 HUD）；禁把 `game-art-2d-pipeline` 9-slice 装饰框硬塞进极简 App | 缺少原生同套组件在深浅色 + 动态字号 + 禁用态下的联合验收 Skill |
| **04** | **文案与信息表达** *(通用)* | 产品语气、状态与身份防误解、空态／报错说明、多语言与长文本、读屏标签、AI 来源诚实标注 | **不查 X 视频！** 直接拿真实状态文案、多语言／超长姓名样本与系统读屏实测核对 | [design-translator](../../design-translator/SKILL.md) + [ui-draft-pipeline](../../ui-draft-pipeline/SKILL.md)（中文微排版细则）+ [screen-motion-qa 交互无障碍清单](../../screen-motion-qa/references/interaction-a11y-checklist.md)（S05 语义与读屏标签） | 缺少产品文案语气、EN/ZH/JA 截断与复数、以及原生 VoiceOver／TalkBack 朗读专项 Skill |
| **05** | **操作手感与界面动效** *(通用)* | 点按／拖拽／滑动跟手度、面板进出与切页动效、可中断反向输入、减动效降级 | 按操作手感、界面动效、场景转场、创意交互建参照库。优先近期 X 原帖、可操作 Demo 与开源项目，记录借鉴点、许可与可行性边界。可从 `X-BY-USE` 和系统手势标杆起查 | [screen-motion-qa](../../screen-motion-qa/SKILL.md)（冻结时钟逐帧条带 + S05 `prefers-reduced-motion` 即时终止）、[falsifiable-design-loop](../../falsifiable-design-loop/SKILL.md)、[design-translator](../../design-translator/SKILL.md)；**硬禁令**：**严禁对安静／日用 App 启用 `game-feel-juice-opt`**（震屏／顿帧会毁掉克制感） | 缺少原生手势物理参数（SwiftUI / RN Reanimated 弹簧与阻尼）校准 Skill |
| **06** | **记录、数据与再次使用** *(通用)* | 状态真相、本地持久化、草稿／手记／相册／计时准确、导出恢复与跨日复访承接 | **不靠 X 视频！** 拆成熟 App 复访与记录路径 + `X-BY-USE` App「数据与信息展示」「完整产品流程」+ 多日真实使用 | [falsifiable-design-loop](../../falsifiable-design-loop/SKILL.md)（状态机反证与固定回放）、[product-loop](../../product-loop/SKILL.md)（守住数据契约与上游真相） | 缺少本地存档迁移、草稿／计时状态真相核验及多日复访防疲劳验证 Skill |
| **07** | **系统能力、真机性能与合规** *(通用)* | 锁屏后台、来电／蓝牙中断、小组件／BLE 硬件、冷启帧率发热耗电、OLED 暗室、权限与素材／AI 合规 | **不靠 X 视频！** 仅按需看 `X-BY-USE` App「系统与设备能力」形态，以真机实测清单与合规核查为准 | [web-game-perf-mobile-opt](../../web-game-perf-mobile-opt/SKILL.md)（**仅复用** WebView/Canvas 渲染帧耗、DPR≤2、4× CPU `p95/p99`、`.dispose()` 与 5 视口零重叠；**忽略** CrazyGames 20 MB 门户预算与 144 Hz 游戏物理）、[devin-test-machine](../../devin-test-machine/SKILL.md)、[screen-motion-qa 远端原生运行指引](../../screen-motion-qa/references/remote-native-runs.md) + [S05 清单](../../screen-motion-qa/references/interaction-a11y-checklist.md) | 缺少原生 iOS/Android 后台音频保活、30 分钟 OLED 暗室热耗、权限被拒降级、BLE 硬件联调，以及音画／字体版权许可与商店合规核查 Skill |
| **08** | **画风定调与视觉基准** *(按需)* | 画风与美术风格、视觉表现与品质。用 AI 探索超越传统 App 的整体艺术表现，比较第一眼辨识度和长期使用感受 | 同类 App 作基线，跨媒介艺术作品作标杆。沉浸式产品加入优秀动态壁纸对照，说明借鉴和排除项 | | [game-art-2d-pipeline](../../game-art-2d-pipeline/SKILL.md)（**仅复用**单一种子图锁与色板约定；**覆盖**高饱和玩法对比度要求）、[app-design-pipeline](../../app-design-pipeline/SKILL.md)（多方向盲评定调）、[design-translator](../../design-translator/SKILL.md)；**规则**：未拍板前严禁批量产图 | 缺少面向低亮 OLED 暗室与美学／日用 App 的通用材质与光影基准 Skill |
| **09** | **场景世界与空间光影** *(按需)* | 背景／空间构图、材质、光影明暗层次、昼夜与天气变化、前景留白与手机原大可读性 | `X-BY-USE` App「情绪与氛围」+ 游戏「场景与世界」「光影与特效」（视觉参考富矿） | [atmospheric-micro-experience](../../atmospheric-micro-experience/SKILL.md)（零 HUD、焦点静默、零漂移、竖屏空间）、[game-art-2d-pipeline](../../game-art-2d-pipeline/SKILL.md)（**仅复用**真透明防溢色、`#FF00FF` 泛洪、`(0,0)` 多时段对齐、可控色板与实测坐标；**忽略**敌人剪影与 3×3 地块）、[reference-video-to-threejs](../../reference-video-to-threejs/SKILL.md)、[tripo-3d-web-pipeline](../../tripo-3d-web-pipeline/SKILL.md) | 缺少着色器／光影分层与低端机帧耗分级预算 Skill（与 `game-polish-pipeline` 共用缺口） |
| **10** | **角色设定与动作表演** *(按需)* | 人设的独特魅力，以及在实际画幅、声音与交互限制下怎样让人看出他的心思 | 优先看成功角色在普通情境中的选择，动作 Demo 只辅助判断表现力 | [sprite-animation-pipeline](../../sprite-animation-pipeline/SKILL.md)（已有 2D 短动作条带、不动锚点对齐、逐帧核对）、[game-art-2d-pipeline](../../game-art-2d-pipeline/SKILL.md)（种子图与色板）；**冲突**：`interactive-picture-book` 高亮光圈提示与 `atmospheric-micro-experience`「藏而后显」互斥，不得混用 | 缺少跨镜头多姿态造型一致性审核，以及可打断角色微表演状态机（呼吸／视线／回应）Skill |
| **11** | **镜头、转场与节奏演出** *(按需)* | 运镜视差、跨场景／跨门槛连续转场、关键仪式与时间节拍 | `X-BY-USE` 游戏「镜头与运镜」「互动叙事与绘本」+ App「交互动效」。按时间点对照原片、近期 AI 镜头和可交互 Demo | [screen-motion-qa](../../screen-motion-qa/SKILL.md)（连续逐帧条带）、[reference-video-to-threejs](../../reference-video-to-threejs/SKILL.md)（3D 镜头重建）、[falsifiable-design-loop](../../falsifiable-design-loop/SKILL.md)；**禁令**：禁整套套用 `interactive-picture-book` 或 `game-feel-juice-opt` | 缺少 2D 与跨场景连续转场及镜头调度专项 Skill |
| **12** | **音效、音乐与触感** *(按需)* | 环境声景、配乐、材质微拟音、无缝循环、静音零漏音、混音礼让与触觉反馈 | `X-BY-USE` 游戏「音效与音乐」+ App「情绪与氛围」+ 真实长段环境录音；**触感参考库几乎为空，必须真机手测** | [game-audio-soundscape](../../game-audio-soundscape/SKILL.md)（**仅复用**命名总线拓扑、平方滑块、`MusicDuck`、过零循环、速度门控静音、`pointerup` 解锁、`ebur128` 计量与真人听审分离；**必须覆盖／禁用** `-18 LUFS` / `+8 dB` 战斗余量、Boss 分轨与广告静音钩子）、[design-translator](../../design-translator/SKILL.md) | 缺少安静／助眠低音量响度标尺、定时渐弱、原生后台音频打断与 CoreHaptics / Taptic 触感 Skill |

---

## 2. 技能冲突、硬禁令与覆盖规则速查

调用任何跨品类工艺或配方技能前，先核对下表，防止游戏化或模板化约束污染 App 体验：

| 涉及技能 | 规则类型 | 明确边界与执行方式 |
| --- | --- | --- |
| [game-feel-juice-opt](../../game-feel-juice-opt/SKILL.md) | **硬禁令** | **严禁用于安静、助眠、日常陪伴与工具 App**；震屏、命中顿帧与弹性挤压会直接破坏克制感。 |
| [ui-draft-pipeline](../../ui-draft-pipeline/SKILL.md) × [atmospheric-micro-experience](../../atmospheric-micro-experience/SKILL.md) | **同屏冲突** | 二者不可混用于同一屏幕：前者要求清晰卡片与露出屏底续滚线索，后者要求全屏零 HUD 与静谧留白。仅允许在多页面／二级页与零 HUD 主舞台明确分离时各自生效。 |
| [interactive-picture-book](../../interactive-picture-book/SKILL.md) × [atmospheric-micro-experience](../../atmospheric-micro-experience/SKILL.md) | **同屏冲突 / 品类禁令** | 绘本高亮光圈点击引导与「藏而后显」互斥；`interactive-picture-book` 仅限 3–6 岁睡前绘本，禁止整套搬进普通 App。 |
| [game-art-2d-pipeline](../../game-art-2d-pipeline/SKILL.md) | **部分复用 / 覆盖** | 仅复用种子图锁、色板约定、真透明防溢色、`#FF00FF` 泛洪与 `(0,0)` 多时段对齐；**禁止**把 9-slice 游戏装饰框硬塞进极简 App，**覆盖**高饱和敌人剪影对比度与 3×3 地块规则。 |
| [game-audio-soundscape](../../game-audio-soundscape/SKILL.md) | **部分复用 / 覆盖** | 仅复用总线拓扑、平方滑块、`MusicDuck`、过零循环、速度门控静音、`pointerup` 解锁与 `ebur128` 计量；**必须覆盖／禁用** `-18 LUFS` / `+8 dB` 战斗余量、Boss 分轨与广告静音钩子。 |
| [web-game-perf-mobile-opt](../../web-game-perf-mobile-opt/SKILL.md) | **部分复用 / 忽略** | 仅在含 WebView/Canvas/WebGL 渲染的 App 中复用帧耗、DPR≤2、4× CPU `p95/p99`、资源 `.dispose()` 与 5 视口零重叠；**忽略** CrazyGames 20 MB 门户预算与 144 Hz 游戏物理。 |

---

## 3. 跨阶段协作技能与产品仓分工

| 职责类别 | 共享技能 | 在 App 12 类流程中的位置 |
| --- | --- | --- |
| **A · 判断与决策** | [on-contradiction](../../on-contradiction/SKILL.md) | 第 1 步核心：结合当前进度与一手事实，挑出当下唯一主矛盾（1 个主类 + 1 个具体时刻）。 |
| | [design-translator](../../design-translator/SKILL.md) | 后续实施：把用户口语反馈转成可执行动作与 1–3 个可观察检查点，保留原有约束。 |
| | [on-practice](../../on-practice/SKILL.md) | 实物复验：用改前改后对照与真人／真机实果检验预期，决定过关、返修还是回溯。 |
| | [task-orchestrator](../../task-orchestrator/SKILL.md) / [decision-flow](../../decision-flow/SKILL.md) | 多人或多代理协作时决定留主线程还是拆分子任务，以及重大异议何时直达决策人。 |
| **B · 生命周期工作流** | [product-loop](../../product-loop/SKILL.md) | 反复失败时可辅助区分实现、系统约束、设计或定位问题，按证据回到最早偏差处。 |
| | [falsifiable-design-loop](../../falsifiable-design-loop/SKILL.md) | 将主观体验、状态机或动效声明转为正反例、固定回放与跨模型视觉核对闭环。 |
| | [capability-delivery](../../capability-delivery/SKILL.md) | 跨多轮研发推进时，从整体目标与实际使用效果重判投入重点。 |
| **E · 独立验收 / F · 执行设施** | [screen-motion-qa](../../screen-motion-qa/SKILL.md) / [devin-test-machine](../../devin-test-machine/SKILL.md) | 独立审图与逐帧动效核对、云端 macOS/WebKit/真 GPU 远端验包；**二者均不替代真机与真人退场**。 |

**与产品仓的分工**：各 App 仓在根目录独立文件 `POLISH.md` 中维护 一张总评分表、12 张分评分表与每轮决策证据（格式见 [12 大类评分表模板](repo-table-template.md)），并在 `PLAN.md`、`HANDOFF.md` 链接它；产品决定仍归 `PRODUCT.md`，缺陷仍归 `ISSUES.md`。
