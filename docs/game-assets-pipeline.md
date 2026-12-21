# 共享游戏商用资产与工具链索引

本文档为跨产品共用的游戏美术、3D 建模、音效配乐与网页优化工具索引，配合本仓 **B · 生命周期工作流**（`game-polish-pipeline`）、**C · 游戏专项工艺（7 项）**与 **E · 独立验收**（`game-release-playtest`）协同使用。任何产品仓（如 `ai-minigames`）只需引用此处方法，并在各自仓库内记录本项目的 `source.kind`、授权证明与运行时 `SHA-256`。

## 1. 专业游戏 Skill 路由表

| 角色 / 阶段 | 对应 Skill | 核心交付 |
| --- | --- | --- |
| **B · 生命周期工作流** · Demo 后 11 维动态推进与拍板精修总编排 | [game-polish-pipeline](../skills/game-polish-pipeline/SKILL.md) | 主矛盾诊断 → 参考与技能匹配 → 用户拍板 → 单项精修 → 实操与真人退场 |
| **C · 游戏工艺** · 3D 英雄/Boss/道具生成、绑定与网页压缩 | [tripo-3d-web-pipeline](../skills/tripo-3d-web-pipeline/SKILL.md) | 设定图 → Tripo/CC0 → Blender 规范化 → WebP/Meshopt GLB |
| **C · 游戏工艺** · 2D 角色/道具/无缝瓦片/视差背景/9-slice UI | [game-art-2d-pipeline](../skills/game-art-2d-pipeline/SKILL.md) | 美术圣经、单一种子派生、真透明抗毛边与双视口验图 |
| **C · 游戏工艺** · 已上线 2D 角色短动作条带 | [sprite-animation-pipeline](../skills/sprite-animation-pipeline/SKILL.md) | 单图整条生成、不动锚点对齐、洋葱皮与逐帧回放 |
| **C · 游戏工艺** · 自适应配乐、混音总线与拟音 SFX | [game-audio-soundscape](../skills/game-audio-soundscape/SKILL.md) | `-18 LUFS` 网页响度、`MusicDuck`、多变体 SFX、过零无缝循环 |
| **C · 游戏工艺** · 打击感、镜头抖动、顿帧与无障碍 | [game-feel-juice-opt](../skills/game-feel-juice-opt/SKILL.md) | 三档事件反馈、实时 Trauma²、ID 守卫顿帧、WCAG 闪屏红线 |
| **C · 游戏工艺** · 关卡节奏、软锁检验、数值平衡与次日留存 | [game-mechanics-balance-opt](../skills/game-mechanics-balance-opt/SKILL.md) | 控制器实测、状态图防软锁、蒙特卡洛机器人、每日/无尽循环 |
| **C · 游戏工艺** · 移动端帧率、高刷稳定与 20 MB 流式首屏 | [web-game-perf-mobile-opt](../skills/web-game-perf-mobile-opt/SKILL.md) | 3× DPR / 4× CPU 模拟剖析、零 GC 池、着色器预热、5 视口触控 |
| **E · 独立验收** · 发布前独立玩家盲测 | [game-release-playtest](../skills/game-release-playtest/SKILL.md) | 生产构建真实键鼠触控试玩、截图复现与缺陷分级 |

## 2. 商用级资产采购与生成分层

### 3D 建模与材质

| 来源 | 定位 | 授权与商用边界 | 推荐接入方式 |
| --- | --- | --- | --- |
| **Tripo Studio MCP**（付费 Pro/商业套餐） | 定制英雄角色、Boss、独特机关、风格化地标、骨骼绑定 | 仅在付费商用套餐（Private Models · Commercial Use）下用于正式商业发行；严禁记录凭证与签名链接 | Streamable HTTP MCP（`https://msapi.tripo3d.ai/mcp`）；先出设定图再 Image-to-3D |
| **3dassets.dev** | 重复环境道具（树石、灯笼、木箱、围栏、建筑套件） | **CC0 1.0 Universal**（免署名商用） | 无认证 REST API（`https://3dassets.dev/api/v1`）或 MCP（`https://3dassets.dev/mcp`），下载一次本地缓存 |
| **Kenney / KayKit / Quaternius / Poly Haven** | 模块化地块、低模环境与 HDRI/PBR 材质底板 | CC0 1.0（需核对各包 `LICENSE` 文件并留档） | 仅作环境底板，英雄/关键道具用 Tripo 定制去“通用素材包感” |
| **Blender 4.5+ & `@gltf-transform/cli`** | 本地无头几何清理、原点朝向锁、去 Root Motion、贴图降采样与 Meshopt/Draco 压缩 | GPL 工具链（输出资产归属创作者） | `Blender --background --python` + `npx @gltf-transform/cli optimize` |

### 2D 美术、精灵与 UI 框件

| 来源 | 定位 | 关键门禁 |
| --- | --- | --- |
| **内置图像生成代理 / 商用生图工具** | 角色设定图、单条精灵表、手绘标题 Logo、视差背景、9-slice 装饰框与商店三比例封面 | 必须单一种子图派生；纯底色抠像（`#FF00FF`）+ 边缘防溢色 + `cwebp` / PNG 压缩；绝不把按钮动态文案烤进位图 |
| **本地图像处理（Pillow / NumPy / `cwebp`）** | 切片对齐、洋葱皮检查、3×3 平铺测试、真透明像素验收与体积压制 | 强制检查真 Alpha 通道，禁止假棋盘格与每帧独立曝光拉伸 |

### 音乐、自适应分轨与拟音 SFX

| 来源 | 定位 | 关键门禁 |
| --- | --- | --- |
| **商用授权 AI 编曲工具**（如 Gemini API / Lyria、付费商用 Suno / Udio / Flow Music，或原声作曲） | 每款游戏专属主题配乐 + Calm / Tension / Boss 纵向分轨与 Stinger | 核对商用条款并存档；同 BPM 同长度导出；`ffmpeg ebur128` 实测 `-18 LUFS ±2` / `<= -1 dBTP` |
| **可核查 CC0 拟音库**（如 Kenney Audio、Sonniss GDC、OpenGameArt CC0、核验过的 Freesound CC0） | 脚步、木石碰撞、羽毛振翅、玻璃折射、机械绞盘等基础 Foley 叠层素材 | 必须登记原始 URL 与 CC0 许可；每类高频事件产出 3–5 变体；全产品线音频零 `SHA-256` 碰撞 |
| **`ffmpeg` 批处理管线** | 去头尾静音（`< 10 ms` 起音）、过零余弦交叉淡化无缝循环（`>= 90 s`）、`ebur128` 响度校验 | 客观指标通过后，仍须单列真人耳机与手机外放听审项 |

## 3. 平台体量红线与高规格资产共存策略

即使制作端“资源不设上限”，网页端运行交付仍必须守住分发平台硬指标（以 CrazyGames 为基准）：

1. **流式首屏预算 `<= 20 MB`**（建议目标 `<= 12–16 MB` 留余量）：首屏只载入标题页、公共混音与第 1 关/当前关资产；后续章节 3D 模型、背景与紧张分轨按章节动态懒加载并支持 `.dispose()` 释放。
2. **禁止资产重复打包**：运行时大文件统一由 `import` 或统一静态清单管理，严禁 `public/` 与 `src/` 各自带一份。
3. **来源与隐私红线**：每件正式入库的模型、贴图、音频都记录 `source.kind`、授权协议、工具/版本、原始归档及运行时 `SHA-256`；绝不把账号邮箱、密码、API Key 或带签名临时 URL 写入仓库或日志。
