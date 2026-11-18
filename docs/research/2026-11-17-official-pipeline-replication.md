# 复刻官方完整流程（2026-11-17）

同日上午的[实测核验](2026-11-17-official-workflow-trials.md)只验证了官方链路的最后一步：App 的 design-qa、游戏的 game-playtest。它们能守住偏差、抓出缺陷，但提不了品位，也做不出新内容。

这一轮把两条官方链路从头到尾在真实产品上跑完，并直接改了产品：

- **OpenAI Product Design**：用在 Sleep 小屋首页；
- **OpenAI game-studio 的 sprite-pipeline 加 game-playtest**：用在 Hootnest 的飞行扑翼。

由此写成 [app-design-pipeline](../../skills/app-design-pipeline/SKILL.md) 和 [sprite-animation-pipeline](../../skills/sprite-animation-pipeline/SKILL.md)。

## 官方完整链路和我们原来用到的

| 官方链路 | 完整步骤 | 原来用到 | 这一轮 |
| --- | --- | --- | --- |
| OpenAI Product Design | get-context → audit → ideate（三张图，人选）→ image-to-code → design-qa（阻塞门，P0–P2 清零） | 只有 design-qa | 全链路，Sleep |
| Anthropic frontend-design | AI 界面默认套路清单；两遍定 token；把大胆集中用在一处 | 没用 | 写进出图提示当反例 |
| Anthropic 长程 App harness | 生成和评审分开，评审尺度用样例校准 | 部分（Codex 独立评审） | 盲评，尺度用产品负责人的历史决定 |
| OpenAI game-studio | 路由（幻想与动词 → 核心循环 → 技术栈 → 早做 UI → 资产 → 试玩）；web-game-foundations；game-ui-frontend；phaser / three / r3f；sprite-pipeline；web-3d-asset-pipeline；game-playtest | 只有 game-playtest | 加上 sprite-pipeline，Hootnest |

官方插件取自 [openai/plugins](https://github.com/openai/plugins)（`plugins/product-design`、`plugins/game-studio`，提交 d420d13）和 [anthropics/skills](https://github.com/anthropics/skills)。

## 试点一：Sleep 小屋首页（Product Design 全链路）

**验收。** 睡前打开 App，五秒内知道今晚几点开始渐暗、声音开着没有，一下就能开始。看手机视口的真实客户端截图。

**过程。**

1. **审计。** 八屏旅程里，问题最大的是首页。实心琥珀按钮是全屏最亮最暖的东西，压过了画里的灯和窗；“今晚”一栏是 SaaS 卡片的套路（小标签、摘要行、箭头、大按钮）。
2. **三个方向。** 每个方向用 Codex 单独出一张图，以当前截图做底，提示含产品规则原文和 frontend-design 反例：
   - 题字：不加框，字落在画的暗处；
   - 床头钟：大数字加横条；
   - 常驻低面板。
3. **选。** 官方要求人选。产品负责人只在最后评，所以改为 Codex 盲评：选项改名、打乱顺序，尺度用产品负责人以往的否决和认可。
   - 打分（设计质量 / 独创 / 工艺 / 可用）：现状 4/3/5/7，题字 8/8/7/7，低面板 5/5/6/8，床头钟 6/6/7/8。
   - 结论：选题字，合并低面板的静音图标和床头钟“直接写钟点”的做法。与我事先写下的判断一致。
4. **定目标。** 合并方向出一张首页图，打开面板时的状态再出一张。
5. **实现**，在 Expo 客户端：
   - 首页“今晚”改为题字：钟点、渐暗、声音、音乐，下面是描边胶囊按钮；
   - 面板加毛玻璃和 1 像素琥珀描边；
   - 面板升起时画面上移，让开主体；
   - 中文随 App 带思源宋体子集。
6. **门禁。** 同视口拼图，Codex 按官方 design-qa 原文加产品规则评审。首页第 1 轮通过；面板 blocked 4 轮后通过，共 6 轮，剩 1 条 P3。

**和官方不同的地方。**

| 官方 | 实际 | 原因 |
| --- | --- | --- |
| 人选方向 | 盲评模型选，人最后批 | 产品负责人只在完成时评 |
| design-qa 直接给结论 | 每条意见人工复核 | 评审看错 2 条；面板材质一轮说“太黑”、下一轮说“太亮”，取两轮之间的值后通过 |
| 截图即可 | 固定状态、按真实元素范围点按 | React Native Web 不支持 `hitSlop`，点偏会截到错误状态 |

**顺带修掉的老问题。**

- 夜里打开时，第一处的地名字幕被控制条压住后就不再出现；
- 地名的中文退回了黑体：Cormorant 没有中文字形。

**未覆盖。**

- 面板滑出的连续动效：软件渲染下掉帧约 0.3 秒，要真机看；
- 安卓上的模糊效果；
- 产品负责人的审美批准。

产品取舍记在 Sleep PRODUCT §3.2、§7.1、§7.2、§7.5、§12。

## 试点二：Hootnest 飞行扑翼（sprite-pipeline 加 game-playtest）

**验收。** 猫头鹰从书架飞回窝时，翅膀真的在扇（四帧，每帧 60 毫秒），五个品种都对，羽色不闪，落窝位置不变。看真实构建里的逐格截图。

**过程。**

1. **种子。** 用游戏里正在用的那张飞行图，跑官方 `build_sprite_edit_canvas.py`。画布铺成纯品红，因为图像模型不能输出透明，而叶子鹰身上有绿色。
2. **一次生成整条。** 每个品种一次，共 5 张，五个都第一次就成功。
3. **抠像。** 用仓里原有的 `chroma_key_magenta`。
4. **缩放与对齐。** 官方 `normalize_sprite_strip.py` 不能直接用：
   - 生成图 2172 像素宽，不保持画布比例，锁回的第 1 帧只有其他帧的一半大；
   - 按外框底边对齐，身体会随翅膀上下跳。

   改为先按第 1 帧和原图的比例缩放，再按头部模板对齐。
5. **不锁回第 1 帧。** 原飞行图烘焙后有浅色斑块，生成帧没有，锁回会每拍闪一次。
6. **进游戏。** 走原有的羽色烘焙，四帧共用原飞行图的明度区间。原 25 张烘焙图重烘后不变。测试 251/251，构建大 0.34 MB。
7. **逐格核对。** 软件渲染下实时录屏只抓到 1 帧，放慢 Web Animations 也无效。改为冻结所有动画、每 20 毫秒截一格：帧序、位置和落窝都对。
8. **透明边缘。** 每帧偏品红的边缘像素最多 4 个，白底、绿底上都看不出残边。
9. **独立评审。** Codex 只读，提示里放 game-playtest 原文、试玩清单和 sprite-pipeline 的质量门。结果 P0–P3 都没有。

**未覆盖。**

- 实时手感，要真人或真机；
- 商店封面和宣传视频里还是旧的静止飞行图。

产品记录在 ai-minigames 的 `games/hootnest/docs/DESIGN.md` §六 和 `docs/status.md`。

## 游戏工作流全图

ai-minigames 仓里已有自己的完整前段，比 game-studio 路由更细：

- 调研：五类来源；
- 项目定义：game-project-brief，写玩家、核心循环和假设；
- 核心 Demo，可以是灰盒：game-demo；
- 概念图和概念视频；
- 完整样板，并实测成本：game-vertical-slice；
- 试玩、制作发行、复盘。

所以官方前段的“幻想与动词 → 核心循环”不缺，缺的是下面几块：

| game-studio 部分 | 我们 | 状态 |
| --- | --- | --- |
| 路由与核心循环 | 仓内 game-dev-workflow、game-project-brief、game-demo | 已有，不重复 |
| game-playtest | game-release-playtest（发布前）；仓内 game-playtest（各阶段） | 已实测 |
| sprite-pipeline | sprite-animation-pipeline | 本轮实测 |
| game-ui-frontend（保护画面、避免 SaaS 式 HUD） | 无 | 未试。各游戏的 HUD 尚未按它审过 |
| web-game-foundations（模拟与渲染分离、输入动作表、资源清单） | 各游戏自定 | 未对照 |
| web-3d-asset-pipeline | 无 | 未试。仓内只有 ember-command 用 three，Owlwake、Owlwick 是 2D 画布 |

## 当日补做：Focus 与 Dot

- **Focus（规则审计，不是门禁）。** 「灯下」概念图包不在这台机器上，按官方 design-qa 规则，图对图门禁只能判 blocked。改为按官方 audit 方法，用 Expo Web 开发版和演示场景「概念图示例」截核心旅程 14 屏，Codex 只读评审，评审依据是宪章、ADR-0046 和 visual／text／motion 规格原文。
  - 结果：评审报 2 条 P1，人工复核后都属实；人工另加 2 条。
  - 其中 2 条是规格互相矛盾，交给用户定：收尾页的出口规则，以及做满后的建议时长。
  - 来往页灯光被截断：在浏览器里逐层取背景，定位到展开信纸静止时仍铺实底。
  - 当时按 Focus 宪章第 12 条最严的读法，没有改代码，只写进 Focus 台账和待决事项。2026-11-18 起，Focus ADR-0048 规定：把代码修回已写规格的缺陷直接做；只有改设计才要先改规格、经用户确认。
  - 2026-11-18 修好灯光截断。冻结页面时钟逐帧核对展开动效时，又发现从桌面打开来往时，整段信封动作被一层从第一帧就不透明的底面盖住，一并修好（方法见 screen-motion-qa）。两项待决按用户的建议定为 Focus ADR-0049 并实现。
  - 环境问题：本机 Focus 没有 `node_modules`；跑了 7 天的 Metro 转换进程已经崩溃。本轮装依赖、自起 Metro，截完后都撤掉了。
- **Dot（切片与布局）。** 授权后装了 KiCad 10.0.8 和 PrusaSlicer 2.7.2，从官方压缩包取了 Blender 4.5。
  - 切片：v8 四个打印件切片无警告。12 件套拼盘生成时要超过 5.6 GB 内存，8 GB 机器做不了。
  - Zener → KiCad 布局：在 KiCad 9 下失败；在 KiCad 10 下原样重跑通过，2 个元件、3 个网络，DRC 只剩该例本来没有的板框和布线。
  - 内存事故：第一次 Blender 构建在没有额外交换空间时触发内存不足，内核顺带杀了另一个用户的进程。之后重任务一律设为内存不足时先被杀（`oom_score_adj` 1000）、最低优先级，并临时加交换空间。

## 成本

- 只用 Codex（订阅内），没有用 Flow 积分，没有其他付费。补做的软件都是免费开源版本。
- Sleep：出图 5 张（3 个方向 + 2 张目标），盲评 1 次，design-qa 6 轮。
- Hootnest：出图 5 张，评审 1 次。
- 每张图约 1 分钟；每轮评审 1–3 分钟。8 GB 机器上全部串行。
- 每步只跑一次，没有方差。

## 结论

- **品位来自链路的前半段。** 原来只用尾巴，所以只能守住偏差。把前半段补上就能提高品位：App 是先出图、再挑方向；动画是整条一次生成，再按不动的部位对齐。
- **官方脚本照用，但要在真实产品上验。** 两处需要替换：
  - 外框底边对齐，换成锚点对齐；
  - 人选方向，在产品负责人缺席时换成校准过的盲评。

  还有两处需要补：中文字形；在软件渲染下用逐格截图代替实时录屏。
- **评审意见不能直接照做。** 6 轮里有 2 条看错，还有 1 次来回摇摆。每条意见都要人工复核。
