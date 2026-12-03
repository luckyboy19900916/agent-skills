---
name: tripo-3d-web-pipeline
description: "Explicit-only 3D web game asset pipeline (Tripo 3D 网页资产流水线): pairs concept-first Image-to-3D generation on Tripo Studio MCP with CC0 ambient props from 3dassets.dev, Blender headless normalization, PBR/WebP/Draco-Meshopt compression, strict web GLB budgets, and provenance tracking. Use only when the user invokes $tripo-3d-web-pipeline or explicitly asks to generate, clean, rig, or optimize 3D assets for a web game; do not activate implicitly."
---

# Tripo 3D 网页资产流水线

## 何时用

- 为网页 3D 游戏（Three.js / WebGL / CrazyGames 等）新增或替换英雄角色、Boss、关键地标与环境道具模型。
- 需要把 Tripo Studio MCP 生成模型或 `3dassets.dev` 等 CC0 模型收敛到一致的比例、朝向、材质风格与体积预算内。
- 不用于 3D 打印件设计（打印件走 `concept-to-print`）或 2D 精灵表制作（走 `game-art-2d-pipeline`）。

## 核心原则

1. **先设定图，再图生 3D，不对英雄资产直接文生 3D。**
   - 直接文本生成 3D 容易出现比例飘移、背侧破面与画风割裂。英雄角色、Boss、地标与核心机关必须先产出锁定的正/侧设定图或正交三视图，再提交 Image-to-3D / Multiview-to-3D。
2. **定制资产与 CC0 通用件分层采购。**
   - 主角、敌人、核心机关、视觉焦点用 Tripo Studio MCP 定制生成；重复出现的树石、木桶、灯柱、围栏等环境道具优先查 `3dassets.dev`（`GET https://3dassets.dev/api/v1/assets` 或 MCP）取 CC0 网页优化 GLB，节省额度并避免过早臃肿。
3. **预览图不等于生产几何。**
   - 任何生成或下载的 GLB 必须过 Blender 规范化与几何/材质质检，确认实机渲染、骨骼与碰撞体后再入库。
4. **额度、并发与隐私边界。**
   - 每次写操作只提交一次，带稳定 `idempotency_key`；按当前账号并发槽位节流，不并发轰炸。不确定是否受理时按原 task ID / `idempotency_key` 恢复，不盲目重提交。
   - 绝不把账号凭证、上传凭证或带签名的临时下载 URL 写入日志、源码或提交记录。

## 流程

1. **锁定规格与预算。**
   - 写明相机视角（俯视角/斜 45°/第三人称）、世界单位（`1 unit = 1 m`）、玩法占地尺寸、主面数上限、贴图上限、是否需要骨骼绑定，以及目标打包预算（单件静态道具 `<= 200 KB`，带骨骼英雄/Boss `<= 500 KB`，整包首屏加载服从平台上限）。
2. **设定图与资产分层。**
   - 英雄/Boss/关键道具：用图像工具产出干净纯色底、无遮挡、无强投影烘焙的正面（及必要时的侧面/背面）设定图，确认剪影和配色与场景统一。
   - 背景填充件：先搜 `3dassets.dev`（按 `q`、`style`、`category` 过滤），检查返回 `stats` 与 `license`（CC0 1.0）后一次性下载缓存，不重复拉取。
3. **Tripo 生成与模型加工。**
   - 使用已连接的 Tripo Studio MCP：优先 Image-to-3D / Multiview-to-3D；明确指定几何与贴图目标（例如需要低模重拓扑时显式指定 `quad` 与 `face_limit`，烘焙贴图开启 `do_bake`）。
   - 角色需要骨骼时调用 `tripo_rig_model` 并选对 `topology`（如 `biped` / `quadruped`）与目标规范；需要动作片段时查询 `tripo_list_motion_presets` 获取精确 `motion_id` 再 `tripo_retarget_model`（注意 retarget 返回独立骨骼动画片段，`tripo_export_model` 默认不把动画自动烘焙进网格，需在 Blender 合并验证）。
   - 轮询至终态（`100% pending` 不是完成）；依赖步骤一律用上一步新返回的 `model_id`。
4. **Blender 无头规范化（必做）。**
   - 检查单件检查清单见 [references/web-glb-checklist.md](references/web-glb-checklist.md)。
   - 统一执行：应用全部缩放与旋转（`Apply Transforms`）、原点落底居中（或功能枢轴如炮口/门轴）、统一朝向（如 Three.js 默认 `+Z` 或项目既有前向）、清理内部废面/倒置法线/非流形边、剔除未使用的空节点与多余动画轨、检查 PBR 贴图空间（BaseColor 用 sRGB，Roughness/Metallic/Normal 用 Linear）、确保材质不烘焙硬投影光。
   - 若网格参与物理碰撞，另出简化凸包/盒状碰撞代理，不用高模直接做碰撞。
5. **Web 体积压缩与编码。**
   - 贴图按实际屏幕像素占比降采样到 `512×512` 或 `1024×1024` 并转 WebP（或平台支持的 GPU 压缩纹素）；几何与动画走 `gltf-transform`（去重、裁剪、量化、Draco 或 Meshopt 压缩）。
   - 核对 Three.js 加载器是否已配置对应解码器（`DRACOLoader` / `MeshoptDecoder`）且离线可用，不引入运行时外链 CDN 依赖。
6. **实机场景验证。**
   - 放进真实游戏构建，以固定机位与固定时钟截屏核对：比例、着地是否悬空或穿模、阴影投射（镂空片须验 `customDepthMaterial` 剪影影而非矩形块）、高光/泛光是否过曝、动画根位移是否把角色甩离碰撞体，以及总 Draw Calls 与三角面数变化。
   - 有活动件/折页铰链时，补固定机位中段多角度条带并记录实测角度；竖屏 `390×844` 须核对 3D 地标投影留白（`>= 12 px`），因 DOM 零横向溢出检测不到被相机裁切的 3D 物体。
7. **记录来源与哈希。**
   - 在产品仓来源记录中登记：`source.kind`（如 `tripo-pro` / `3dassets-cc0`）、生成工具与版本、原始提示或检索 slug、商用授权类型、原始归档路径与运行时 GLB 的 `SHA-256`。

## 输出

- 规范化并压缩达标的运行时 `.glb`（与可编辑 `.blend` / 原始下载件分离存放）。
- 模型预算报告：面数、材质/贴图尺寸、压缩前后字节数、动画轨清单。
- 真实游戏场景内的固定机位对比截图与来源哈希表。

## 常见坑

- **预设动作带 Root Motion 把角色甩出碰撞体**：在 Blender 剥离水平根位移轨，由游戏逻辑驱动位移。
- **打包或重导后模型缩小一半或侧躺**：Blender 导出 GLB 前未 `Apply Scale/Rotation`，或混用 Y-up 与 Z-up。
- **贴图过大撑爆网页首屏**：Tripo 默认高分辨率 PNG 贴图常达 `4–12 MB`，未经降采样和 WebP/Draco 压缩直接塞进 Vite 产物会触发平台 20 MB 红线。
- **未验解码器就盲目开 Draco**：未在运行包内自托管解码器或未注册 `DRACOLoader`，线上直接白模/报错。
- **镂空片忘配 `customDepthMaterial`**：Three.js 里草叶、纸艺或栅栏本体已透明抠边，地面却落下一整块矩形阴影。
- **活动件只验首尾帧、不验目标加载器**：Blender 视口里看起来能开合，进 Three.js 后中段角度穿模或与相机共面侧切成细条；且竖屏拉近相机易把边缘地标直接裁出视口。

实测与上游依据见 [references/evidence.md](references/evidence.md)。
