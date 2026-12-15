---
name: atmospheric-micro-experience
description: "Explicit-only craft workflow for non-gamified interactive atmospheric micro-experiences, ambient scenes, and playable vignettes (氛围微体验与叙事场景工艺): enforces diegetic zero-HUD restraint, whisper onboarding preservation on rejected clicks, focal-subject quietness under weather/particles, concealed-until-discovered spatial reveals, unified canvas/outer-matte spatial input, aspect-preserving portrait composition, and discovery-preserving reduced motion. Use only when the user invokes $atmospheric-micro-experience or explicitly asks to craft or audit an interactive ambient scene, contemplative micro-experience, or playable vignette; do not activate implicitly."
---

# 氛围微体验与叙事场景工艺

## 何时用

- 制作或打磨**无分数、无胜负、无仪表盘**的交互式氛围场景、可探索微景观、睡前/专注陪伴画面或交互式绘本切片（例如雨夜水洼倒影、立体纸艺展开、风吹林地、海岸候潮、注视交互、轻点云观察匣）。
- 不用于给三到六岁孩子看、每一步用光圈明示的互动绘本（用 [interactive-picture-book](../interactive-picture-book/SKILL.md)）；本 Skill 的「藏而后显」与绘本的「下一步看得见」相反。
- 不用于表单/看板/工具页面（用 [ui-draft-pipeline](../ui-draft-pipeline/SKILL.md)），不用于按参考短片复刻带运镜的 Three.js 场景（用 [reference-video-to-threejs](../reference-video-to-threejs/SKILL.md)），也不用于战斗打击感与胜负数值循环（用 [game-feel-juice-opt](../game-feel-juice-opt/SKILL.md) 与 [game-mechanics-balance-opt](../game-mechanics-balance-opt/SKILL.md)）。
- 仅在用户显式调用 `$atmospheric-micro-experience` 或明确要求按本流程制作/审查氛围微体验时启用；不因话题相似隐式触发。

## 六条核心工艺法则

1. **叙事化零 HUD 与静谧角标克制（Diegetic Zero-HUD）。**
   - 画面铺满视口（Full-Bleed），不挂底部控制条、得分板、倒计时、遥测数字或教程弹窗。
   - 仅保留 2–3 枚低存在感图标角标（静音 / 减少动态 / 重置），每枚 `>= 44×44 px`、避开安全区、阻止点击事件冒泡穿透到画布；窄屏与 `@media (pointer: coarse)` 下自动切换触摸提示，隐藏桌面快捷键文案（如 `← / → · 空格`），且**不把场景内可点目标的识别提示仅绑在 `:hover` 上**（无悬停的触屏须保留克制的可见微光或轻标签）。
   - 全局快捷键（`Space`、`R`、`M`、方向键）必须放行已聚焦按钮与输入控件，不劫持键盘焦点操作。
2. **误触不灭轻语，转场零残影（Whisper Onboarding Preservation）。**
   - 探索型微体验往往把交互隐藏在环境里（水洼、纸页、林侧）。当用户误点无效区域（干石板、桌布外缘、垂直误拖）时，应给出柔和的材质拒绝回声（轻敲石面/亚麻桌面），同时**保留甚至轻唤引导轻语，绝不在首次误触时把说明永久销毁**；仅在首次有效交互成功后淡出。
   - 进入转场、潜入或冻结对比截帧时，闲置轻语必须在 **`t = 0 ms` 硬隐藏**（`hidden` + `display: none; transition: none; animation: none`），禁止留 1–2 秒渐隐残影。
3. **藏而后显与无标签单帧可读（Discovery & Unlabelled Legibility）。**
   - 惊喜发现（折纸展开、隐藏生灵）不能只靠代码布尔值（如 `baseDeg < 12` 标 `concealed=true`）自证隐藏；远距截图中必须视觉上真正融于环境，且中段展开姿态不得与相机共面侧切成细棍。
   - 已被探索门槛锁定的奖赏元素（如彼岸生灵）不应在触发发现前被背景特效提前剧透。
   - 方向性或因果变化（如东西风传播）须在无按钮、无文字标签的同时间静帧中一眼可读，不能拿“像素差很大”代替人类方向辨识。
4. **焦点静默与零漂移守恒（Focal-Subject Quietness & Calm Parity）。**
   - 动态天气、雨丝、水波或流光必须以空间蒙版保护核心视觉地标（如海面波动严禁漏进岩石、雨丝避开灯塔核心、光晕贴合灯室不糊穿屋顶），用克制的局部律动衬托主体的安静。
   - 静止态做到真正的**零漂移守恒**：树根与接触影锁死 `0 px` 位移；`t = 0 s` 与 `t = 10 s` 静止对比图像素差为 `0`，不出现无意义抖动。
5. **共享空间几何、统一手势链与竖屏空间身份（Unified Spatial Input & Portrait Framing）。**
   - 有机可点区域（水洼轮廓、纸页边界）由 CPU 命中判定与 GPU 渲染共用同一份纵横比补偿几何，确保点击边界与视觉边界严丝合缝。
   - 竖屏若存在画布外衬边（outer matte），外衬边与画布必须走**同一套指针生命周期**（含横向滑动意图阈值与垂直拖动拒绝），绝不让外衬边按下即绕过方向判定提前触发。
   - 手机竖屏 `390×844` 与矮横屏 `844×390` 必须保留核心空间关系（例如水洼仍像浅水而非圆包、3D 地标留足 `>= 12 px` 边距、林地保留参照树、标题与面板零交叠），不满足于 `horizontalOverflow: false`。
6. **保留全部发现的减动效语义（Discovery-Preserving Reduced Motion）。**
   - 开启 `prefers-reduced-motion` 或 `?reducedMotion=1` 时，必须立即终止进行中的连续扫掠、潜行或风浪，转为清晰的瞬间切换或 `<= 0.45 s` 柔和叠化，同时保证**每一个隐藏状态与发现物仍可完整触达**。

## 流程

1. **定感官契约与确定性钩子。** 写清一句可观察验收（主情绪、唯一焦点、误触与有效交互的因果变化），并预留确定性 URL 钩子（如 `?phase=`、`?dist=`、`?still=1`、`?reducedMotion=1`）供固定状态复现。
2. **锁定分层美术与静音可停音景。** 按 [game-art-2d-pipeline](../game-art-2d-pipeline/SKILL.md) 或 [tripo-3d-web-pipeline](../tripo-3d-web-pipeline/SKILL.md) 锁定零光晕资产、实测地标坐标与静默区蒙版；按 [game-audio-soundscape](../game-audio-soundscape/SKILL.md) 接入总线与速度门控拟音（静止 `velocity === 0` 严格无杂音）。
3. **实现空间交互与多视口构图。** 落实六条法则与 [S05 交互可访问性门禁](../screen-motion-qa/references/interaction-a11y-checklist.md)，确保桌面 `1280×900`、手机竖屏 `390×844` 与矮横屏 `844×390` 均具完整空间叙事。
4. **独立跨模型视觉与隔离性能验收。** 按 [falsifiable-design-loop](../falsifiable-design-loop/SKILL.md) 做同视口对照图 + 只读跨模型视觉与源码联合挑刺 + 单浏览器隔离 4× CPU 测速，清零阻断级构图、误触、残影与性能缺陷。
5. **诚实记录未覆盖项。** 将首次观看者的直觉发现率、情绪共鸣、真机耳机听感与真实手机长时间热表现单列为待人工验收项。

## 输出

- 铺满视口、零报错的可运行氛围微体验与确定性状态 URL 钩子。
- 桌面 / 手机竖屏 / 矮横屏关键状态对照图与隔离 4× CPU 帧时记录。
- 跨模型审图缺陷清零记录与待人工实机/听审清单。

## 常见坑

- **把游戏化元素塞进氛围作品**：加了计分板、重顿帧、强震屏或长篇新手弹窗，瞬间摧毁沉浸感。
- **首次误触就把轻语说明关掉**：探索者刚点到干石板就失去提示，静音下完全不知道下一步点哪。
- **只靠代码布尔或类名判隐藏**：`concealed=true` 时鸟轮廓已一览无余，或 `.quiet` 类存在但 `1.8 s` 渐隐未完导致截帧留鬼影。
- **把 16:9 场景硬镜像延展或盲目 `cover` 填满竖屏**：前者变成廉价重复壁纸，后者把空地裁成只剩 26% 宽度的单棵树特写。

实测依据见 [references/evidence.md](references/evidence.md)。
