---
name: interactive-picture-book
description: "Explicit-only workflow for turning a reference post or video into an offline, phone-first interactive picture book for ages 3-6 (互动绘本复刻): see the original before starting, rewrite it as a bedtime story with no win, loss or violence, get the owner's nod on one main picture before building the full book, let every step wait behind a glowing tap cue, add a public-domain music-box tune that gains a voice per step, script-check the font subset, keep deterministic ?auto / ?act hooks, and credit the inspiration separately from reused code. Use only when the user invokes $interactive-picture-book or explicitly asks to make a picture book from a reference work; do not activate implicitly."
---

# 互动绘本复刻

## 何时用

- 把一条参考帖、参考视频或开源作品，做成**打开网页就能玩、不联网、竖着拿手机看**的互动绘本，读者是三到六岁的孩子，一遍一分钟左右。
- 不用于藏着互动、靠探索发现的成人向氛围场景（用 [atmospheric-micro-experience](../atmospheric-micro-experience/SKILL.md)），不用于按原片运镜逐帧重建（用 [reference-video-to-threejs](../reference-video-to-threejs/SKILL.md)），不用于有输赢和数值的游戏（用 [game-mechanics-balance-opt](../game-mechanics-balance-opt/SKILL.md)）。
- 仅在用户显式调用 `$interactive-picture-book` 或明确要求按本流程做互动绘本时启用；不因话题相似隐式触发。

## 开工前先判断能不能做

1. **先看到原作。** 打开原帖、原网页或主人提供的视频；只有文字描述的不开工，不凭描述猜画面。转发帖追到作者帖，作者帖记进说明。
2. **原作靠手绘插画撑起来的，标「缺画」并停下。** 代码画出的程序画面达不到一整幅插画的水准；有画图工具和授权插画之后再做。
3. **以下不做：** 作者写明不许 AI 使用或改写；主体是真人脸部；画面来自有版权的电影或剧集；原作只是软件界面或聊天产品。
4. **能改写的就改写。** 原作有打仗、射击、敌人或枪，保留原作的地点、构图和画法，把动作换成照顾、送东西、点灯、哄睡这一类。实例：飞船射击改成小熊开飞船回家，塔防改成用摇篮曲哄怪兽睡觉，手里的枪换成小水壶。

## 流程

1. **写三个画面。** 第一眼看到什么、孩子做什么、最后记住什么。再用一段话写故事：谁想做什么，孩子帮它做了哪几件事，最后怎么结束（多半是天黑、睡着、回家）。
2. **先只做一张主画面。** 按原作的视角、构图和画法做出封面这一帧，交给仓库主人看。**主人点头前不做完整版。** 待看的主画面积到 3 张就停下来等。同一作品两次没过，换题，不在同一类小参数上反复调。
3. **主画面通过后做完整版。** 按下面的规矩加故事、互动和声音，在竖屏 `390×780` 和横屏 `844×390` 的模拟手机里各走完一遍，没有报错。
4. **和原作同屏对比。** 相同视口、相近时刻，原作和本作并排看，写下看得出的差距。自动检查只证明能运行，不能代替这一步，也不能代替主人看图。
5. **写说明和预览图。** 见「交付」。
6. **把能重复用的做法写回技能。** 优先补进现有技能；第二个作品也用上时，才新建技能。

## 故事和互动的规矩

- **没有输赢。** 没有分数、敌人、倒计时和失败。每一步都等着孩子，不点就不往下走。
- **下一步点哪里要看得见。** 该点的东西上亮一圈光圈；孩子不知道点哪时，光圈和角色会轻轻招呼。这和氛围场景「藏起来让人发现」的做法相反，三到六岁的孩子不该靠猜。
- **一遍 5 到 8 下，一分钟到一分半。** 每点一下都有一件看得见、听得见的事发生。
- **随便点也有回应。** 点角色会笑、会叫、冒出爱心；点空地有波纹或声响。随便点不推进故事，也不出错。
- **拖动是点的替代，不是唯一方式。** 能拖的地方都能直接点；拖错了位置，东西回到原处再等。
- **画面占满屏幕，不露调试开关。** 只留一个声音按钮；电脑上空格代替点光圈，`M` 开关声音。
- **只重画会动的东西。** 背景画一次缓存起来，每帧只画雨、人、波纹这类在动的东西；静止的屋子和影子只在有东西动时才重算。

## 声音

- **曲子用公有领域的老歌或自己写的曲子**，说明里写曲名和年份。八音盒一类的音色，随着故事每完成一步多加一个声部，最后一步齐奏，夜里放慢放轻。
- **声音在手指抬起时开始。** 手机只在 `pointerup`、`touchend` 或 `click` 时允许启动声音，在按下时调用无效。页面切到后台时挂起 `AudioContext`，回来再恢复；不要在页面隐藏时恢复它。总线、响度和拟音的要求见 [game-audio-soundscape](../game-audio-soundscape/SKILL.md)。

## 字体

中文用开源字体（如霞鹜文楷，OFL 1.1）的子集，只留画面上出现的字。**改了字幕或台词就要重做子集**，否则新字会落到别的字体上。用 [scripts/check-font.mjs](scripts/check-font.mjs) 检查：

```bash
node scripts/check-font.mjs demos/<id>/fonts/book.woff2 demos/<id>/index.html demos/<id>/*.js
```

它列出画面文字中字体缺的字，有缺字时以非零状态退出。`.js` 文件里的 `//` 注释不计入。

## 交付

每个作品一个目录，至少包含：

| 文件 | 要求 |
| --- | --- |
| `index.html` 和程序 | 不请求任何外部网址；`?auto=1` 自己演完一遍（录视频、自检用），`?act=N` 从第 N 段开始，`?mute=1` 静音 |
| `fonts/` | 子集字体和它的许可证全文 |
| `vendor/` | 搬来的第三方代码原样放，附许可证全文 |
| `verify.mjs` | 用 Node 直接运行，至少检查四件事：模块引用的文件都存在、不引用外部网址、字体不缺字、许可证文件在 |
| `preview.jpg` | 三格：封面、中间一步、结尾；图片说明写清三格各是什么 |
| `README.md` | 一段故事、怎么玩（逐步）、启动方式和网址参数、受谁启发、用了谁的东西（内容 / 来源 / 许可表）、程序怎么分、还没确认的 |

「受谁启发」写作者和原帖链接，说清**借了什么**（画面、构图、画法、玩法）和**没用什么**（代码、模型、声音）。把参考帖写成「受 ×× 启发」，不要写成本仓的发布帖。用了 MIT 等许可的原作代码时，逐个文件列出来源、提交和改动。

「还没确认的」照实写：只在模拟手机上走过的，就写只在模拟手机上走过；真手机的流畅度、声音和加载速度没试，就写没试。

## 一个作品算完成

1. 主画面由仓库主人看过并点头。
2. 和原作同屏对比，看不出明显差距。
3. 手机上能完整玩一遍，画面占满屏幕，不露调试开关。
4. 写明受谁启发、用了谁的代码和素材、许可是什么。

## 常见坑

- **看不到原作就开工。** 只凭帖子文字猜出来的画面，和原作对不上，返工比不做更费时间。
- **主画面没点头就做完整版。** 画面方向被否时，故事、声音和互动都要跟着推倒。
- **把探索型氛围场景的「藏起来」用到绘本上。** 孩子找不到下一步就放下手机。
- **加了新台词没重做字体。** 缺的字显示成系统字体，截图里很显眼；交给 `check-font.mjs` 拦。
- **在 `pointerdown` 里启动声音。** 手机上没有声音，电脑上却一切正常，容易漏查。
- **用自动检查通过代替同屏对比和真手机试玩。**

实测依据见 [references/evidence.md](references/evidence.md)。
