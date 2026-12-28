# 发现、调用与路由

[机制速览](../../OVERVIEW.md) · [权威与边界](../../PRODUCT.md) · [使用和验证](../../README.md)

收到一次任务，先核对是否被明确调用、平台是否有能力，以及哪些动作已经获得授权。

## 子系统与操作

| 环节 | 行为与边界 | 依据与入口 |
| --- | --- | --- |
| 方法来源 | README 提供清单。行为以当前技能正文及声明为准，安装清单以安装器为准。设计入口有独立显式触发条件。 | [README.md](../../README.md) · [PRODUCT.md](../../PRODUCT.md) · [AGENTS.md](../../AGENTS.md) |
| 启动与权限 | task-orchestrator 的轻量判断、平台可用能力和是否允许委派各自核对。其他方法按各自元数据执行，不能由任务规模推断许可。 | [SKILL.md](../../skills/task-orchestrator/SKILL.md) · [openai.yaml](../../skills/task-orchestrator/agents/openai.yaml) · [delegation.md](../../skills/task-orchestrator/references/delegation.md) |
| 契约与证据 | 角色和输出表界定该交付什么，样本和测试只说明所测情形。流程设计变更需回到实际调用语句核验。 | [roles.toml](../../skills/task-orchestrator/references/roles.toml) · [output-contracts.toml](../../skills/task-orchestrator/references/output-contracts.toml) · [route_reference.py](../../tests/task-orchestrator/route_reference.py) |

## 怎样核对

- [ ] 比较「查看计划」和「用 product-loop 重整规划」两种输入。前者不靠主题相似触发显式技能，后者能沿模板找到对应入口。
- [ ] 对照禁止委派、缺工具和可执行的情况，检查选择、输出和权限边界。只需要样例时使用已有离线用例，不启动实派。
