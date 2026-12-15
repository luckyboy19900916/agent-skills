# 互动绘本复刻：提炼记录 · 2026-12-14

来源：同账号公开仓库 `interesting-demos` 在 2026-12-10 至 2026-12-13（美西时间）完成的 30 本互动绘本，以及它的 `docs/PLAN.md`。结论写在 [interactive-picture-book](../../skills/interactive-picture-book/SKILL.md) 和它的[实测依据](../../skills/interactive-picture-book/references/evidence.md)里。本页只记为什么这样写回。

## 为什么新建 Skill，而不是补进 atmospheric-micro-experience

`interesting-demos` 的规划写明：方法优先补进现有技能，第二个作品也用上时才新建。这套做法已用在 30 本上。它和 [atmospheric-micro-experience](../../skills/atmospheric-micro-experience/SKILL.md) 有一条相反：氛围场景把互动藏在环境里，等人发现；绘本给三到六岁的孩子看，下一步要用光圈明示，每一步都等。并到一起，两条规矩会在同一份说明里互相抵消，所以分开，并在两份说明里互相指路。

## 写回了什么

| 位置 | 内容 |
| --- | --- |
| 新增 `interactive-picture-book` | 开工判断（先看到原作、缺画即停、不做的四类、暴力改写）、主画面先过审、故事和互动规矩、声音、字体、交付文件、完成条件 |
| 新增 `scripts/check-font.mjs` | 从各作品 `verify.mjs` 中抽出的字体缺字检查，改成命令行工具 |
| `game-audio-soundscape` | 在手指抬起时解锁 `AudioContext`；页面隐藏期间不恢复 |
| `atmospheric-micro-experience` | 绘本改走新 Skill |
| `reference-video-to-threejs` 实测依据 | 雨夜案例的构建在 `cases/rain-in-la` 分支，不在主分支 |

## 没有写回的

- `interesting-demos` 规划中标为「收进技能，不做成作品」的 4 条角色与物件建模帖（概念图到角色网格、自有立绘转三维角色、视频场景到 Blender 资产及其跟帖）。手头只有帖子转述，没有本仓实测；按本仓「结论要有实测依据」的规矩，等有一次实做再写进 [tripo-3d-web-pipeline](../../skills/tripo-3d-web-pipeline/SKILL.md) 或 [concept-to-print](../../skills/concept-to-print/SKILL.md)。
- 真手机试玩、孩子试玩的结论：30 本都还没做。
