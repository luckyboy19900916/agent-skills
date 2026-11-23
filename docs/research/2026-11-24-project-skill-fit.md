# 哪些技能和插件值得用于我们的项目 · 2026-11-24

## 决定

1. **Owl 先做 Sleep，再把同一套对照法带到 Focus。** 已经有源图、可运行客户端和历史评审。新增价值最大的是把同一状态带到真机核验。
2. **Minigames 先做发布前试玩。** 六款已有仓内盲测，下一轮优先补进游戏后的第一个真实动作、手机手感和平台回调。只有在实际游戏内看得到的资产才进入动画或商店视频生产。
3. **Utopia 先试一个离线回归分析。** 选一个已知行为变化，用已有回放构造样本、分母和反例。分析能否说准变化发生在哪里，再决定是否做看板。
4. **按任务选择。** 外部目录中的 65 个插件和仓库里的 507 个技能文件是发现范围。下面的优先级取决于我们的输入、剩余问题、设备和验收成本。

### 优先级怎么读

5/5 表示已有本项目的对照结果、同类任务可直接复用；4/5 表示已有相应产品、输入与验收条件，新增能力仍需试点；3/5 表示需要素材、数据、设备或阶段先到位；2/5 表示当前只适合研究或小范围文档工作。这是采用优先级，未测量节省工时或商业回报。

## 全项目覆盖

本次以账户下可见的 22 个 GitHub 仓库为边界，读取 14 个未归档仓的产品定义或 README。下表列全 14 个。8 个已归档仓单列在后。判断各项目当前事实时以它自己的设计与状态文档为准。

| 仓库 | 优先级 | 值得用在哪里 | 第一项可以验收的结果 |
| --- | --- | --- | --- |
| `sleep` | 5/5 | 本仓 `screen-motion-qa`、`app-design-pipeline`；有 adb 时加 Android Emulator QA | 同一时间、视口、睡前状态对照源图。WebView 像素场景与原生面板分别观察，模糊及触感上 Android 真机复核 |
| `focus` | 4/5 | 本仓画面对照、Expo、Android QA；有实际设计源文件再用 Figma | 对照 ADR-0046「灯下」目标，在 Web、iOS、Android 记录同一面板开合和完成时刻。按产品 ADR-0048 处理基准改动 |
| `owl-spatial-companion` | 3/5 | Product Design 的旅程审计与构想；需协作画布时再接 Figma | 梳理一条从认识 Owl 到回到独立 App 的旅程，标明 Focus、Sleep、Letter 和硬件各自负责什么、哪些依赖尚在规划 |
| `dot` | 5/5 | 本仓 `concept-to-print`，用真实轮廓与机械参数筛选生成模型 | 沿用已批准的正侧视图比较眉、耳、轮廓和净空；切片后单独记录试装。轮廓高分不能代替装配 |
| `owl-operations` | 3/5 | Creative Production、Canva 或 Adobe 生成渠道稿；Data Analytics 分析转化 | 用一个已验证样品做两版不同受众的同事实文案，逐项核对可兑现的主张；由获授权的人对外发布 |
| `utopia-agent` | 4/5 | 本仓 `falsifiable-design-loop` 配 Data Analytics 的 `validate-data`、`metric-diagnostics` | 用两版脱敏离线回放解释一个行为变化，报告样本数、分母、版本和反例，再按 `docs/STATUS.md` 校准。产品范围及开发接手沿用 `docs/ROADMAP.md`、`HANDOFF.md` |
| `utopia-realm-foundation` | 4/5 | 数据校验与可重放断言 | 从同一快照执行动作、恢复后重放，比较事件与权威终态。本仓拥有 Headless 世界语义，可视化放在消费端 |
| `utopia-world` | 4/5 | Build Web Data Visualization，按事件调查世界状态 | 从一条 HTTP/WS 动作追到裁决、事件与快照，能点回原始证据才考虑扩成看板 |
| `utopia-emergence` | 4/5 | Data Analytics、Notebook 和可证伪实验设计 | 保留多种子分布、失败样本和复跑输入，区分研究结题、工程通过和产品就绪 |
| `utopia-digital-human` | 4/5 | 本仓 `screen-motion-qa`；需要审片时用 Remotion | 用相同合成事件喂给 Lynn 和虚拟店长两个宿主，核对状态切换、时间戳和掉帧。两者共享表现合同 |
| `utopia-ai-constitution` | 2/5 | 图示与设计审查 | 阶段 3 先画出权限冲突案例，分别标业务判断和宪政裁决；待公共接入定义后再评估执行插件 |
| `ai-minigames` | 5/5 | 本仓 `game-release-playtest`、`sprite-animation-pipeline`，参考上游 Game Studio | 按每款唯一设计、指定构建和真实输入验证；下一节给出逐款范围 |
| `interesting-demos` | 3/5 | 项目匹配时用 image-to-code、动画分帧或浏览器回放 | 只收可独立运行、来源清楚、具备再分发依据且和原版做过同操作对照的复刻 |
| `agent-skills` | 4/5 | Plugin Eval 的 `evaluate-skill` 配仓内检验和有对照的产品任务 | 对同一任务比较已有方法和候选方法，记录额外发现、误报及所需时间，再决定是否收进共享入口 |

归档仓为 `autonomous-society-demo`、`city-matchmaker-network`、`isnooze`、`utopia-agent-brain-lynn`、`utopia-agent-brain-m2-baseline`、`utopia-agent-brain-npc`、`utopia-lite`、`utopia-ship-sandbox`。只作历史样本；现行职责优先查维护中的产品仓。

## Minigames 逐款取舍

本次通过 GitHub 实读登记表和 14 份产品设计/状态文件。产品仓登记的 1 个可玩实验为 Boogie Switch，5 类调研覆盖机制、复活、同人、社区发现和网页重做。六款预提交盲测已完成；真人、实体设备和平台验证应分别记账。以下是建议的下一项验收。

| 游戏 | 对应能力 | 本轮建议验证 |
| --- | --- | --- |
| 猫头鹰回巢 Hootnest | 游戏试玩、精灵动画；有游戏内实录时可用 Remotion 裁切商店预览 | 在手机上看第一关动作与关键轮廓能否读懂；逐帧核对扑翼锚点，商店实录应与同一发布版本一致 |
| 风邮试飞 Windpost | 游戏试玩、数据诊断 | 触屏完成一次起飞、拾取、落地和领取邮票，复开后核对 Daily Letter 和进度 |
| 林地值守 Woodland Watch | 游戏试玩、性能采样 | 真机跑一轮波次，记录 GLB 加载、操作反馈和 HUD 遮挡；保留设备型号和帧时间 |
| 翼下救援 Skyhook Rescue | 游戏试玩、平台回调验证 | 找第一次玩的人试第一关，记录能否在设计要求的 10 秒内学会按住挂钩、松开飞出；另查激励广告回调 |
| Owlwake | 游戏试玩、平台存档验证 | 实际触发暂停、恢复、过关、退出、重新进入，用平台账号验证存档恢复 |
| Owlwick | 游戏试玩、发布包检查 | 英中各过同一首关，在手机核对文本与点击范围，核对首次加载的实际包体 |
| 余烬航令 CF-001（冻结） | 历史研究 | 保留停项依据。若评估新提案，先解决留存及网页冷启动假设 |
| Boogie Switch（实验） | 轻量玩家测试 | 从第一次看到画面到第一次理解输入计时；得到可重复的核心玩法证据后再讨论上架门禁 |

## 如何选工具和设备

| 工具或方法 | 采用条件 | 何时值得付接入成本 |
| --- | --- | --- |
| 本仓七个方法 | 六个显式方法按任务启用；`task-orchestrator` 维持自己的调用规则 | 首先复用已有流程与脚本。iMac 的 Codex 技能目录看到了全部七个，Linux 同目录未看到这些安装副本，共享入口可直接读仓库文件 |
| iMac 本地工具 | `owl-ios-design-director` 带有具体机器路径，`strong-design-router` 面向高影响架构取舍，`ui-ux-pro-max` 有通用视觉资料 | Focus 采用产品仓记录的基准。本机资料可作参考；跨设备交接传可读取的源图和版本 |
| Game Studio、Product Design、Expo、Android QA | 先有构建、目标图或原生环境，按具体技能选择 | UI 对照和试玩先用已有环境；安卓模拟器需要 adb。游戏的真人体验或实体机表现需独立采集 |
| Figma、Canva、Adobe、Remotion | 有可读的源稿、样品或游戏实录，再检查登录、素材许可与渲染能力 | 适合需要协作源稿或多比例导出的阶段。iMac 缓存出现 Figma、Canva、Remotion、Game Studio、Data Analytics、GitHub；缓存目录只证明包曾到位 |
| Data Analytics、Build Web Data Visualization、Plugin Eval | 先有脱敏样本、版本、可比较基线与验收问题 | 首次用离线文件即可验证分析价值；有重复决策需求再接实时数据或建看板 |

## 证据与限制

- 11 月 17 日的仓内记录：Sleep 的 9 个已知问题中命中 3 个、部分命中 1 个；另有 4 个新问题核实，产品意图误报 0 个。Skyhook Rescue 注入 2 个缺陷，玩家式试玩抓到 2 个，原冒烟检查抓到 0 个。两次都是小样本。Dot 的轮廓实验能复算分数，但盲评仍发现眉形问题。[历史对照](2026-11-17-official-workflow-trials.md)
- 本轮用 GitHub 读取 Utopia 的当前状态文件并复算了一个开发审计指标：34 / 93 = 36.6%。93 是 M2～M10 已冻结原功能的分母，34 是已按编号归回设计评价的下限。上批 26 项与它有重叠，整个仓库仍缺去重分母；这个百分数不能用于表示全产品完成度。这是对状态文档的核算，还没有运行 Data Analytics 的离线回放试点。
- 本轮读取的项目快照：`ai-minigames` `f2da85242ea7`、`focus` `d405e750737e`、`sleep` `472a7da92a5f`、`utopia-agent` `2b05a1319a2c`。Utopia 的插件适配属于基于仓库材料的试点判断，本轮没有测得它对开发效率或行为质量的提升。
- [本轮插件实测与复算方法](2026-11-24-codex-plugin-trial.md) · [此前 Sleep 和 Hootnest 的流程复刻](2026-11-17-official-pipeline-replication.md) · [设计入口](../../DESIGN.md)
