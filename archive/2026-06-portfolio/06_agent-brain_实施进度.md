# Agent Brain 实施进度

日期：2026-06-04

## 0. 当前判断

[CONFIRMED] Agent Brain 当前是共享脑层工程，不是第四个产品项目。

[CONFIRMED] 当前实施进度是 M1-M7 通路完成。

[CONFIRMED] 剩余 M9 涉及各模块算法、参数微调，需要结合 Lite 实际情况实施。

[INFERENCE] Agent Brain 现在的主要风险不是“有没有脑层架构”，而是“在 Lite 真实虚拟/现实输入下，输出是否稳定、可解释、可表现、可调参”。

## 1. 已完成/已具备

| 范围 | 当前证据 | 对产品的意义 |
|---|---|---|
| R0 runtime | repo 中有 `agent-runtime`、host contract、RuntimeFrame/RuntimeTickResult/ExecutionFeedback 方向 | Brain 可以作为宿主可调用运行时 |
| M1-M7 | profile、behavior、social、memory、planning、dialogue 等包和测试目录存在 | 已具备从场景到对话/行为的通路 |
| Lite integration | `integration-lite`、Lite profile、runtime stack 文档存在 | 可以作为 Lite 联调入口 |
| World integration | `integration-world` 和 world host 路线存在 | 可以作为 World 多 Agent/世界接入入口 |
| 测试证据 | repo 中有 m3/m5/m6/m7/r0/cross-module smoke/full-chain 测试 | 通路不是纯设计文档 |

## 2. 还没有完成

| 缺口 | 说明 | 为什么会阻塞产品 |
|---|---|---|
| M9 Persona/Expression 实装和调参 | 需要结合 Lite 场景、输入事件、表达能力设默认参数 | 没有它，角色会像通用 Agent，而不是住在 Lite 里的生命 |
| M2 注意力/预算参数 | 现实、虚拟、对话、打断、空闲状态如何抢注意力未在 Lite 实测 | 角色会反应慢、频繁打断或忽略现实 |
| M3 行为仲裁参数 | 虚拟生活行为、现实回应、恢复 idle 的优先级需实测 | 角色会行为跳变或像脚本播放器 |
| M5 记忆写入/召回 | 哪些现实/虚拟事件、对话事实和关系信息值得记忆，何时召回需调 | 长期陪伴感无法成立 |
| M6 计划恢复 | 虚拟行动被现实打断后如何恢复需调 | 生活感会断裂 |
| M7 对话/风险/风格 | Lite 现场对话、短回应、低打扰风格，以及对话中触发定向记忆动作的条件需调 | 睡眠/桌面场景里容易过度打扰，重要信息也可能只停留在当轮对话 |
| 真实宿主 IO | camera/mic/ASR/Godot/Live2D/App 等真实输入输出未统一验收 | Brain 能跑，但产品不可见 |

## 3. M9 必须绑定 Lite 的输入输出

M9 不再按概念推进，而按 Lite 样本推进。

必须收集的 Lite 输入：

| 输入类型 | 来源 | 用途 |
|---|---|---|
| 虚拟世界状态 | V1 layer2 cabin / Godot runtime | 决定角色当前正在做什么、能做什么 |
| 虚拟 action list | V1/VE1 | 约束 Brain 输出不能乱发动作 |
| 现实高级事件 | R1 | 决定是否打断、注视、回应、守护 |
| RE1 capability view | RE1/R1 | 决定能不能说话、显示、发声、Live2D 表现 |
| C1 route result | C1 | 验证输出是否被正确路由 |
| execution feedback | VE1/RE1 | 让 Brain 知道动作成功、失败或被降级 |

必须产出的 Brain 输出：

| 输出类型 | 用途 | 验收 |
|---|---|---|
| 可解释 action | 让 VE1/RE1 能执行 | 每个 action 有 target、reason、confidence、fallback |
| attention decision | 处理现实/虚拟抢占 | 能解释为什么回应或不回应 |
| memory decision | 决定写入和召回 | 同一事件能影响后续行为 |
| dialogue memory action | 让 M7 在对话中提出定向检索或保存候选，例如用户名称、稳定偏好、关系事实和重要承诺 | 每次候选都有来源、类型、触发原因、是否写入和失败原因 |
| dialogue/expression policy | 驱动 Live2D/声音/文字 | 能映射到 RE1/Live2D 状态 |
| recovery plan | 被打断后恢复生活 | 中断后能回到合理状态 |

M7 的对话记忆动作只写到计划层，不在本文展开具体工具协议。方法上允许采用 外部模型的自然语言触发：对话前可按当前关系、场景和用户输入检索相关记忆；对话中可由自然语言判断触发特定类型的检索或保存候选。真正写入仍要经过 R0/M5 的公开边界，不能让 M7 直接改长期记忆。

## 4. 未来 6 周实施计划

| 阶段 | 时间 | 主任务 | 交付物 | 验收标准 |
|---|---|---|---|---|
| AB-A 样本合同冻结 | 2026-06-04 至 2026-06-10 | 从 Lite 收集最小 RuntimeFrame/Action/Feedback 样本 | `Lite_RuntimeFrame样本集v0` | 至少覆盖虚拟 idle、虚拟行动、现实靠近、现实说话、环境变化 |
| AB-B 虚拟闭环联调 | 2026-06-11 至 2026-06-17 | 用 Lite V1 frame 跑 Brain tick 并回到 VE1 | `Brain_Lite_VirtualLoop日志` | 每次 tick 可追踪到可见虚拟状态变化 |
| AB-C 参数矩阵 v0 | 2026-06-11 至 2026-06-24 | 建 M2-M7/M9 参数表，包含 M7 对话触发的定向记忆检索和保存条件 | `M9_Lite_参数矩阵v0` | 每个参数有默认值、触发条件、失败表现、调优依据 |
| AB-D 现实事件联调 | 2026-06-18 至 2026-07-01 | 用 R1 高级事件驱动 Brain 决策 | `Brain_Lite_RealityLoop日志` | 至少 5 类现实事件能得到稳定回应或忽略决策 |
| AB-E 表现策略联调 | 2026-06-25 至 2026-07-08 | 输出可映射到 RE1/Live2D | `ExpressionPolicy_Live2D映射v0` | 至少 8 个表现状态可驱动并可恢复 |
| AB-F 产品验收 | 2026-07-02 至 2026-07-15 | 支撑 Lite 3 分钟样机演示 | `AgentBrain_Lite_P0验收报告` | 有输入、决策、路由、执行、反馈、可视结果六件证据 |

## 5. 最小测试

最小测试不是再跑全量单测，而是做一条产品可见闭环：

```text
输入：
1. 角色在虚拟舱内做一件事。
2. 用户靠近并说一句话。

期望：
1. Brain 判断是否中断虚拟行动。
2. RE1/Live2D 进入注视/聆听/短回应。
3. VE1 记录虚拟行动被暂停或稍后恢复。
4. 事件或对话事实进入记忆候选，或者被明确丢弃。
5. 关键对话事实在后续 tick 可被定向召回。
6. 可视层能看到状态变化。
```

通过标准：

- 有一份 RuntimeFrame JSON。
- 有一份 RuntimeTickResult JSON。
- 有 C1 RouteResult。
- 有 VE1/RE1 ExecutionFeedback。
- 有对话记忆候选、写入/丢弃结果和后续召回 trace。
- 有屏幕可见结果或视频。

失败标准：

- 只在单测里通过，用户看不到变化。
- Brain 输出无法路由到 Lite 动作。
- 现实输入导致角色状态抖动。
- 参数不可解释，无法复现调优。

结论：Agent Brain 当前 Continue testing；不建议继续单独扩 M9 概念，必须绑定 Lite 样机闭环调参。
