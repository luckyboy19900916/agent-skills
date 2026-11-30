# 上游与实测依据

本 Skill 的流程与门禁综合自 2026 年 10–11 月经过前沿模型实测验证的社区实践与本仓实机经验（原创整理，无 AGPL 原文搬运）：

- **Tripo Studio MCP 官方规范**（[Tripo-Developer/Tripo-Studio-MCP](https://github.com/Tripo-Developer/Tripo-Studio-MCP)，2026-11-30 更新）：幂等 `idempotency_key` 恢复语义、并发槽位节流、低模 `quad`/`face_limit`/`do_bake` 显式约束、骨骼 `tripo_rig_model` 与独立动作片段 `tripo_retarget_model` 的分工，以及严禁泄露临时签名链接。
- **3dassets.dev 网页 CC0 模型库**（[3dassets-dev/3dassets](https://github.com/3dassets-dev/3dassets)，2026-11-01 更新）：通过无认证 REST API 或 Streamable HTTP MCP 检索 CC0 1.0 网页优化 GLB，支持按风格与面数统计筛选并本地缓存复用。
- **awesome-gamedev-agent-skills — `create-assets` / 3D 管线**（[gamedev-skills/awesome-gamedev-agent-skills](https://github.com/gamedev-skills/awesome-gamedev-agent-skills)，2026-11-11 经 Claude Opus 5.5 / Haiku 5.5 366 条触发测试 `0.973` 精确率与无头 Three.js r187 / Godot 4.7 实测验证）：预览图不能证明生产几何，须在 Blender 查拓扑/法线/原点/碰撞代理，并在目标引擎核验光照与 Draw Calls。
- **《雾锁山门》网页 3D 实战复盘教训**（[op7418/guizang-game-skill](https://github.com/op7418/guizang-game-skill)，2026-11-11，Fable 5.2 + Opus 5.5 实机）：直接文生 3D 品质大幅落后于“先出设定图再图生 3D”；原始素材近 100 MB 须经贴图与网格压缩以及分阶段加载才满足网页与轻量容器体积上限；须剥离预设动作中的意外根位移并统一缩放。
- **本机实测工具链**（2026-11-30 核验）：`Blender 4.5.3 LTS` 无头 CLI 与 `@gltf-transform/cli 4.5.1` 均可离线/本地执行规范化与 WebP/Meshopt 压缩。
