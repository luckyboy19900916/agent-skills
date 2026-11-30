# 语义 `DESIGN.md` 与产品适配模板

将下方模板复制到**目标产品或项目目录**（如产品仓的 `docs/DESIGN.md`，或独立小工具根目录的 `DESIGN.md`）；绝不覆盖本仓根目录的跨设备方法路由 `DESIGN.md`。

使用约定：
- 顶层 YAML 同时服务于 CSS `:root` 令牌与下游 `app-design-pipeline` / `screen-motion-qa` 的产品适配读取；未确认项如实标为 `unknown`，不凭空编造。
- 视觉定稿前 `status` 保持 `DRAFT`、`source_targets` 留空；通过双视口精修自审且回写同步参数后，再填入批准参考图路径并供下游门禁复用。

````markdown
---
# === 产品适配元数据（供 ui-draft-pipeline / app-design-pipeline / screen-motion-qa 共用）===
product: "<产品或小工具名>"
surface: "<本规格覆盖的界面/流程名称>"
status: DRAFT # DRAFT | APPROVED
platform: web # web | mobile-web | expo | ios | android
entry:
  start_cmd: "<本地启动命令，如 python3 -m http.server 4173>"
  url: "<验证入口，如 http://127.0.0.1:4173/>"
pinned_states:
  - id: default
    description: "<默认常态，含预置数据与钟点/状态说明>"
    repro: "<URL 参数、固定种子或操作步骤>"
viewports:
  - name: desktop
    width: 1440
    height: 900
    dpr: 1
  - name: mobile
    width: 390
    height: 844
    dpr: 1
source_targets: [] # 视觉定稿后填入批准参考图相对路径
product_rules_ref: "" # 若产品仓另有权威 PRODUCT.md 或 ADR，填路径与章节
qa_gate:
  blocking_severities: [P0, P1, P2]
  max_visual_rounds: 3

# === 核心视觉令牌（机读与 CSS :root 一一对应）===
palette:
  temperature: "<warm-paper | neutral-stone | crisp-white | deep-ink | forest-slate>" # 严格服从产品情绪；个人专注/生活/阅读类优先暖润材质
  bg_primary: "#______"      # 60-70% 主画布
  surface_card: "#______"    # 单层浮起主工作表面（20-30%，不套娃嵌套）
  surface_subtle: "#______"  # 轻量分区或次级表面
  surface_inset: "#______"   # 输入框/分段槽柔和凹陷底色
  text_primary: "#______"    # 主文字（避免纯黑 #000000）
  text_muted: "#______"      # 弱化文字（暖/彩底上带同色相深色，>= WCAG AA 4.5:1）
  border_subtle: "rgba(_, _, _, 0.08)" # 低透明同色相细描边
  shadow_surface: "0 1px 2px rgba(_, _, _, 0.04), 0 8px 24px rgba(_, _, _, 0.06)" # 多层柔和自然投影
  accent_primary: "#______"  # <= 10% 唯一主强调色
  semantic:
    success: "#______"
    warning: "#______"
    danger: "#______"
typography:
  brand_wordmark_family: "<可选：契合题材的品牌字标字族，如宋体/人文衬线，含中文字体>"
  display_family: "<展示/标题字体栈，含明确中文字体>"
  body_family: "<正文字体栈，含明确中文字体>"
  cjk_fallback: "<实装确认的中文字体：如 PingFang SC / Songti SC / Noto Sans SC / 随包子集>"
  numeric_alignment: "tabular-nums" # 非代码工具不另加第 3 族等宽字体
  body_scale_steps: # 最多 3 级（主标题/品牌字标除外）
    heading: "1.25rem / 600 / 1.3"
    body: "0.9375rem / 400 / 1.6"
    meta: "0.8125rem / 400 / 1.45"
  control_typography: "0.875rem / 500 / 1.2" # 按钮、输入框、分段切换、标签显式字号与字重
  micro_typography: "全站统一中文单位（分钟非 min）、百分号无多余空格、时间区间短连接号 –"
spacing:
  unit: "4px"
  section_gap: "<桌面 / 手机间距>"
radii: # 同心法则 outer ≈ inner + padding
  container: "<如 16px>"
  control: "<如 10px>"
  pill: "999px"
motion:
  duration_ui: "160ms"
  easing_out: "cubic-bezier(0.22, 1, 0.36, 1)"
  press_scale: "0.97"
  reduced_motion: "instant-or-opacity-only"
---

# Design System: <产品与界面名称>

## 1. 场景定位、情绪与可观察验收
- **产品形态：** <工具工作台 / 数据看板 / 叙事落地页 / 内容流>（说明为何直入界面或为何设首屏主视觉）
- **一句话可观察验收：** <谁、在什么时刻、5 秒内看懂什么、能完成什么动作，以及在真实视口里如何验证>
- **风格刻度（1–10）：** 密度 `<1-10>` · 材质温润度 `<1-10>` · 动效克制 `<1-10>`

## 2. 情绪定位、材质触感与成品氛围
用 2–4 句自然语言写清使用光线、情绪温度、表面投影质感与触感基调（解释为什么选暖纸/温石/净白/深墨，以及如何呈现「愿意每天打开的成熟独立 App」质感）。

## 3. 色彩系统、投影质感与比例预算
按「**描述性色名** (`#HEX`) — 功能角色 — 占比/对比度约束」逐条列出：
- **主底色（60–70%）：** ...
- **单层主表面与凹陷槽（20–30%）：** 说明 `surface_card`、`surface_inset`、`border_subtle` 与 `shadow_surface` 如何构成柔和纵深。
- **唯一主强调色（≤10%）：** ...
- **文字与同色相副墨：** 正文与暖/彩底弱化说明均 ≥ WCAG AA `4.5:1`，避免发脏冷灰或纯黑。
- **功能状态色（仅真实反馈）：** ...
- **色温锁与禁色：** 锁定 `<色温>` 不漂移；禁止 `<如冷暖灰混用、紫蓝霓虹光晕、纯黑压字>`。

## 4. 字体性格、中文微排版与回退
- **字族与品牌字格：** 说明正文无衬线与可选品牌/展示字族的搭配依据（不强行削成单调全黑体）。
- **字号纪律：** 正文区严守 ≤3 级字号；标明首屏主焦点字号与控件（按钮/输入/分段切换/标签）显式字号；首屏无 `<13px` 碎字。
- **中文微排版与数字：** 写明中文字形来源与验证方式，数字采用 `tabular-nums`，并锁死单位统一（`分钟` 非 `min`）、百分号前无空格、时间短连接号 `–`。

## 5. 布局骨架、桌面重心、手机防假底与 ASCII 线框
- **单一主角与净层叠容器：** 明确全屏唯一主角；说明单层主表面卡片如何通过内部留白、轻色差与极淡细线替代双层卡片套娃与单侧竖彩条，遵守同心圆角。
- **桌面重心平衡（`1440×900`）：** 说明双栏或主次模块如何建立扎实均衡的视觉重力，避免 >30% 无锚定死空白或偏挤一侧。
- **移动端防假底（`390×844`）：** 说明如何兼顾首屏核心操作、`<768px` 折叠、`≥44×44px` 触控热区，以及让下方记录/次级区的标题或首条在首屏底缘自然露头。

```text
[Desktop 1440x900 ASCII Wireframe]
...

[Mobile 390x844 ASCII Wireframe]
...
```

## 6. 核心组件、统一图标与低噪实用微细节
- **核心控件状态：** 逐项定义输入框（含轻底/边框与清空线索）、主次按钮（明确对比度与边界）、分段切换器（清晰分隔与选中/关闭态）、主内容/记录区、空态与错态。
- **图标体系：** 统一线宽与尺寸的内联细线 SVG 图标（不裸奔，不用杂乱 Emoji 凑数）。
- **低噪实用微细节：** 列出帮用户少算一步的轻量上下文（如预计完成时间、清空 `×`、记录筛选、快捷键轻提示等）。

## 7. 动效手感与文案语调
- **动效边界：** 只动 `transform` / `opacity` / `clip-path`，可点控件加 `:active { transform: scale(0.97) }` 与 `140–240ms ease-out`，悬停态用 `@media (hover: hover) and (pointer: fine)` 保护；无闲置晃动；支持减弱动效；选区与 `:focus-visible` 融入主题色。
- **文案与数据真实性：** 主动语态、动词一致、同一指标不重复播报；声明预置示例数据的真实性范围，不造虚假遥测指标。

## 8. 精准禁令与刻意保留清单（Kept）
- **本次禁用的寄生套路（4–6 条）：** <例如：双层卡片套卡片、圆角盒内单侧竖彩条、重复汇报同一指标、中英单位混排、桌面大块死空白、手机首屏假底>
- **为成品感刻意保留的元素（Kept，3–5 条）：** <例如：暖纸基底与单层柔和投影、精密刻度表盘、统一描边 SVG 图标、预计完成时间、清空与记录筛选控件>
- **增量修改约定：** 后续局部修改时一次只改一个区域，引用本文件的语义色名与令牌，不引入冲突的新色值或新字族，也不误删 `Kept` 清单中的成品细节。
````
