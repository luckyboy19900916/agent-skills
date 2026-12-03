# 上游与实测依据

- **awesome-gamedev-agent-skills — `game-feel` & `feedback-recipes`**（[gamedev-skills/awesome-gamedev-agent-skills](https://github.com/gamedev-skills/awesome-gamedev-agent-skills)，2026-11-11 经 Claude Opus 5.5 / Haiku 5.5 与真实引擎实测验证）：
  - 三档事件反馈表（`small / medium / large`）、Squirrel Eiserloh Trauma² 正弦叠加抖动且按真实时间衰减、ID 守卫防重叠顿帧、面积守恒挤压拉伸与归位断言。
  - WCAG 2.2 成功标准 2.3.1（每秒大面积闪烁不超过 3 次）与减闪/减抖无障碍开关。
- **Xyloforge `claude-game-skills` — `game-detail-bar`**（[Xyloforge/claude-game-skills](https://github.com/Xyloforge/claude-game-skills)，MIT，2026-11-20 更新）：把操作前摇、打击顿帧、输入宽容窗口与逐层视觉自检固化为首版默认标准而非返工项。
- **《雾锁山门》网页 3D 动作手感教训**（[op7418/guizang-game-skill](https://github.com/op7418/guizang-game-skill)，2026-11-11，Fable 5.2 + Opus 5.5）：第一天内置 `?level=` 直达参数、确定性步进与 `F3` 诊断面板，以网格+着色器替代过度粒子堆积，并把“是否打得爽”保留给真人多轮实机试玩。
- **X28 Mastercraft 共用手感引擎与多 Demo 手势实测**（2026-12-02，详见 `docs/research/2026-12-02-x28-mastercraft-distillation.md`）：中央引擎集成实时 `prefers-reduced-motion` + `?reducedMotion=1`、精确面积守恒弹簧（`60 Hz` vs `144 Hz` 一致）、ID 守卫重叠顿帧与 WCAG 2.3.1 `<= 3 Hz` 闪屏限流（`21/21` 自动检查通过）；D04/D06/D15 验证 `60 ms` 三连击中段连续反折弹簧；D14 R1→R3 实测验证横向拖动手势意图阈值（拒绝垂直误拖）以及把竖屏占 `74%` 屏高的外衬边并入画布同一指针生命周期（消除外衬边向右滑反起东风的 P2 边界缺陷）。未覆盖项：真实手感主观满意度仍待真人试玩。
