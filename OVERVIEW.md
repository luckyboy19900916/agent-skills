# Agent Skills 机制速览

这里维护方法源文件和受管安装逻辑。先读 PRODUCT 的权威顺序，再查具体技能的调用约束、引用和安装器。速览只辅助定位，查阅页面不会触发技能或委派工作。

## 按任务找

| 想解决的问题 | 负责机制 | 核心作用 |
| --- | --- | --- |
| 这个方法何时能用 | [发现、调用与路由](docs/mechanisms/invocation.md) | 从技能声明追到实际路由与角色契约。 |
| 怎样整理不同类型的仓库 | [规划与机制模板](docs/mechanisms/product-loop.md) | 从权威入口、任务和实际证据生成便于查找的说明。 |
| 源码已变，安装副本是否跟上 | [安装、核验与恢复](docs/mechanisms/installation.md) | 核对受管目录、清单、备份和恢复结果。 |
| 哪些检查可以支持结论 | [验证与证据](docs/mechanisms/verification.md) | 区分结构、安装生命周期、离线样例与实际运行。 |

## 一次查找示例

收到「把一个产品的方法移到服务仓」时，先查[规划与机制模板](docs/mechanisms/product-loop.md)，按服务请求和数据恢复填入目标仓，再查[安装与核验](docs/mechanisms/installation.md)确认源仓与受管副本的区别。

## 本仓入口

[权威与边界](PRODUCT.md) · [使用和验证](README.md) · [协作约束](AGENTS.md) · [共享规划方法](skills/product-loop/SKILL.md) · [安装器](scripts/install.py)
