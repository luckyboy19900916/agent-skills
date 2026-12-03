---
name: screen-motion-qa
description: "Explicit-only visual and motion QA for app screens (画面与动效评审): pinned-state screenshots, source-versus-implementation side-by-side review with the product's own aesthetic rules, frame strips for transitions, an independent blind reviewer, and a human recheck. Use only when the user invokes $screen-motion-qa or explicitly asks for screen or motion QA; do not activate implicitly."
---

# 画面与动效评审

## 何时用

- 判断已经实现的画面或转场，是否达到源设计和产品自己的审美准则。
- 不用于生成新界面、代码正确性或真机性能。0→1 起稿新界面用 [ui-draft-pipeline](../ui-draft-pipeline/SKILL.md)，已有页面多方向重设计用 [app-design-pipeline](../app-design-pipeline/SKILL.md)。

## 前提

- 有源视觉目标：设计稿、概念图或已批准的帧。
- 有产品约束原文：界面风格、审美准则、动效规则（例如 Sleep 的 PRODUCT §7.5、§9.0–§9.2.1）。
- 能在本机打开真实产品表面：App 实际加载的页面或网页版，不是旁路原型页。
- 原生端（iOS 模拟器、Android 模拟器）在别的机器上跑时，按 [references/remote-native-runs.md](references/remote-native-runs.md) 写工单、收结果。

## 流程

1. **钉状态。** 每屏选一个代表时刻，并能复现（URL 参数、固定种子、步进到第 N 秒）。避开渐暗、云遮、载入淡入这类暗相；把状态写进评审提示。
2. **截静帧。** 手机视口（如 390×844，DPR 1）。用 `scripts/pair.py` 拼成“左源图、右实现”的同框图，一屏一张。
3. **截动效与交互/可访问性检查。** 用 `scripts/frames.mjs` 触发动作，每 0.1–0.2 秒截一帧；用 `scripts/strip.py` 做整屏条带和局部原尺寸条带，每格标相对时间。帧率和缓动曲线另用录屏判断。
   - 由 JS 驱动的动画（`requestAnimationFrame`、React Native Animated 在 Web 上）加 `--step 50`：冻结页面时钟，每格推进 50 毫秒。软件渲染下实时截图每秒只有几帧，看起来像跳变。
   - 两个陷阱：时钟要在页面加载前装上，因为有的 App 启动时就保存了 `Date`（例如演示用的时间平移）；装上后时钟仍按真实时间走，要先暂停再步进。脚本已处理这两点。
   - CSS 过渡和 Web Animations 不受这个时钟控制，仍按原方法截。
   - **Web 交互与可访问性门禁（S05）**：涉及网页动效、删除/撤销、快捷键或响应式重排时，同步按 [references/interaction-a11y-checklist.md](references/interaction-a11y-checklist.md) 核查实时 `prefers-reduced-motion` 中段终止、删除/撤销焦点恢复、已聚焦 `<button>` 的 `Space` 非劫持、`320 CSS px` 与矮横屏（`844×390`）零重叠热区、可逆 `aria-pressed` 开关，以及非稳态 `t=0ms` 硬隐藏零残影（不以实现侧 CSS 类名冒充不可见）。
4. **独立评审。** 交给另一个模型，只读、空工作目录。提示由四部分组成：
   - OpenAI design-qa 的 SKILL.md 和 references/qa-rubric.md 原文（[openai/plugins](https://github.com/openai/plugins) 的 `plugins/product-design/skills/design-qa/`）；
   - 产品约束原文；
   - 截图状态说明；
   - 输出要求：P0–P3、位置、证据、影响、修法，每屏 passed 或 blocked。
   不要给已知问题清单，否则量不出它自己找到了什么。
5. **人工复核。** 逐条看图：
   - 剔除截图状态造成的问题；
   - 剔除产品有意的改动；
   - 补上模型抓不到的一类：源图本身就不够好，或整体偏软、偏闷、倒影过实这类审美判断。
6. **修改后同状态重截、再审**，直到没有 P0–P2。最后由产品负责人在真机上批准。

## 输出

- 每条问题：级别、位置、证据（截图或帧时间）、影响、修法、是否已人工复核。
- 每屏 passed 或 blocked。
- 未测项单列，不写成通过。

## 为什么这样做

2026-11-17 在 Sleep 六屏上实测：不钉状态、不给产品约束时，一半问题是误报；两样都补上后，产品意图误报降到 0。但整体审美和源图本身的问题，模型仍然抓不到，要靠人看。数据见 [references/evidence.md](references/evidence.md)。

## 常见坑

- 页面没声明 utf-8，本地 http 服务下中文会变乱码；先确认截的是 App 实际加载的页面。
- 一台 8 GB 的机器同时跑多个浏览器和模型会被 OOM 杀掉，一次跑一份。
