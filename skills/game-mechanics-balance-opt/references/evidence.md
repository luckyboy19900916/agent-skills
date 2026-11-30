# 上游与实测依据

- **awesome-gamedev-agent-skills — `level-design`**（[gamedev-skills/awesome-gamedev-agent-skills](https://github.com/gamedev-skills/awesome-gamedev-agent-skills)，2026-11-11 经 Claude Opus 5.5 / Haiku 5.5 与无头 Godot 4.7.2 实测验证）：无头实测真实角色控制器跳高/跨度（指出纸面公式与离散固定步长存在偏差）、数据化锯齿节奏校验、`(room, held_keys)` 状态图软锁检测。
- **Xyloforge `claude-game-skills` — `game-detail-bar` & 平衡机器人模式**（[Xyloforge/claude-game-skills](https://github.com/Xyloforge/claude-game-skills)，MIT，2026-11-20 更新）：用固定种子模拟与机器人测试校验敌人差异、构筑多样性与经济公平性，再交人工试玩评估趣味。
- **本仓 `ai-minigames` 7 款网页游戏验证实践**（2026-11-30 基线）：结合确定性关卡求解器（如推箱/折射/回合求解）与蒙特卡洛抗盲点检验（挂机 0% 胜、随机 < 2% 胜），证明无头规则检查能稳定拦截无解关与伪策略关，而中后期节奏、学习坡度与复玩欲须由真人试玩复核。
