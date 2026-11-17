# Subagent 研究基线

## 第一性原理

Subagent 不是人物模拟，而是一个具有独立上下文、工具、预算和执行轨迹的有界决策循环。相对单一主对话，它只能提供五种新增能力：

1. 独立上下文窗口。
2. 独立搜索和推理轨迹。
3. 可并行的计算时间。
4. 与原判断隔离的验证路径。
5. 更窄的工具、权限和提示词边界。
6. 对一个明确问题持续分配注意力，而不与父线程其他责任竞争。

如果任务不需要这些增量，增加 Agent 不会自然增加智能。此时更强模型、更高推理深度、更好的工具或更清楚的单 Agent 提示词通常更直接。

## 净收益模型

主对话不需要机械评分，但应理解以下关系：

```text
Subagent 净收益
= 覆盖收益 + 并行收益 + 独立验证收益 + 上下文隔离收益
- 切分成本 - 信息压缩损失 - 协调成本 - 验收成本 - 状态冲突风险
```

“复杂”“仓库很大”“模型更便宜”都不是独立收益项。只有它们进一步造成覆盖、并行、独立性或上下文问题时，才值得考虑 Subagent。

## 对比证据

### 广度优先研究

Anthropic 的 Research 系统使用中心编排者和并行 Subagent。其内部评估中，强主模型加多个较轻工作模型相对单一强模型提升 90.2%，尤其适合同时追踪多个独立方向；但多 Agent 系统约消耗普通聊天 15 倍 Token。该结果支持高价值、可并行的广度研究，不支持普遍增加 Agent。

来源：[How we built our multi-agent research system](https://www.anthropic.com/engineering/multi-agent-research-system)

### 可并行任务与顺序任务

Google Research 对 180 种 Agent 配置的控制实验显示：中心化多 Agent 在可并行金融分析上相对单 Agent 提升 80.9%；在严格顺序规划上，所有多 Agent 结构下降 39% 到 70%。完全独立的多 Agent 还会显著放大错误，中心编排者能部分抑制传播。

来源：[Towards a science of scaling agent systems](https://research.google/blog/towards-a-science-of-scaling-agent-systems-when-and-why-agent-systems-work/)

### 超长上下文

Google 的 Chain-of-Agents 让 Worker 分段读取、更新必要证据，再由 Manager 综合。在长文本问答、摘要和代码补全中，相对 RAG、截断或完整上下文基线最高提升约 10%。其价值来自交替读取和处理，不是 Agent 自由讨论。

来源：[Chain of Agents](https://research.google/blog/chain-of-agents-large-language-models-collaborating-on-long-context-tasks/)

### 单 Agent 基线

OpenAI 建议先最大化单 Agent 能力。只有复杂条件逻辑、重叠工具或持续错误无法通过更清楚的工具和提示词解决时，才拆分多个 Agent。单 Agent 更容易维护、评估并保留完整语义。

来源：[A practical guide to building AI agents](https://openai.com/business/guides-and-resources/a-practical-guide-to-building-ai-agents/)

OpenHands-Versa 也展示了少量通用工具的单 Agent 可以在多个任务基准上达到或超过专用多 Agent 系统。它说明架构复杂度不能替代模型、工具和反馈循环质量。

来源：[OpenHands-Versa](https://openreview.net/forum?id=6HF55i7bca)

## 工程结论

### 默认使用中心化编排

主对话负责目标、任务切分、权限、运行时、结果综合和最终验收。Subagent 是有界 Worker，而不是平级自治组织。去中心化自由交流会增加通信、错误传播和责任模糊。

### 编码比开放研究更难并行

代码工作通常共享状态并具有严格前后依赖。适合委派的是只读探索、独立证据、非重叠实现、测试分析和独立复核；核心补丁应由一个明确 Writer 负责。并行写入必须使用隔离工作树或不重叠所有权。

### 大上下文先判断可分解性

- 可按问题独立切分：使用并行证据或证据到判断流水线。
- 高度耦合：保留在高能力主线程，使用阶段笔记和来源索引。
- 部分可切分：Agent 处理外围证据，主线程保留语义核心。

上下文包应传递目标、绝对路径、已确认事实、权限、验收和停止条件，而不是复制父对话历史。

### Agent 数量从最少开始

- 单一独立切片：一个 Agent。
- 两个独立证据域：两个 Agent。
- 第三个 Agent 只在存在第三个真实问题域或高价值判断阶段时加入。
- 专家冲突默认两个 Role。
- 大规模开放研究可以更多，但必须有明确分区、足够价值和专门评估。

Agent 数量解决覆盖和独立路径；模型等级解决单条路径的能力；推理深度解决单条路径投入多少检查。三个旋钮不能互相替代。

## 对本设计的约束

1. 点火器只提示质量瓶颈，不输出固定路线。
2. 主线程和单 Agent 必须作为正式对照组保留。
3. 普通编排采用中心 Manager 模式。
4. 证据 Agent 不得直接生成高风险最终结论。
5. 判断 Agent 必须复查决定结论的原始材料。
6. 评估必须同时测量正确性、覆盖、时间、Token、重复工作和验收成本。
7. 没有稳定净收益的路线应删除，而不是仅因为已经实现就保留。
