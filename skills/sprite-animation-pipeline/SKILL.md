---
name: sprite-animation-pipeline
description: "Explicit-only pipeline for adding a short 2D sprite animation (a wingbeat, a hop, a wave) to a shipped browser game character (精灵动画流程): generate the whole strip in one image request from the shipped sprite, key it, scale and align it on a part that does not move, bake it like the other sprites, step it in the real build, and gate it with an independent review. Adapts OpenAI game-studio sprite-pipeline and game-playtest. Use only when the user invokes $sprite-animation-pipeline or explicitly asks for a new sprite animation in a game; do not activate implicitly."
---

# 精灵动画流程

## 何时用

- 给已经上线或快上线的 2D 网页游戏角色加一段短动画：扇翅膀、跳一下、挥手，几帧循环或一次性。
- 不用于从零设计角色、3D 资产或整套美术重做。

## 来源

- **OpenAI game-studio 的 sprite-pipeline**（[openai/plugins](https://github.com/openai/plugins) 的 `plugins/game-studio`）：
  1. 从游戏里已认可的一帧出发；
  2. 一次生成整条，不逐帧生成；
  3. 整条共用一个比例和一个锚点；
  4. 可选把第一帧锁回原图；
  5. 先看预览，再进游戏。
- **game-studio 的 game-playtest**：在真实构建里看，再给出 P0–P3。

官方脚本 `build_sprite_edit_canvas.py`、`render_sprite_preview_sheet.py` 照原样用。`normalize_sprite_strip.py` 在实测里不能直接用，原因有二：

- 生成图不保持编辑画布的比例，锁回的第一帧会变得很小。
- 按外框底边对齐时，翅膀一压，身体就跟着跳。

所以本 skill 换成 `scripts/register_strip.py`：按原图缩放，并按不动的部位对齐。

## 流程

1. **定动作。** 写出几帧、每帧多长、哪些部位动、哪些不动。不动的部位就是对齐锚点，例如扇翅膀时的头和身体。
2. **种子。** 用游戏里正在用的那张原图，跑官方 `build_sprite_edit_canvas.py` 生成编辑画布。图像模型不能输出透明，把画布铺成纯品红 `#FF00FF`；角色身上有绿色时不要用绿色。
3. **一次生成整条。** 提示照官方模板：同一个角色、同一朝向、同一调色、同一轮廓和比例、同样的服饰配件；一行等宽的 N 格，没有字、场景和多余角色。再加两条：品红纯色背景，以及“只有某部位动”。每个变体（颜色、配件不同的同类角色）各生成一次，不要拿一条去改色冒充。
4. **抠像。** 用 `scripts/key_magenta.py`；游戏仓里已有抠像函数的，用仓里的。
5. **缩放与对齐。** 用 `scripts/register_strip.py`：按第 1 帧和原图的比例统一缩放，在锚点区域找每帧的位置，放到同一张画布上，并记下原图在画布上的位置。
   - 只有动画必须从游戏里那一刻的原图开始时，才加 `--lock-frame1`。
   - 原图本身有瑕疵、而生成帧更干净时，不要锁，否则每一拍闪一次。
6. **预览。** 跑官方 `render_sprite_preview_sheet.py`，再把各帧半透明叠成一张洋葱皮图：锚点部位应当清清楚楚、不重影。逐个变体都看一遍。
7. **进游戏。**
   - 走仓里原有的烘焙或打包流程，各帧共用同一组调色或明度参数，不让每帧各算一套，否则会闪。
   - 显示时保留原图的视图框（帧图按 `seedX`、`seedY` 反向偏移），这样起点和大小不变，超出的部分要 `overflow: visible`。
   - 减少动态时只显示一帧。
8. **在真实构建里核对。**
   - 用 `scripts/step_animations.mjs` 在动作发生后冻结所有动画，按固定步长逐格截图：确认帧序、位置、落点。
   - 软件渲染下的实时录屏会掉帧，不能用来判断。
   - 对透明边缘查残色：铺白底和绿底各看一遍，并数半透明边缘上偏品红的像素。
9. **独立评审。** 另一个模型，只读，提示里放官方 game-playtest 原文、试玩清单和 sprite-pipeline 的质量门，附逐格截图和各帧图，按 P0–P3 出结论。截图判断不了的（实时手感）单列，交真人或真机。
10. **记录。** 游戏仓：设计文档写动画要求，来源记录写提示、原始生成图和参数，状态文档写验证与剩余项。方法的改进写回这里。

## 常见坑

- 生成图的整体比例和画布不同，先缩放再对齐。
- 对齐锚点取不动的部位；取外框会跳。
- 第一帧锁回原图前，先把原图和生成帧放在一起比较画质。
- 每帧各自做明度拉伸会闪；共用一组参数。
- 8 GB 机器：出图、评审和浏览器一次只跑一个。

实测依据见 [references/evidence.md](references/evidence.md)。
