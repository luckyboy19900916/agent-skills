# 上游与实测依据

- **awesome-gamedev-agent-skills — `create-assets` / 2D 光栅与 UI 管线**（[gamedev-skills/awesome-gamedev-agent-skills](https://github.com/gamedev-skills/awesome-gamedev-agent-skills)，2026-11-11 经 Claude Opus 5.5 / Haiku 5.5 触发基准与无头 Chromium Phaser 4.2.1 实测验证）：先锁视角、比例、色板与单一种子图再派生家族；3×3 瓦片平铺接缝检验；视差层与低对比玩法区分离；UI 文字保持代码原生、装饰面板采用 9-slice。
- **Xyloforge `claude-game-skills` — `game-asset-pipeline`**（[Xyloforge/claude-game-skills](https://github.com/Xyloforge/claude-game-skills)，MIT，2026-11-20 更新）：单条精灵表提示与切片规范、任意角落装饰的可伸缩 UI 框（`slice_frame`）、抗毛边与透明通道工程校验。
- **本仓既有 2D 精灵动画实测**（见 [sprite-animation-pipeline/references/evidence.md](../../sprite-animation-pipeline/references/evidence.md)）：真透明抠像（`#FF00FF`）、按不动部位对齐锚点、整条共用曝光参数与逐格核对，以及在 `ai-minigames` 7 款网页游戏重构中验证的 WebP/PNG 压缩与双视口安全区验收。
