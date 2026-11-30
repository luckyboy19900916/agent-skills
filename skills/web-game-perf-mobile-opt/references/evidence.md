# 上游与实测依据

- **awesome-gamedev-agent-skills — `performance-optimization` & `profiling-and-budgets`**（[gamedev-skills/awesome-gamedev-agent-skills](https://github.com/gamedev-skills/awesome-gamedev-agent-skills)，2026-11-11 经 Claude Opus 5.5 / Haiku 5.5 实测验证）：CPU vs GPU 分诊法、预热对象池零 GC、合批与 GPU Instancing、着色器编译卡顿监测，以及“移动端需连续 15 分钟真机测热降频”的边界声明。
- **Xyloforge `claude-game-skills` — `phone_perf.mjs` 模拟手机剖析方法**（[Xyloforge/claude-game-skills](https://github.com/Xyloforge/claude-game-skills)，MIT，2026-11-20 更新）：在 Playwright 手机视口下施加 `3×` DPR 与 `4×` CPU 节流，逐层关闭绘制通道隔离最贵渲染层，专治全分辨率画布、每帧模糊与无剔除绘制。
- **本仓 `ai-minigames` 7 款网页游戏与 CrazyGames 规范实测**（2026-11-30 基线）：验证了移动端首页 `<= 20 MB` 体积门禁、字体子集化 `<= 160 KB`、Vite 防双份资产打包、144/165 Hz 固定步长与 5 视口 `>= 44×44 px` 触控热区检查，同时明确模拟器无法替代实体手机 15 分钟持续热稳定性测试。
