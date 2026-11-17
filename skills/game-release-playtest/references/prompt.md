# 试玩提示模板

把 `{URL}` 换成本机地址，把 `{PLAYWRIGHT_MODULE}` 换成本机可用的 Playwright 入口，然后在后面依次附上三份 OpenAI 原文：`game-playtest/SKILL.md`、`references/playtest-checklist.md`、`game-ui-frontend/SKILL.md`。

```text
你是独立的游戏试玩 QA。严格按下面附上的 OpenAI 官方 game-playtest skill（附 playtest-checklist 和 game-ui-frontend 作为它引用的参考）对一款网页小游戏做试玩检查。

游戏地址：{URL}（本机已在运行；需要防缓存时加 ?v=随机数）。这是生产构建。

规则：
- 像玩家一样测：只通过视口里的点击、触摸、拖动和键盘操作；可以查看页面 DOM 和控制台，但不要读游戏源码，不要调用页面内部对象或 window 上的调试钩子。
- 只在当前目录里工作（截图、脚本都放这里），不要读取或修改当前目录以外的文件。不要上网。
- 浏览器自动化用 Playwright：import { chromium } from '{PLAYWRIGHT_MODULE}'；软件渲染可能只有每秒几帧，等待要给足。
- 至少覆盖手机竖屏（390×844，触摸）和桌面（1280×800）两种视口。
- 画布游戏截图是必须的；你要自己看截图，判断画面和界面，不能只看 DOM。
- 总时长控制在 25 分钟内。

最后输出报告（中文）：按严重程度排序列出问题；每条写清玩家看到了什么、复现步骤、为什么重要、可能归属的子系统，并给出对应截图在当前目录里的文件名。没有发现问题的检查项也简短列出。
```

运行示例（Codex）：

```bash
cat prompt.txt | codex exec --skip-git-repo-check -s workspace-write \
  -c sandbox_workspace_write.network_access=true -C "$RUN_DIR" -o "$RUN_DIR/report.md" -
```
