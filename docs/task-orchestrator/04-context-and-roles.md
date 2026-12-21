# Role、提示词与上下文

## 三层结构

未来 Skill 分为三个相互独立的层次：

1. **流程选项**：主线程、Sidecar、流水线、复核、面板和持续任务。
2. **Role 模板**：规定专业关注点、证据责任、权限和输出契约。
3. **任务提示词**：由主对话根据当前目标、材料和验收标准动态生成。

Role 不应固定路线、模型或推理深度。它可以给出最低能力建议，但最终运行时由主对话结合任务后果、歧义和平台能力选择。

## Role 目录

Role 应按它承担的认知责任组织，而不是按人物名称堆叠。

### 证据 Role

- Evidence Extractor：提取来源、事实、冲突和未知项。
- Repository Explorer：追踪结构、依赖、入口和关键调用链。
- Test Evidence Analyst：核对测试、构建、运行和发布证据。
- Summary Worker：在不改变语义的前提下压缩已验证材料。

证据 Role 不得输出高风险最终结论。

### 工程语义 Role

- Implementation Engineer
- Performance Analyst
- Research Analyst
- Experience Architect
- Design Auditor
- Creative Director

这些 Role 可以对有边界问题作判断，但不得越过其证据和授权范围。

### 关键判断 Role

- Root Cause Investigator
- Independent Reviewer
- Security and Privacy Reviewer
- Product Visionary
- Principal System Architect
- Senior Psychology Perspective
- Critical Thinker
- Scientific Reviewer

关键判断 Role 需要更强模型和直接复查关键来源。心理 Role 只提供行为与体验视角，不作诊断、治疗或资质声明。

## Role 模板字段

```yaml
role_id: 稳定标识
purpose: 该视角解决什么问题
cognitive_responsibility: evidence | semantic | critical_judgment
attention: 必须关注的维度
questions: 应主动追问的问题
evidence_requirements: 结论必须引用什么材料
allowed_actions: 只读、限定写入或验证权限
forbidden_claims: 不允许作出的推断和承诺
runtime_guidance: 最低能力和常用深度建议
output_contract: 结果字段、证据定位和未知项
stop_conditions: 何时应停止或返回阻塞
```

Role 模板应短、稳定、可组合。任务目标、具体路径、已确认决策和验收方法不写死在 Role 中。

## 任务提示词模板

每个 Agent 只接收当前切片所需的信息：

```yaml
objective: 本次切片的唯一目标
why_it_matters: 它如何支持父任务
workspace: 仓库与 revision
scope: 可读取或修改的明确边界
required_sources: 与任务有关的有效设计条文、版本和原始证据路径
known_facts: 已确认且与任务直接相关的事实
open_questions: 需要回答的问题
permissions: 最小权限
acceptance: 按设计预期应保留的选择与可观察的使用结果
output_path: 详细结果的文件位置
stop_conditions: 何时不得继续猜测
```

在现有上下文中区分有效约定、实际行为、待决提议和未知。条文合用时若推不出拟改变的行为，先交回设计问题和影响。获准的修订先写回原处，实施方取得修订后再改相关代码。评审独立核原文和实际使用证据。

## 上下文管理

### 原则

- 不向 Agent 复制完整父对话历史。
- 使用路径和结构化 Context 文档传递任务，不用长控制消息重复业务正文。
- 每个证据域写独立 artifact，保留来源定位。
- 判断 Role 读取必要证据包和关键原始材料，而不是读取所有中间聊天。
- 过程细节留原件。普通进展合看，影响当前决定的设计冲突、反例和阻塞及时说明。

### 大上下文不是自动委派理由

上下文很大时，主对话先判断信息之间是否可以独立切分：

- **可切分**：按问题或证据域分配，使用并行证据或流水线。
- **不可切分**：留在高能力主线程，使用分阶段笔记和关键来源索引。
- **部分可切分**：Agent 处理证据外围，主线程保留高耦合核心。

按目录平均切分通常不够好；应按结论所需问题切分。

### 复用

优先复用 Role 模板、Context 格式和验收协议，而不是无限复用同一个业务 Agent 对话。若长期 Agent 的上下文混入多个项目、多个目标或多代协议，应轮换新实例；不能声称通过删除部分历史恢复已经消耗的上下文。

## 模型与深度指导

运行时选择依据是任务切片，而不是 Role 名称：

- **Luna**：高吞吐、低歧义、易验证的证据工作；常用 low/medium。
- **Terra**：日常探索、实现、测试与有边界的语义分析；常用 medium，复杂清晰时 high。
- **Sol**：高歧义、高后果、长上下文和困难验证；常用 high，极难且范围明确时 max。

选择继承完全合理，但必须是主对话有意识的选择。目标运行时与父运行时差异只有在会实质改变质量、速度或成本时，才值得使用额外适配通道。
