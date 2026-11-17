---
name: game-release-playtest
description: "Explicit-only pre-release playtest for browser games (发布前试玩): an independent agent plays the production build like a player, through real clicks, touch and keys on phone and desktop viewports, must look at canvas screenshots, and reports findings with repro steps; optional defect injection calibrates the run. Use only when the user invokes $game-release-playtest or explicitly asks for a release playtest; do not activate implicitly."
---

# 发布前试玩

## 何时用

- 网页游戏发布前，或大改输入、布局、场景切换之后。
- 它补充每次提交跑的确定性冒烟检查，不替代它，也不替代人试玩手感和趣味。

## 流程

1. **保留现有冒烟检查**，做每次提交的回归。检查里至少要有一条从标题页、用真实点击开始的路径；直接调用内部开局函数会漏掉“开始按钮坏了”。
2. **发布前跑一次试玩。**
   - 交给独立模型，在可写的空目录里跑，只开本机网络。
   - 提示用 `references/prompt.md`，并附上 OpenAI game-studio 的三份原文：`game-playtest/SKILL.md`、`references/playtest-checklist.md`、`game-ui-frontend/SKILL.md`（[openai/plugins](https://github.com/openai/plugins) 的 `plugins/game-studio/`）。
   - 规则：
     - 只用点击、触摸、拖动和键盘；
     - 不读源码，不调用页面内部对象；
     - 覆盖手机竖屏 390×844 触摸和桌面 1280×800；
     - 画布截图必须自己看。
3. **校准一次（每个游戏首次使用时）。**
   - 用 `scripts/inject_overlay.py` 复制一份构建，注入一个吞掉开始按钮点击的透明层；也可以手工让画布溢出视口。
   - 缺陷版和干净版用中性路径，分别盲跑一次。
   - 确认试玩能抓到缺陷、干净版不误报，同时看现有冒烟检查漏没漏。
4. **人工复核每条。** 用脚本复现，并判断它是缺陷还是产品选择（例如标题页要不要支持键盘开始）。
5. **人试玩**，判断手感、难度和趣味。

## 输出

- 按严重程度列问题：玩家看到什么、复现步骤、为什么重要、可能归属的子系统、截图文件名。
- 没发现问题的检查项简列。
- 没覆盖的单列，例如没打完的关卡、没听的声音。

## 实测依据（2026-11-17，Rooftop Rescue 生产构建）

| 构建 | 发布前试玩 | 现有冒烟检查 |
| --- | --- | --- |
| 注入 2 个缺陷 | 约 10 分钟，2/2 命中（P0 进不了游戏，P2 右侧被裁） | 通过，0/2 |
| 干净版 | 约 20 分钟，无误报；另有 4 条真实问题（键盘不能开始、恢复后标题牌遮挡、暂停中转屏背景碎掉、不理会减少动态效果） | 通过 |

完整记录见 [2026-11-17 实测](../../docs/workflow-verification/2026-11-17.md)。

## 常见坑

- 8 GB 机器上并行两份试玩再加 Blender 会被 OOM 杀掉；一次跑一份。
- 软件渲染只有每秒几帧，等待要给足，不要把帧率当成产品缺陷。
- 无头环境触发不了真正的失焦，自动暂停要人工验。
