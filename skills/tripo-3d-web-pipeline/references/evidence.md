# 上游与实测依据

本 Skill 的流程与门禁综合自 2026 年 10–11 月经过前沿模型实测验证的社区实践与本仓实机经验（原创整理，无 AGPL 原文搬运）：

- **Tripo Studio MCP 官方规范**（[Tripo-Developer/Tripo-Studio-MCP](https://github.com/Tripo-Developer/Tripo-Studio-MCP)，2026-11-30 更新）：幂等 `idempotency_key` 恢复语义、并发槽位节流、低模 `quad`/`face_limit`/`do_bake` 显式约束、骨骼 `tripo_rig_model` 与独立动作片段 `tripo_retarget_model` 的分工，以及严禁泄露临时签名链接。
- **3dassets.dev 网页 CC0 模型库**（[3dassets-dev/3dassets](https://github.com/3dassets-dev/3dassets)，2026-11-01 更新）：通过无认证 REST API 或 Streamable HTTP MCP 检索 CC0 1.0 网页优化 GLB，支持按风格与面数统计筛选并本地缓存复用。
- **awesome-gamedev-agent-skills — `create-assets` / 3D 管线**（[gamedev-skills/awesome-gamedev-agent-skills](https://github.com/gamedev-skills/awesome-gamedev-agent-skills)，2026-11-11 经 Claude Opus 5.5 / Haiku 5.5 366 条触发测试 `0.973` 精确率与无头 Three.js r187 / Godot 4.7 实测验证）：预览图不能证明生产几何，须在 Blender 查拓扑/法线/原点/碰撞代理，并在目标引擎核验光照与 Draw Calls。
- **《雾锁山门》网页 3D 实战复盘教训**（[op7418/guizang-game-skill](https://github.com/op7418/guizang-game-skill)，2026-11-11，Fable 5.2 + Opus 5.5 实机）：直接文生 3D 品质大幅落后于“先出设定图再图生 3D”；原始素材近 100 MB 须经贴图与网格压缩以及分阶段加载才满足网页与轻量容器体积上限；须剥离预设动作中的意外根位移并统一缩放。
- **本机实测工具链**（2026-11-30 核验）：`Blender 4.5.3 LTS` 无头 CLI 与 `@gltf-transform/cli 4.5.1` 均可离线/本地执行规范化与 WebP/Meshopt 压缩。
- **X28 Mastercraft 活动件 GLB 与 Three.js 纸艺立体书实测**（2026-12-02，详见 `docs/research/2026-12-02-x28-mastercraft-distillation.md`）：
  - **活动件行程干涉与固定件不变性（S02 + S03）**：独立 Python GLB accessor 解码与 Three.js r160 `GLTFLoader` 在 `0°–70°`（`0.1°` 步长，共 `701` 姿态）逐字节一致；方案 A 首次干涉 `66.8°`（`0.0188 mm²`）、极限位 `70°` 最大干涉 `37.81 mm²`；单变量让位后的方案 B 全程 `701` 姿态 `0` 干涉，同时 `13` 个固定网格（变换、顶点 `POSITION`、索引、材质）逐字节未变。本地减面对照（T01）将信标 GLB 由 `215 KB / 7,760 tris` 压至 `26.5 KB / 320 tris`（`-87.7%`）并保持 `0.138690` 舱盖行程一致。
  - **Three.js 镂空投影、非侧切铰链与竖屏 3D 留白（D07 R1→R3 PASS）**：为纸艺镂空面片补配 `customDepthMaterial` 解决矩形方块影；R1 中段 `46.8°` 侧切塌缩成细棍与单面芦苇发白印章在 R2 经非侧切 YXZ 偏航、交叉双片与折叠山丘关闭；R2 竖屏 `390×844` 在 DOM 零溢出下仍把灯塔裁出左缘，R3 按 3D 投影边距校准（全角与灯塔 `>= 21 CSS px`）后通过独立跨模型评审（桌面 `60.0 fps`，4× CPU 手机 `58.7 fps`）。未覆盖项：首次观看人类盲测惊喜度与任意轨道极值未实测。
