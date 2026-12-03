# 上游与实测依据

- **awesome-gamedev-agent-skills — `audio-design` & `adaptive-music`**（[gamedev-skills/awesome-gamedev-agent-skills](https://github.com/gamedev-skills/awesome-gamedev-agent-skills)，2026-11-11 经 Claude Opus 5.5 / Haiku 5.5 与 Godot 4.7.2 / ffmpeg 6.1 `ebur128` 实测验证）：
  - Sony ASWG-R001 游戏响度标准（移动/便携 `-18 LUFS ±2`、家用桌面 `-24 LUFS ±2`，真峰值 `<= -1 dBTP`），避免误用流媒体 `-14 LUFS`。
  - 滑块平方曲线、独立 `MusicDuck` 总线防覆盖玩家音量、多样本随机音高/音量消灭机关枪重复、纵向同步分轨 + 横向小节边界切换 + 强度迟滞（Hysteresis）。
- **Xyloforge `claude-game-skills` — 音频处理与无缝循环实践**（[Xyloforge/claude-game-skills](https://github.com/Xyloforge/claude-game-skills)，MIT，2026-11-20 更新）：SFX 响度批处理与起音修剪、基于波形匹配与过零交叉淡化的无缝循环点定位。
- **本仓 `ai-minigames` 7 款网页游戏音频审计实测**（2026-11-30 基线）：全部 24 条正式 MP3 零 SHA-256 碰撞、零 `OscillatorNode` 残留、含 `>= +8 dB` 打击余量与广告前后静音恢复；同时实测明确“客观响度与播放链通过”不可替代真人耳机与手机外放听审。
- **X28 Mastercraft 10 套零依赖程序化 Web Audio 音景实测**（2026-12-02，详见 `docs/research/2026-12-02-x28-mastercraft-distillation.md`）：共用混音引擎 + 10 套独立主题音景全部通过自动化验证（`21/21` 项：平方滑块、独立 `musicDuck`、隐藏页面渐隐、`<= -1 dBTP` 零直流过零无缝噪声、速度门控静音、防连发变体、零尖锐方波/锯齿波、**`10/10` 唯一声学 `SHA-256`**）；同时诚实保留真人耳机/外放主观听审为待验项。
