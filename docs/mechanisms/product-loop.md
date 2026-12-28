# 规划与机制模板

[机制速览](../../OVERVIEW.md) · [权威与边界](../../PRODUCT.md) · [使用和验证](../../README.md)

用户明确要求按模板搭建或整理仓库时，先确认现行入口与已有改动。原则、产品取舍、计划、问题、交接和行为说明各自有归属。

## 子系统与操作

| 环节 | 行为与边界 | 依据与入口 |
| --- | --- | --- |
| 选择范围 | 先选产品或非产品场景。已有共用宪章时维护源仓引用和适用细则。不能从模板推断产品已获批准。 | [SKILL.md](../../skills/product-loop/SKILL.md) · [openai.yaml](../../skills/product-loop/agents/openai.yaml) · [CONSTITUTION-repo-section.md](../../skills/product-loop/references/templates/CONSTITUTION-repo-section.md) |
| 入口与机制 | 按问题构建速览，沿实际动作、状态和下游拆出有独立核对价值的机制。缺少代码时清楚标注候选与没有的证据。 | [OVERVIEW.md](../../skills/product-loop/references/templates/OVERVIEW.md) · [MECHANISM.md](../../skills/product-loop/references/templates/MECHANISM.md) |
| 推进与复查 | 按原有产品权威维护计划和验收，接入代理入口，实际偏差只进问题表。历史用例用于解释方法缘由。 | [PLAN.md](../../skills/product-loop/references/templates/PLAN.md) · [AGENTS-section.md](../../skills/product-loop/references/templates/AGENTS-section.md) · [evidence.md](../../skills/product-loop/references/evidence.md) |

## 怎样核对

- [ ] 分别选一个有客户端的产品和一个无界面的工具，用真实问题走到调用者、被影响的输出和失败恢复。工具不应出现套来的产品阶段。
- [ ] 从项目根入口走到机制页再回到原有决定。链接存在，未批准方案、复验步骤和已有结果能分清，没有遗留占位内容。
