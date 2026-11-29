# 设计入口

在任一设备上说「启用设计入口」并写明产品和任务。例如：

> 启用设计入口。检查 Owl Sleep 首页第 10 秒的画面与目标图是否一致，列出需要真机复核的地方。

这是 Codex 与 Claude Code 共用的任务入口。先读目标产品的当前设计与状态，写下一句能观察到的验收，再根据用户明确提出的任务打开下表的一份方法。只要求评估或出方案时，交付停在评估或方案。只说「启用设计入口」时，先让用户选择对象和想看到的变化。多种方法都合适时，先走能回答当前问题的最短一条。

| 用户想完成什么 | 打开的方法 | 交付时拿什么验证 |
| --- | --- | --- |
| 检查已有画面、转场与定稿的差别 | [screen-motion-qa](skills/screen-motion-qa/SKILL.md) | 相同视口、状态和时间的对照图；动效用连续帧，标出须上真机的结论 |
| 重新设计一个已有 App 页面 | [app-design-pipeline](skills/app-design-pipeline/SKILL.md) | 真实页面旅程、候选方向、选定目标及客户端复核，实施范围随任务确定 |
| 把「更自然」「更有手感」变成可检查的要求 | [falsifiable-design-loop](skills/falsifiable-design-loop/SKILL.md) | 正例、反例，以及什么观察结果会推翻这次判断 |
| 发布前从玩家角度试玩网页游戏 | [game-release-playtest](skills/game-release-playtest/SKILL.md) | 指定构建、输入路径、问题复现及仍需人工或平台验证的项目 |
| 给已上线的网页游戏加短 2D 精灵动画 | [sprite-animation-pipeline](skills/sprite-animation-pipeline/SKILL.md) | 批准的源帧、锚点一致的动画条带、游戏内逐帧回放 |
| 将已批准的硬件概念图做成可打印模型 | [concept-to-print](skills/concept-to-print/SKILL.md) | 正侧轮廓、关键特征、尺寸和切片记录，实物装配单独验证 |
| 搭建或整改一个产品仓的文档与规划；判断反复出现的问题该回到哪一层 | [product-loop](skills/product-loop/SKILL.md) | 只读宪章、产品、规划、交接四份就能接手；同一事实只出现一处；无断链 |

新产品若尚无界面或批准的目标，先交付用户旅程、草图或方案，并写明待确认的选择。优先用当前设备可用的原型工具。第三方设计插件可补充出图、取稿或评审，具体接入取决于本机权限。现有方法的触发范围、对执行和独立评审的要求仍以各自的说明为准。

## 在另一台设备或另一个产品使用

- 在本仓开 Codex 或 Claude Code，直接使用上面的句子。
- 已配置的 iMac 和 Linux 共用同一约定路径。在任一产品仓可直接说「读取 `~/.local/share/agent-skills/DESIGN.md`，启用设计入口，试玩 Hootnest 首关」。需要本仓最新版时，先执行 `git -C ~/.local/share/agent-skills pull --ff-only`。
- 在另一个产品仓开会话，把本文件的 GitHub 链接和产品任务放在同一条消息里，例如「启用设计入口。先读 <共享 DESIGN.md 链接>，按本仓的游戏设计试玩 Hootnest」。客户端没有 GitHub 读取权限时，可提供本机本仓检出的 `DESIGN.md` 文件路径；表内链接都相对它解析。
- 产品仓的 `PRODUCT.md`、已批准设计和状态记录决定验收。尤其是 `ai-minigames/games/<id>/docs/DESIGN.md`，它记的是该游戏该做成什么样。本文件只选择做这项工作的方法。
- 换设备接手同一轮时，带上共享方法的 commit 链接、产品 commit 或构建号、已批准目标和当前证据。新任务可读默认分支最新版。相同版本的文件与路线可跨机复用；真机、模拟器、模型、订阅与第三方授权在执行设备上分别确认。
