---
name: game-feel-juice-opt
description: "Explicit-only game feel and juice optimization skill (游戏手感与打击感优化): layers event-driven tiered feedback (small/medium/large), trauma-squared summed-sine camera shake decaying in real time, ID-guarded overlapping hit-stops, area-preserving squash-and-stretch returning strictly to rest, input buffering and coyote time, WCAG 2.3.1 flash/motion accessibility, and frozen-clock visual verification. Use only when the user invokes $game-feel-juice-opt or explicitly asks to optimize game feel, combat impact, camera shake, hit-stop, or juice; do not activate implicitly."
---

# 游戏手感与打击感优化

## 何时用

- 核心机制已经跑通，但操作发飘、命中没分量、过关/失败缺少情绪释放或界面过渡生硬。
- 需要给战斗、解谜、跳跃、投射或收集动作建立统一分级的视听与时间反馈，而不是到处堆砌互殴的抖动与特效。
- 需要给游戏补齐 `prefers-reduced-motion`、防光敏闪烁与可复现的手感诊断回归。

## 核心原则

1. **反馈绝不篡改模拟物理。**
   - 屏幕抖动只写相机视觉偏移（offset/roll），绝不晃动碰撞体或瞄准基准；顿帧只缩放模拟时间流速，绝不吞掉玩家输入或锁死逻辑状态。
2. **事件驱动、统一分级，保持全作比例感。**
   - 所有反馈挂在离散事件钩子上（`hit`、`landed`、`solved`、`combo`、`boss_break`、`died`），由单一 `feedback(tier, context)` 调度，禁止在每帧轮询里补特效。
   - 日常高频动作（脚步、轻点、普通移动）只配 `small` 档或零抖动；强顿帧与大抖动留给真正的命中、破防、处决与过关高潮。
3. **一切形变与偏置必须严格归位。**
   - 任何挤压拉伸（Squash & Stretch）、相机推拉或镜头抖动结束后必须严格回到静息值（`scale = 1`、`offset = 0`），重触发时先取消旧补间，禁止多个补间互殴导致模型漂移变形。
4. **无障碍与光敏红线不可妥协。**
   - 全屏或大面积高亮闪烁严格控制在 **`<= 3 次/秒`（WCAG 2.3.1）**；必须提供“减少动态效果 / 降低镜头抖动 / 关闭强闪”开关，并在系统 `prefers-reduced-motion` 开启时默认降档为温和色偏与微缩放。

## 分级反馈基准表

| 档位 | Trauma 增量 | 顿帧（Hit-stop） | 粒子 / 特效 | 附加通道 | 典型触发事件 |
| --- | :---: | :---: | :---: | --- | --- |
| `small` | `0.10–0.20` | 无 | `0–4` | 轻触音效、微缩放 | 脚步、拾取硬币、按钮悬停、轻落子 |
| `medium` | `0.30–0.50` | `40–60 ms` | `6–12` | 受击白闪/边闪、轻击退 | 常规命中、落地、连击升级、解开子机关 |
| `large` | `0.70–1.00` | `100–150 ms` | `20–40` | 闪屏/色散、镜头微推、漂浮大字、重击退 | 暴击、破防、Boss 转阶段、通关、死亡爆炸 |

## 流程

1. **梳理输入与事件钩子。**
   - 核对所有核心动作的输入宽容窗口：动作/跳跃缓冲（Input Buffer `100–150 ms`）、离地土狼时间（Coyote Time `80–120 ms`）、闪避/取消窗口以及明确的前摇（Telegraph）与后摇。
   - 确认所有需要“有感”的节点都发射离散事件，并把它们映射到 `small / medium / large` 三档。
2. **实现实时衰减的 Trauma 平方抖动。**
   - 多次命中叠加 `trauma = clamp(trauma + amount, 0, 1)`，实际振幅按 `shake = trauma * trauma * userStrength` 计算；使用多组无理频比的正弦叠加或平滑噪声代替每帧随机乱跳。
   - 衰减必须使用**真实非缩放时间（`realDt`）**，否则顿帧期间镜头会被冻在歪斜位置。
3. **实现防重叠的 ID 守卫顿帧。**
   - 每次顿帧递增 `_hitStopId`，按**真实时间**定时恢复 `timeScale = 1.0`，且只有 `myId === _hitStopId` 时才执行恢复——避免 30 ms 内连续两次命中时第一次定时器提前解除第二次顿帧。
   - 单次顿帧不超过 `150 ms`，连击多段命中期间跳过重复顿帧，且在顿帧期间照常接收输入缓冲与 UI 动效。
4. **补齐形变、网格特效、手势约束与镜头节奏。**
   - 挤压拉伸保持近似面积守恒（`scaleX * scaleY === 1.0`，如 `(1.28, 0.78)`），用固定步长弹簧确保 `60 Hz` 与 `144 Hz` 归位完全一致；可打断 UI/实体弹簧在中段快速反向重触发时须保持位置与速度连续（无瞬移跳变）。
   - 3D/高帧率动作特效优先“薄网格 + 着色器刀光/波纹 + 少量精选粒子”，避免靠海量半透明粒子糊屏幕。
   - **指针手势意图与统一生命周期**：横向滑动手势须设明确方向阈值（如 `|dx| >= 24 px && |dx| > 1.5 * |dy|`）拒绝垂直误拖；竖屏存在画布外衬边（outer matte）时，外衬边与画布必须走**同一套指针生命周期（`pointerdown/move/up/cancel`）**，禁止外衬边按下即绕过方向判定提前触发。
   - 补齐前摇预警（声音 + 轮廓亮边 + 蓄力缩身），让玩家在命中前能读懂危险与奖励。
5. **第一天就装好自测与诊断工具。**
   - 预留 `?level=` / `?scene=` / `?reducedMotion=1` 直达参数、实时监听 `prefers-reduced-motion`（由中央手感引擎统一归零抖动、拦截闪屏并立刻收束弹簧）、确定性步进时钟与 `F3` 诊断浮层（显示当前 `timeScale`、`trauma`、活跃粒子数、事件日志），便于自动化抓拍受击帧与恢复帧。
6. **无头回归 + 真人试玩分层验收。**
   - 自动验证：相隔 `30 ms` 连发两次 `medium/large` 反馈，断言顿帧结束后 `timeScale === 1.0`、`trauma` 在 `1 / decay` 内归零、角色与 UI `scale` 精确归回静息值、闪烁频率不超 `3/s`、`prefers-reduced-motion` 下抖动与强闪关闭。
   - 视觉核对：在冻结时钟下逐帧截屏核对前摇、命中顿帧高光、受击形变与恢复态。
   - 明确标注：**“是否打得爽、是否头晕、连招节奏是否顺手”只能由真人试玩确认**，不以脚本断言代替。

## 输出

- 统一事件分级表与反馈调度器。
- 含重叠顿帧恢复、归位断言与减动效开关的自动化测试。
- 前摇/命中/恢复连续帧对照图与待真人试玩验证的手感问题清单。

## 常见坑

- **用缩放时间衰减镜头抖动**：顿帧时相机卡在偏移角不动，像画面撕裂。
- **连续多段伤害每次都开顿帧**：伤害频率一高，游戏直接卡成幻灯片。
- **特效不区分日常与高潮**：每次走路或点按钮都震屏，真正暴击时毫无惊喜且容易晕 3D。
- **只靠无头录屏评判手感**：软件渲染掉帧会掩盖真实节奏，视觉核对用定步长逐帧截图，手感结论交真人实机。

实测与上游依据见 [references/evidence.md](references/evidence.md)。
