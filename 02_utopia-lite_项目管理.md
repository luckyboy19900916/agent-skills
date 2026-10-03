# utopia-lite 项目管理

日期：2026-06-04

## 0. 当前判断

[CONFIRMED] Lite 当前真实进度是：虚拟世界搭建中，搭建完之后接入 Agent Brain；现实世界也在搭建中，但传感器高级凝练事件和 Live2D 高级表现是难点。

[CONFIRMED] Lite 的产品目标不是再写概念，而是做出“数字生命住在硬件里”的可运行样机。

[INFERENCE] 当前 Lite 是三个产品里最应该被当成主工程线推进的项目，因为它同时验证硬件、Agent Brain、现实感知和虚拟表现。

## 1. 当前实施进度

| 工作流 | 当前已完成/已具备 | 仍未完成 | 下一产物 |
|---|---|---|---|
| V1 虚拟感知 | 文档显示 layer2 cabin `VirtualWorldState`、observations、available_actions、C1 adapter、degraded frame、runtime result 回写已有实现和测试记录 | Godot/可视层 live 消费、layer1/layer3 正式化、进程级端口、与 Agent Brain 真实接入 | `Lite_VirtualWorld_闭环样本包` |
| VE1 虚拟执行 | 文档显示 layer2 action validation、candidate freshness、LinkBot 授权、handler 写回、OutputAdapter 字段已实现 | 长任务/异步 timer、layer1/layer3、进程级 VE1 port、可视层结果验收 | `VE1_Action_Writeback_验收日志` |
| C1 连接器 | input admission、Brain context pack、RouteRequest、reality/virtual/perception routing、feedback、attempt registry 已有基础 | 持久 input buffer、虚拟 dialogue display surface、C1 黑盒记录归档、完整 PerceptionCtrl 预算验收 | `C1_双世界路由黑盒日志` |
| R1 现实感知 | 文档显示 L1->L4 主链路、StateHub、FrameBuilder、RE1 capability view 已接；进度约 13/18 | VAD/ASR/声纹、face/object bridge、lane abstraction、高级事实 TTL、真实 worker budget | `R1_高级事件凝练v0` |
| RE1 现实执行 | action/dialogue 进入 RE1、高级表达请求、PerformanceComposer、C1 feedback 已有 | 独立 normalizer、M9 日常/谨慎表达参数、真实 Live2D SDK、短音频、instrument queue 验收 | `Live2D_高级表现v0` |
| 硬件/运行环境 | repo 中已有 device/native/audio/vision/live2d 方向模块 | 真实设备端连续运行、传感器输入稳定、声画延迟、异常恢复未统一验收 | `Lite_样机连续运行报告` |

## 2. Lite 当前不是完成度问题，而是闭环问题

要避免“每个模块都有进度，但产品跑不起来”。Lite 的第一条产品闭环必须是：

```mermaid
flowchart LR
  A["虚拟世界状态"] --> B["V1 生成 RuntimeFrame"]
  B --> C["C1 打包给 Agent Brain"]
  C --> D["Brain M1-M7 tick"]
  D --> E["C1 路由输出"]
  E --> F["VE1 执行动作并写回"]
  F --> G["Godot/可视层可见变化"]
  G --> A
```

第二条产品闭环是：

```mermaid
flowchart LR
  A["传感器原始信号"] --> B["R1 高级事件凝练"]
  B --> C["C1 打包现实事实"]
  C --> D["Agent Brain 决策"]
  D --> E["RE1 表达请求"]
  E --> F["Live2D/声音/文本表现"]
  F --> G["用户感知到她在回应现实"]
```

## 3. 未来 6 周实施计划

| 阶段 | 时间 | 主任务 | 交付物 | 验收标准 |
|---|---|---|---|---|
| L-A 虚拟闭环收口 | 2026-06-04 至 2026-06-10 | 固定 layer2 cabin 的可重复输入和回写路径 | `Lite_VirtualWorld_闭环样本包` | 同一组输入能稳定产生 frame、action、writeback、可见状态变化 |
| L-B 接入 Agent Brain | 2026-06-11 至 2026-06-17 | 用真实 V1 frame 调 Brain tick，不再只跑 fake host | `Lite_Brain_联调日志` | 每次 tick 有 RuntimeFrame、TickResult、RouteResult、ExecutionFeedback |
| L-C M9 参数联调 | 2026-06-11 至 2026-06-24 | 根据 Lite 场景调 M2-M7/M9 参数，包含对话触发的定向记忆检索和保存条件 | `M9_Lite_参数矩阵v0` | 每个参数有默认值、触发场景、失败表现、调优依据 |
| L-D 现实事件 v0 | 2026-06-18 至 2026-07-01 | 把现实输入凝练成高级事件 | `R1_高级事件凝练v0` | 至少 5 类事件可复现：靠近、离开、说话、环境变化、夜间异常 |
| L-E Live2D 表现 v0 | 2026-06-25 至 2026-07-08 | 把 RE1 表达请求映射到 Live2D 高级状态 | `Live2D_高级表现v0` | 至少 8 个状态可驱动，且能恢复 idle、不互相打架 |
| L-F 样机演示 | 2026-07-02 至 2026-07-15 | 虚拟 + 现实 + Brain + 表现合成一条演示 | `Lite_P0_样机视频与日志` | 3 分钟连续演示，附输入日志、Brain 输出、表现结果 |

## 4. 当前最关键任务拆分

### 4.1 虚拟世界闭环

必须产出：

- 固定一组 layer2 cabin 初始状态。
- 固定 10-20 个 available_actions。
- 固定 5 个用户/环境触发事件。
- 每次 Brain 输出都能落到 VE1 action 或明确 fail reason。
- Godot/可视层能看到状态变化，而不是只在 Python 测试里通过。

失败标准：

- V1/VE1 单测通过，但可视层没有变化。
- Brain 输出无法映射到 action。
- 状态写回后下一帧看不到变化。

### 4.2 Agent Brain M9 联调

必须产出：

- Lite 专用 `RuntimeFrame` 样本集。
- M2 注意力预算和现实/虚拟优先级参数。
- M3 行为仲裁参数。
- M4 社交状态参数。
- M5 记忆写入/召回条件，包括用户名称、稳定偏好、关系事实和重要承诺等对话事实。
- M6 计划恢复/重规划条件。
- M7 对话风格、会话风险、表达策略，以及对话中触发定向记忆动作的条件。
- M9 Persona/Expression policy 的 Lite 场景默认值。

这里的对话记忆动作只作为下个大版本的关键修改点，不展开具体设计。方法上可以采用 外部模型的自然语言触发：对话前检索相关记忆，对话中按信息类型提出检索或保存候选；写入仍由 Agent Brain 的 R0/M5 边界校验。

失败标准：

- M9 继续写成概念，不绑定 Lite 场景。
- 参数没有失败表现，无法调。
- 输出不能解释为什么选择某个行为。

### 4.3 现实世界高级事件

必须产出：

- 原始信号到高级事件的 mapping 表。
- 每个事件的置信度、TTL、去抖、合并规则。
- 至少 5 类产品事件：
  - 用户靠近设备。
  - 用户离开设备。
  - 用户开始说话。
  - 房间环境显著变化。
  - 夜间异常/安静守护场景。
- R1 输出能进入 C1，并能被 Brain 看到。

失败标准：

- 只把传感器原始值传给 Brain，没有凝练。
- 事件抖动导致角色反复切状态。
- 现实输入无法解释，也无法 replay。

### 4.4 Live2D 高级表现

必须产出：

- RE1 expression 到 Live2D state 的映射表。
- 现实接触状态：注视、聆听、短回应、等待、恢复 idle。
- 虚拟生活状态：专注、休息、移动、交互、被打断、恢复。
- 冲突处理：说话和动作、注视和 idle、现实打断和虚拟行动。
- 性能验收：延迟、丢帧、恢复、异常 fallback。

失败标准：

- 只有表情切换，没有“行为状态”。
- 每个状态都靠脚本播放，不能由 Brain/RE1 驱动。
- 用户看不出角色在回应现实。

## 5. Go/No-go

当前结论：Continue testing。

继续条件：

- 先完成虚拟闭环，再接 Agent Brain。
- 现实世界不要等所有传感器完美，先做 5 类高级事件。
- Live2D 先验收高级表现状态，不追求一次性完整角色系统。

暂停条件：

- 到 2026-07-15 仍没有连续 3 分钟的 Lite 样机演示。
- Brain 仍只能通过 fake host，而不能吃 Lite 实际 frame。
- 现实事件只能显示数值，不能凝练成产品事件。
