# 验证与证据

[机制速览](../../OVERVIEW.md) · [权威与边界](../../PRODUCT.md) · [使用和验证](../../README.md)

按改动影响选证据。技能文字变更检查可发现性和引用，安装器变更额外核对实际恢复。

## 子系统与操作

| 环节 | 行为与边界 | 依据与入口 |
| --- | --- | --- |
| 结构 | 检查入口、元数据、版本、路由契约与本地 Markdown 引用。 | [validate_repository.py](../../scripts/validate_repository.py) |
| 离线 | 仓库单测演练安装生命周期，路由测试校验判断样本，分别说明所覆盖的具体行为。 | [test_repository.py](../../tests/repository/test_repository.py) · [test_task_orchestrator.py](../../tests/task-orchestrator/test_task_orchestrator.py) |
| 真实使用 | 区分默认 dry-run、实际决策、真实派发和质量评分。离线预演没有产生真实派发证据。 | [live_eval.py](../../tests/task-orchestrator/live_eval.py) · [live_dispatch_eval.py](../../tests/task-orchestrator/live_dispatch_eval.py) · [quality_eval.py](../../tests/task-orchestrator/quality_eval.py) |

## 怎样核对

- [ ] 定位失效引用时先核对引用对象是模板源、产品实文件还是外部安装副本，修正源仓后重新跑相应检查。
- [ ] 检查报告是否注明本次覆盖的是结构、隔离安装还是实际调用。没有授权不运行对外操作或真实委派。
