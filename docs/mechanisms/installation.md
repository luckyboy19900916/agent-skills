# 安装、核验与恢复

[机制速览](../../OVERVIEW.md) · [权威与边界](../../PRODUCT.md) · [使用和验证](../../README.md)

源仓是修改入口，安装副本由安装器管理。演练用新的临时目录显式传入 --codex-home，避免覆盖个人技能或改变当前会话。

## 子系统与操作

| 环节 | 行为与边界 | 依据与入口 |
| --- | --- | --- |
| 预检 | 安装器读源清单、版本、目标目录与受管文件指纹。先分清未受管同名项、手改副本和无关个人文件。 | [install.py](../../scripts/install.py) · [README.md](../../README.md) |
| 安装与检查 | 核对 source_inventory、安装清单、原子替换和 check。目录存在不保证模板、引用和元数据一致。 | [install.py](../../scripts/install.py) · [test_repository.py](../../tests/repository/test_repository.py) |
| 卸载与恢复 | 卸载受管副本、检查卸载状态、从备份恢复，再比对源文件和无关项。真实安装、接管和发布受单独授权约束。 | [install.py](../../scripts/install.py) · [test_repository.py](../../tests/repository/test_repository.py) |

## 怎样核对

- [ ] 在一次性目录完成安装与 --check。比对 product-loop 两份 Markdown 模板和调用元数据，确认无引用丢失。
- [ ] 仅在临时夹具试同名冲突、修改受管文件、卸载和恢复。核对被阻止时目标不变、恢复后清单和无关文件仍在。
