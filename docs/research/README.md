# Research

方法的实测记录和下一步研究。结论写回对应 skill 的 `SKILL.md` 和 `references/evidence.md`；这里只放过程和议程。

## 记录

| 日期 | 内容 |
| --- | --- |
| 2026-12-21 | [信息分流与完整能力交付](2026-12-21-decision-flow-and-delivery.md) · 从反复返工与打断中提炼两项方法，核对安装、调用与角色提示 |
| 2026-12-14 | [互动绘本复刻提炼记录](2026-12-14-picture-book-distillation.md)：interesting-demos 30 本互动绘本写回新增显式 `interactive-picture-book` Skill，补 `game-audio-soundscape` 的手机声音解锁，记录未写回的建模帖 |
| 2026-12-02 | [X28 Mastercraft 实战提炼与跨模型实测记录](2026-12-02-x28-mastercraft-distillation.md)：S02/S03 活动件 GLB、S05 交互可访问性、51 张抗毛边 2D 资产、GPU 权威形变与多视口构图、跨模型审图反自欺规律，以及新增显式 `atmospheric-micro-experience` Skill 实证 |
| 2026-11-30 | [`ui-draft-pipeline` v1 失败复盘与 v2 成品工艺重校准蓝图](2026-11-30-ui-draft-v2-craft-recalibration.md)：PO 实图证伪、苦行极简偏置根因定位、开源成品工艺调研与 Round 2 校准量表 |
| 2026-11-30 | [三大官方 UI/前端设计技能综合评估与 0→1 起稿蓝图](2026-11-30-big-three-ui-skills-synthesis.md)：Anthropic、Google、OpenAI 四仓核验与 `ui-draft-pipeline` 设计蓝图 |
| 2026-11-24 | [Codex 插件实测与原帖核验](2026-11-24-codex-plugin-trial.md) |
| 2026-11-24 | [Owl、Utopia、Minigames 与全项目适配评估](2026-11-24-project-skill-fit.md) |
| 2026-11-17 | [三条官方工作流的实测核验](2026-11-17-official-workflow-trials.md)：App 画面与动效、网页游戏试玩、概念图到 3D 打印 |
| 2026-11-17 | [复刻官方完整流程](2026-11-17-official-pipeline-replication.md)：Product Design 全链路用在 Sleep 首页，sprite-pipeline 加 game-playtest 用在 Hootnest 扑翼 |

## 下一步：适配到各产品

每个方法先在一个产品上跑通，再推广。产品仓只写入口和本产品的参数，方法本身在这里改。

| 产品 | 方法 | 要补的 |
| --- | --- | --- |
| Sleep（像素睡前 App） | screen-motion-qa、app-design-pipeline | 首页已跑完全链路；面板动效和安卓模糊待真机；其余七屏按审计结果排队。把 PRODUCT §7.5、§9.0–§9.2.1 整理成可直接放进提示的约束段 |
| Focus（Expo App） | product-loop、screen-motion-qa、app-design-pipeline | 2026-11-29 按 product-loop 整改文档：取消规格先行，「灯下」降为现行实现，视觉按共同宪章重新设计（Focus PLAN 阶段 A2）。A2 选定方向之前，app-design-pipeline 和 screen-motion-qa 的源目标不再是「灯下」概念图包；整改是否真的降低了后续改动的阻力，等 A1、A2 的第一批实际改动再看 |
| ai-minigames（网页小游戏） | game-release-playtest、sprite-animation-pipeline | 每个游戏首次使用时的校准；和仓内 `game-dev-workflow` 的发布门禁怎么衔接；Hootnest 商店封面和视频换成扑翼；game-ui-frontend 审各游戏 HUD 尚未试 |
| Dot（陪伴硬件） | concept-to-print | 眉额、耳尖等特征门禁的量法和容差；12 件套拼盘要更大内存的机器（切片报告 2026-11-17 已补）；有机外壳的 CAD 曲面重建（付费，由用户决定） |

## 下一步：批量生产

目标是同一套方法能用在很多 App 和游戏上，而不是每个产品重新搭一遍。待研究：

1. **产品适配文件。** 每个产品仓放一份小文件，声明画面入口、固定状态、源目标、产品规则所在路径和门禁阈值。skill 读这份文件，不再把产品细节写进 skill。
2. **可重复的流水线。** 截图、拼图、帧条带、试玩、轮廓打分都已有脚本；把它们串成一条命令，产物按日期落在产品仓的忽略目录里。
3. **新产品起步模板。** 新 App 或新游戏从模板开始，适配文件和门禁一开始就有。
4. **持续检查。** 哪些门禁适合放进 CI 每次跑（冒烟、轮廓分），哪些只在发布前跑（独立试玩、盲评），哪些必须人看（审美、手感）。
5. **成本。** 每类评审一次的时间和费用，决定哪些能批量跑。

每项都要先在一个产品上实测，拿到和 2026-11-17 同样的对照数据，再写进 skill。
