# 提示模板

尖括号里的内容按产品填。产品规则一律抄原文，不要概括。

## 出图（每个方向一次，单独调用）

用 Codex 出图：`cat 提示.txt | codex exec --skip-git-repo-check -s read-only -i 当前截图.png -`，图在 `~/.codex/generated_images/`。

```text
Use your image generation tool to create ONE image. Do not write code or files other than the image.

Create a realistic, production-quality mobile app UI design, 390 x 844 portrait (render at 2x), app content only: no device bezel, no status bar, no notch, no home indicator.

PRODUCT: <一句话：是什么、给谁、在什么时刻用>. The attached screenshot is the CURRENT screen: keep <画面/内容> exactly as it is. Redesign ONLY <要改的界面部分>.

SCREEN: <哪一屏>. The user must, within five seconds, know <…> and be able to <…>.

Content (exact strings): <界面上的字，逐条>

HARD RULES (from the product spec, do not break):
<产品规则原文：字体、材质、颜色、光的层级、禁用项、用词>
- Avoid generic AI-UI tells: no tracked-out small-caps eyebrow label above content, no meta strings joined with middle dots, no identical rounded SaaS cards with soft grey shadows, no arrows appended to button text, no gradient washes, no large solid accent-colour blocks unless the spec asks for them.

Design a focused screen, not a feature inventory. Generous breathing room, strong hierarchy, intentional typography. If it feels crowded, remove UI.

DIRECTION FOR THIS IMAGE:
"<方向名>". <这个方向在结构、层级、交互上的做法，一段话>
```

三个方向要在结构上真的不同，例如：不加容器、字直接落在画上；一个主角式的大数字；一块常驻的低面板。方向描述里自己也别犯反例（比如用中点拼接）。

## 盲评选方向

选项改名（X、Y、Z）并打乱顺序，当前界面一起给。

```text
You are the independent design evaluator in a generator/evaluator loop (the generator is a different agent). Do not edit files. <说明附图：current 是现状，X/Y/Z 是候选，只改了哪一部分>.

Product: <一句话>. <用户在那一刻要什么>.
Product rules (authoritative): <原文>
Calibration from the product owner's past decisions (treat as the grading scale):
- REJECTED: <产品负责人否决过的具体做法，用原话>
- APPROVED direction: <认可过的方向，用原话>

Grade each candidate (and the current one for reference) 1-10 on: design quality, originality, craft, functionality. List each candidate's top two concrete problems (what the user sees, why, what relationship should replace it). Recommend ONE to build and say which parts of the others to merge into it. Be decisive and concise.
```

## 门禁

把官方 design-qa 的 `SKILL.md` 和 `references/qa-rubric.md` 原文整段放进提示，再接：

```text
===== PRODUCT CONSTRAINTS (verbatim) =====
<产品规则原文>
===== CAPTURE STATE =====
<每张拼图是什么状态；哪些差异是有意的：动态钟点、画幅比例、打开面板时画面上移等>
===== OUTPUT =====
For each screen: findings as P0-P3 with location, evidence, user impact, fix; then "final result: passed" or "final result: blocked". Passed means no P0, P1 or P2 remain.
```

不要把已知问题清单给它。人工复核后确认是有意取舍的，补进 CAPTURE STATE，下一轮不再报。
