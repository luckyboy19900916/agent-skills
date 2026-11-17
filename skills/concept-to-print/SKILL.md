---
name: concept-to-print
description: "Explicit-only route from an approved product concept image to a printable 3D model and drawings (概念图到 3D 打印): measured reference profiles, script-built geometry, a silhouette gate every round, feature gates, a blind same-light clay review, dimensioned drawings for B-rep parts, and printability checks. Use only when the user invokes $concept-to-print or explicitly asks for this route; do not activate implicitly."
---

# 概念图到 3D 打印

## 何时用

- 把已批准的外观概念图做成可打印模型，并出零件图纸。
- 不用于从零做外观设计；概念图本身要先经用户批准。

## 约定

- 单位 mm，底面 Z=0，正面朝 -Y。
- 建模用无头 Blender Python，从空场景开始，可重复运行。Blender 版本按项目钉死的来；版本不对时，构建可能中途报错却仍返回 0，必须检查日志里有没有 Traceback。

## 流程

1. **量参照。** 从概念图的正视、侧视抠出轮廓蒙版和剖面，存成门禁参照。
2. **脚本化建模。**
3. **每轮跑轮廓门禁。**
   - 用 `scripts/render_alpha.py` 出正、侧正交剪影，再用项目自己的门禁打分。Dot 的门禁是 IoU ≥ 0.96、P95 ≤ 0.80 mm。
   - 同时要求非流形边为 0、单一实体。
   - 每轮看叠合图和三分之四预览，并记日志。
   - 最多 8 轮；连续 3 轮没有改善就换方法。
   - 首次使用时，用一个简单蛋形做负对照，确认门禁分得开。
4. **特征门禁（按产品新建）。** 从概念图量出决定辨识度的特征，逐项给容差，例如眉额剖面、耳尖位置与高度、眼心距与眼径、鼻脊长度。轮廓门禁看不到外轮廓以内的特征。
5. **同框盲评。**
   - 用 `scripts/clay3.py` 给每个候选出同一素模、同一灯光的正面、斜前、侧面三张图，匿名后和概念图拼在一起。
   - 交给独立模型，用 OpenAI design-qa 的同框对照和 P0–P3 分级来评；P1 清零才算过。
   - 这一道的参照不发给建模方，免得对着考卷做题。
6. **曲面质量。** 斑马纹和掠射素模渲染，查局部起伏。
7. **图纸。**
   - 机械件用 B-rep（build123d 或 CadQuery）导出 STEP，再用 `scripts/step_drawing.py` 出带尺寸的 SVG / DXF，并核对尺寸和参数源一致。
   - 有机外壳只有网格时出不了工程图。要开模或给工厂，需要在 CAD 里重建曲面（如 Fusion 加官方连接器，付费，由用户决定）。
8. **可打印检查。**
   - `scripts/overhang.py` 只是估算超过 45° 的悬垂面积；
   - 支撑、打印时间、耗材要用切片器 CLI（如 PrusaSlicer）出报告。
9. **打样**，由用户看实物。

## 实测依据（2026-11-17，Dot owl-duo 概念图）

| 模型 | 正面 / 侧面 IoU | 门禁 | 盲评排名 |
| --- | --- | --- | --- |
| 一句话提示直接建模 | 0.90 / 0.78 | 不过 | 3 |
| 本流程（第 2 轮起过门禁） | 0.990 / 0.996 | 过 | 2：耳尖成了独立的块，眉额被拆开 |
| Dot v8 现有工程 | 0.989 / 0.990 | 正面 P95 略超 | 1 |

同一模型、同样 60 分钟，差别来自流程。轮廓分最高的不是最像的，所以第 4、5 步不能省。完整记录见 [2026-11-17 实测](../../docs/workflow-verification/2026-11-17.md)。

## 常见坑

- Blender 4.2 的 STL 导入是 `bpy.ops.wm.stl_import`，旧的 `import_mesh.stl` 已经没有。
- 服务器上 Workbench 渲染需要 EGL，没有就改用 Cycles CPU。
- 模型文件里可能带地面或展示平面，打分前要去掉，或者直接用导出的 STL 打分。
