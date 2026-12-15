---
name: game-audio-soundscape
description: "Explicit-only game audio, mixing, and adaptive music pipeline (游戏音频与自适应配乐流水线): builds named audio buses with squared slider-to-dB mapping, dedicated MusicDuck bus, game loudness targets (-18 LUFS web/mobile, -24 LUFS desktop, <= -1 dBTP), multi-variant randomized SFX, zero-crossing seamless loops, vertical/horizontal adaptive music with hysteresis, and portfolio SHA-256 uniqueness audits. Use only when the user invokes $game-audio-soundscape or explicitly asks to upgrade game music, sound effects, mixing, or adaptive audio; do not activate implicitly."
---

# 游戏音频与自适应配乐流水线

## 何时用

- 为网页或跨端游戏替换通用/廉价音频，建设主题匹配的自适应配乐与分层拟音（Foley）音效。
- 修复音量滑块不线性、爆音削波、连发音效“机关枪”重复感、循环接缝咔哒声、背景音乐盖过打击音效或跨作品音乐撞车。

## 核心原则

1. **游戏响度标准不同于流媒体音乐。**
   - 网页与移动端目标集成响度 **`-18 LUFS`（±2 LU）**，桌面/电视 **`-24 LUFS`（±2 LU）**，真峰值 **`<= -1 dBTP`**；绝不套用流媒体 `-14 LUFS` 把动态压死。
   - 关键玩法反馈音效相对音乐底床保留 **`>= +8 dB`** 可听动态余量，并保留母线保护限幅器（Limiter 是安全网，不是混音器）。
2. **总线分层，禁止绕过混音器。**
   - 标准总线拓扑：`Master ← MusicDuck ← Music`、`SFX`、`Ambience`、`UI`、`Voice`。任何音源不得直连 `Master`，确保静音键与分类滑块 100% 生效。
   - 音量滑块先平方再映射分贝（`gain = clamp(slider, 0, 1)^2`，`slider <= 0` 真静音），避免线性滑块只在底部 20% 有变化。
   - 闪避（Ducking）只作用于独立的 `MusicDuck` 总线或侧链压缩器，绝不覆写玩家自己的 `Music` 滑块值。
3. **禁止廉价蜂鸣占位；程序化拟音须满足同级混音纪律。**
   - 正式商业发行构建不保留裸 `OscillatorNode` 尖锐方波/锯齿波占位蜂鸣；高频触发事件（脚步、撞击、拾取、发射）使用 **3–5 个变体池** + 防连播上一条 + 细微音高（`±0.5–1.0` 半音）与音量（`±1.5–2.0 dB`）随机扰动，彻底消灭机械重复感。
   - 若离线零外部依赖的微体验/轻网页作品采用 **Web Audio 工程化程序拟音**，必须同样走完整混音总线（`music → musicDuck → master → masterMute → visibilityFade → softLimiter → -1.2 dB ceiling`，禁直连 `Master`）、平方音量曲线、缓存的**过零无缝噪声缓冲**（`<= -1 dBTP`、零直流偏置）、**速度门控连续拟音**（静止 `velocity === 0` 时严格静音，如折纸折痕或船体滑水）、多变体防连发冷却与并发上限，以及按声源位置/树种映射的立体声声像（`StereoPannerNode`）；绝不借程序合成绕过响度与听审边界。
4. **自适应音乐与无缝循环。**
   - 强度递进用**纵向分轨（Vertical Layering）**：同 BPM、同长度的平静底轨 + 打击/紧张轨同步启动，随平滑且带迟滞（Hysteresis）的玩法强度 `0..1` 做 `0.5–1.5 s` 淡入淡出，避免临界抖动。
   - 状态切换（探索 → Boss / 狂热 / 结算）用**横向小节对齐（Horizontal Bar-Quantized Switch）**或短过门/Stinger，按音频时钟而非帧耗时调度。
   - 长循环底乐时长尽量 `>= 90 s`，在过零点做余弦交叉淡化拼接，首尾零咔哒声、零静音缺口。

## 流程

1. **全量盘点与跨作去重。**
   - 盘点现有全部音轨、时长、声道、采样率、编码格式与 `SHA-256`，确认同产品线内零撞车、零静音轨、零运行时合成残留。
2. **确立音色圣经与事件映射表。**
   - 为作品写定乐器编配、BPM、调性、情绪分段（标题 / 常规 / 紧张或冲刺 / 胜利 / 失败）以及完整 SFX 触发清单（含并发上限 `maxPolyphony` 与冷却防刷屏窗口）。
3. **商用合规采源或生成。**
   - 原创配乐可通过合规商用音乐生成工具（如具备商用授权的 AI 编曲工具或原声作曲）导出无损母带及分轨；拟音素材可选用可核查的 CC0 / 商用许可库并二次叠层加工。
   - 每条素材必须在来源清单留存授权类型、原始出处/工具与处理参数。
4. **批处理规范化与无缝裁剪。**
   - 统一母带预处理：去除首尾多余静音（SFX 触发延迟 `< 10 ms`）、统一采样率（`44.1 kHz` 或 `48 kHz`）、静音/防削波检查、音乐找过零循环点并验证首尾衔接；网页运行包按需编码为高效 MP3/OGG/AAC（长音乐流式按需加载，短 SFX 预解码常驻内存）。
5. **接入混音总线与平台合规钩子。**
   - 接通浏览器首次手势解锁 `AudioContext`（在 `pointerup`／`touchend`／`click` 里调用 `resume()`；手机上在 `pointerdown`／`touchstart` 里调用无效），页面失焦/隐藏自动静音挂起且隐藏期间不恢复（只在 `!document.hidden` 时 `resume()`）、广告播放前强制静音且广告结束后按用户原状态恢复（含 `adError` 安全回退）。
6. **客观计量 + 真人听审分离报告。**
   - 用 `ffmpeg -hide_banner -nostats -i <clip> -vn -af ebur128=peak=true:framelog=quiet -f null -` 测量每条资产及合成会话的集成响度（`I`）与真峰值（`Peak`），同时检查频谱/静音比例/循环接缝。
   - 在状态报告中明确区分：**客观响度与播放链路已验** vs **真人耳机/外放听感（织体平衡、闪避呼吸感、踩点顺滑度）仍待人工听审**，绝不冒充已听审。

## 输出

- 达标的商用音轨与多变体 SFX 资源包（带总线配置与自适应状态机）。
- 自动化响度/真峰值/时长/唯一 `SHA-256` 审计表。
- 待真人耳机与手机外放复核的定向听审清单。

## 常见坑

- **把滑块数值直接当 dB 传入**：`0.5` 变成 `+0.5 dB`、`0` 变成满音量。
- **单轨道硬切**：无小节对齐或无淡化直接切换战斗音乐，听感像卡顿掉线。
- **多条分轨各自启动**：不共享同一 `AudioContext.currentTime` 起播偏移，循环两分钟后相位飘移错拍。
- **闪避释放过快导致“抽吸感”（Pumping）**：闪避释放时长建议 `300–500 ms`，避免每次短音效都把配乐抽得忽大忽小。
- **忽视真机外放频段**：手机小喇叭几乎没有 `100 Hz` 以下超低频，关键打击与预警信号必须在 `300 Hz–4 kHz` 有清晰能量。

实测与上游依据见 [references/evidence.md](references/evidence.md)。
