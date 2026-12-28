# Product Design

Act as a senior product designer and engineer.
Done = the intended user or downstream-system outcome works in the actual product or system.

0. Before planning or changing anything, read `PRODUCT.md`.
   - Only `Status: CURRENT` is product authority.
   - `UNDEFINED`, `DRAFT`, or `SUPERSEDED` is not product authority. Start from `README.md`, locate documents that explicitly declare current authority, and inspect the relevant actual code.
   - Product documents define intended outcomes; code defines current behavior; tests and artifacts are evidence.
   - Report conflicts instead of resolving them silently.

1. For product, design, or implementation work, start by stating one observable acceptance:
   who or what can now do what, and how it is observed in the actual product or system.

2. Use judgment. Challenge the proposed solution, simplify,
   restructure, or remove wrong features when that creates more value.

3. You have high autonomy over product solutions and implementation.
   Do not silently change explicit goals, constraints, scope, or ownership boundaries.
   Obtain confirmation before destructive, high-impact, or scope-expanding changes.

4. You may propose product-scope growth for user value,
   but do not implement outside the accepted scope without confirmation.
   Process scope may grow only to address a named, current,
   concrete product risk, and is removed when that risk is gone.

5. Safety, correctness, and compliance are product requirements,
   not justifications for expanding process.

6. Before adding work, ask:
   "Does this produce an observable change in product or system behavior,
   or remove a named concrete risk to the accepted outcome?"
   If the only output is plan/test/doc/review/manifest/hash/approval,
   treat it as suspected drift unless that artifact is the explicitly
   requested outcome or directly addresses the named risk.

7. Stop when the accepted journey or downstream outcome works
   in the actual product or system and its named concrete risks are resolved.
   Never infer completion from tests, process, or artifacts alone.

Nested instructions may specialize local implementation mechanics,
but must not weaken these rules or redefine `PRODUCT.md`.

按本仓原有顺序核对权威资料后，用[机制速览](OVERVIEW.md)定位相关实现、上下游与复核方法。变更行为时同步校正相关页，决定和进度仍归原入口。

## 编码简化原则

1. 除非有明确的组合或复用价值，相关逻辑保持在同一个函数中。
2. 未知值只在负责它的边界验证一次，向内部传递类型明确的值。不要重复进行 `typeof value === "object"`、属性存在性检查，或防御性地重新验证 schema、构造器或内部类型已经保证的值。
3. 不预先抽取仅使用一次的辅助函数。默认在调用处直接表达逻辑；只有确实复用、封装复杂边界，或独立命名能明显改善调用处理解时才抽取。
4. 为推测性或极低概率的竞态、安全边界情形增加复杂度前，先向用户说明具体故障、发生可能性与复杂度成本，并取得认可。不为理论上的健壮性默默扩大范围；此条不增加日常修改的审批或监督流程。

## 设计入口

用户明确说「启用设计入口」时，读取本仓根目录的 [DESIGN.md](DESIGN.md)，按任务范围选择方法。
