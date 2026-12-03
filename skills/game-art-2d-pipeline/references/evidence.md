# 上游与实测依据

- **awesome-gamedev-agent-skills — `create-assets` / 2D 光栅与 UI 管线**（[gamedev-skills/awesome-gamedev-agent-skills](https://github.com/gamedev-skills/awesome-gamedev-agent-skills)，2026-11-11 经 Claude Opus 5.5 / Haiku 5.5 触发基准与无头 Chromium Phaser 4.2.1 实测验证）：先锁视角、比例、色板与单一种子图再派生家族；3×3 瓦片平铺接缝检验；视差层与低对比玩法区分离；UI 文字保持代码原生、装饰面板采用 9-slice。
- **Xyloforge `claude-game-skills` — `game-asset-pipeline`**（[Xyloforge/claude-game-skills](https://github.com/Xyloforge/claude-game-skills)，MIT，2026-11-20 更新）：单条精灵表提示与切片规范、任意角落装饰的可伸缩 UI 框（`slice_frame`）、抗毛边与透明通道工程校验。
- **本仓既有 2D 精灵动画实测**（见 [sprite-animation-pipeline/references/evidence.md](../../sprite-animation-pipeline/references/evidence.md)）：真透明抠像（`#FF00FF`）、按不动部位对齐锚点、整条共用曝光参数与逐格核对，以及在 `ai-minigames` 7 款网页游戏重构中验证的 WebP/PNG 压缩与双视口安全区验收。
- **X28 Mastercraft 51 张 2D 资产实战验收**（2026-12-02，详见 `docs/research/2026-12-02-x28-mastercraft-distillation.md`）：
  - **预加边泛洪抠像 + 外圈去溢色 + RGB 外扩**：覆盖 Wave 1 + Wave 2 共 **51/51 张运行时 PNG（`20.12 MB`）**，`0` SHA-256 偏差、`0` 品红渗色像素、`0` 粉边软像素、全部前景 RGBA 四角 `[0,0,0,0]`，在独立跨模型审图中零阻断级光晕/矩形底块缺陷。
  - **多相零像素配准与实测坐标交接**：D08/D13 三联天气板（晨雾/细雨/暮色）校验 `(0,0)` 对齐，且实测海平线 `y=340`（`47.2%`）与灯塔光源 `(363,156)` 纠偏了生成前预估（`56%` / `(43%,44%)`）；D10 塔基/路点叠图、D09 坐垫中心、D05 双眼中心与 D14 6 层 `480×270` 40 色硬二值 Alpha 树根行锚点均由后置实测回写视觉圣经后再接入运行代码。
