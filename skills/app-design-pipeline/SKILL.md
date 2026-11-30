---
name: app-design-pipeline
description: "Explicit-only end-to-end redesign of an existing app screen to raise its taste (界面设计全流程): audit the real journey, generate three image directions grounded in the product's own rules, choose with a blind calibrated evaluator, implement in the real client, and gate with design-qa until no P0-P2 remain. Adapts OpenAI Product Design (get-context, audit, ideate, image-to-code, design-qa) and Anthropic frontend-design. Use only when the user invokes $app-design-pipeline or explicitly asks to redesign or raise the taste of an app screen; do not activate implicitly."
---

# 界面设计全流程

## 何时用

- 要提高一块已有界面的品位，而不只是查它和设计稿的偏差。只查偏差用 [screen-motion-qa](../screen-motion-qa/SKILL.md)，0→1 起稿尚无界面的新页面用 [ui-draft-pipeline](../ui-draft-pipeline/SKILL.md)。
- 不用于从零定产品方向，也不用于场景美术或角色画本身。

## 来源

- **OpenAI Product Design**（[openai/plugins](https://github.com/openai/plugins) 的 `plugins/product-design`）：get-context → audit → ideate（三张图，人选一张）→ image-to-code → design-qa（阻塞门，P0–P2 清零才交付）。我们原来只用了最后一步 design-qa，所以只能守住偏差，提不了品位。
- **Anthropic frontend-design**（[anthropics/skills](https://github.com/anthropics/skills)）：AI 生成界面的默认套路清单，写进出图提示当反例。
- **Anthropic 长程 App harness**：生成和评审分开，评审的尺度用人的样例校准。

我们加的：产品规则原文进每一个提示；评审盲评、尺度用产品负责人的历史决定；实际客户端截图；人工复核剔除评审的自相矛盾；轮数上限。

## 流程

1. **简报。** 写一句可观察验收：谁、在哪一刻、五秒内要看懂什么、能做什么。抄下产品规则原文：界面风格、光与色、用词、禁用项。
2. **审计。** 在真实客户端按手机视口走完整旅程，每一步截图（`scripts/journey.mjs`），写下用户先看到什么、以为自己在哪、下一步是否明显。选问题最大的一块作为本轮对象，其他记下不动。
3. **三个方向。** 每个方向单独出一张图。附当前截图做底，要求保留画面内容、只改界面。三个方向在结构、层级和交互上不同，不换品牌。提示由四段组成：官方 ideate 模板、产品规则、frontend-design 反例、本方向一段话。见 [references/prompts.md](references/prompts.md)。
4. **选。** 官方要求人选。产品负责人只想在最后评时，交给另一个模型盲评：选项改名、打乱顺序，并附当前界面做参照。尺度用产品负责人的历史否决与认可。它给四项分（设计质量、独创、工艺、可用），并为每项列两条问题，然后推荐一个，说明要合并别的哪些部分。先写下自己的判断再看它的；两者不一致时按产品规则定，并记录理由。
5. **定目标。** 把合并意见再出一张图；打开后的状态（面板、弹层）另出一张。这两张就是门禁的源目标。
6. **实现。** 在真实客户端里实现。照目标的关系做：谁先被看到、遮不遮主体、材质和强调色用在哪，不照生成图的像素。平台问题当场处理：中文字形、模糊、点按范围、手势。
7. **门禁。** 同状态、同视口，左目标右实现拼一张（screen-motion-qa 的 `scripts/pair.py`）。另一个模型只读，按官方 design-qa 原文加产品规则评 P0–P3。每条意见人工复核：剔除画幅比例差、动态内容（钟点）和截图状态造成的问题；产品有意的取舍写进提示，下一轮不再报。修 P0–P2，重截再评，直到 passed。
8. **动效。** 静帧过了再看打开、关闭的连续帧（screen-motion-qa 的 `scripts/frames.mjs`，或带时间戳的 screencast）。软件渲染的掉帧不代表手机，记为待真机。
9. **记录。** 本产品的取舍写进产品仓的权威文档；方法的改进写回这里。

## 停止

- 门禁 passed，人工复核也没有剩下的 P0–P2。
- 同一类意见连续两轮方向相反（例如“太黑”变成“太亮”）：取两轮之间的值再评一次；还在摇摆，就以人工判断定稿并写明。
- 真机手感和品位的最终批准归产品负责人。

## 常见坑

- 生成图的画幅和手机不同。比较位置关系，不比较绝对尺寸。
- 西文衬线体没有中文字形，中文会悄悄退回黑体。要么用系统里真有的中文衬线，要么随 App 带一份只含用到的字的子集。
- 自动点按要落在元素的真实范围里；React Native Web 不支持 `hitSlop`。
- 审计常会顺带发现与本轮无关的老问题；能当场确认、修起来很小的就修掉，其余记进产品仓。
- 8 GB 机器上，出图、评审和浏览器一次只跑一个。

实测依据见 [references/evidence.md](references/evidence.md)。
