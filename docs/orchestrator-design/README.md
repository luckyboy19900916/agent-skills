# Task Orchestrator 下一代设计文档

本目录描述一个面向未来的 Task Orchestrator 设计。它从目标和使用效果出发，不以当前实现、文件结构或兼容负担为前提。

## 文档地图

- [01-purpose.md](01-purpose.md)：为什么需要编排器，以及它不应做什么。
- [02-routes.md](02-routes.md)：可选路线、适用问题、Agent 数量、模型与推理深度。
- [03-ignition-and-choice.md](03-ignition-and-choice.md)：Skill 如何“点火”，主对话如何自主选择。
- [04-context-and-roles.md](04-context-and-roles.md)：Role、提示词、上下文包与结果契约。
- [05-validation.md](05-validation.md)：如何证明设计提高了答案质量，而不只是增加复杂度。
- [06-subagent-research.md](06-subagent-research.md)：Subagent 的第一性原理、对照案例与工程结论。

## 一句话定义

Task Orchestrator 是主对话的编排思考框架：它先识别单一工作轨迹的具体损失，再判断应增强主线程还是增加独立轨迹；只有独立轨迹能形成可验收闭环时，才按需展示 Subagent 模式。主对话承担最终判断、权限控制、整合与验收。

## 设计状态

当前阶段仅形成设计基线，不承诺实现方式。下一阶段应先用代表性任务验证路线的真实收益，再设计最小协议和代码。
