# 实测记录

## 2026-12-01：一款 WebGL 网页游戏（ai-minigames）的真 GPU 复核

背景：主机是 Linux，没有 GPU，浏览器只有 SwiftShader 软件渲染。产品要求两项真 GPU 检查：渲染器不是软件渲染；300 个敌人加 500 发子弹、1280×720 下帧时间 p95 ≤ 20 ms。检查脚本是独立的 `gpu-perf.mjs`，只依赖 `dist/` 和 Playwright。

- **前一天的 403**：`devin ssh` 请求 `ssh-info`、`drs run` 请求 `/sessions/<id>/command`，都返回 403。复查发现，拿全 0 的假 ID 也返回一模一样的 403。当时用的 ID 取自日志 `session_id=`，那是本机交接层的 ID，不在账号的云端会话列表里。换成会话列表里的 ID 后，`drs run` 返回 `exit_code 0`。结论：不是账号权限问题。
- **Ubuntu 会话（约 3.5 分钟）**：Ubuntu 22.04（AWS），8 核，31 GB，没有 `/dev/dri`，`lspci` 里没有显卡。Playwright Chromium 和系统 Chrome 的 WebGL 渲染器都是 `ANGLE (Mesa, llvmpipe …)`。Playwright WebKit 缺 `libgtk-4.so.1` 等系统库，启动失败。这个平台做不了 GPU 检查。
- **macOS 会话（约 6 分钟，从发出提示到退出 REPL）**：在 REPL 里用 `/platform` 选 macOS。dist 加脚本共 275 KB，转成 base64 后分 13 块上传，SHA-256 一致。`npm i playwright@1.64.1` 用了 10 秒，`npx playwright install chromium webkit` 用了 55 秒。`gpu-perf.mjs --chrome <系统 Chrome> --webkit` 结果 6/6 PASS：渲染器 `ANGLE Metal Renderer: Apple Paravirtual device`；帧时间 p50 16.7 ms、p95 16.8 ms、max 16.8 ms（被锁在 60 Hz 垂直同步，实际余量更大），draw calls 66；WebKit 1280×720 和 390×844 两个视口的开局、移动、暂停都通过。3 张截图转成 base64 共 4.8 MB，按每块 1 MB 拉回，SHA-256 一致。
- **同日发现的限制**：单条命令必须少于 30000 字符（超过返回 400）；单次返回 1 MB stdout 没有问题；只对本机进程发 SIGINT 不会结束远程 sleep，要按远程 PID kill；`devin rm` 删不掉云端会话。
- **用户补充**：macOS 会话在对话结束后约 5 分钟就会休眠，任务进行中必须保活；任务一结束要立即关机。

## 尚未验证

- `/archive` 能否立即停机。
- 只靠 `drs run` 能否阻止休眠。
- 工单模式（交给 Devin 代理执行，见 [work-card.md](work-card.md)）的第一次完整运行。
- Windows 平台；macOS 会话里 iOS 模拟器的启动和截图。
- `scripts/devin_box.py`：`sessions` 已对真实账号跑过。`push`、`pull`、`run` 已用本地替身测过 1.2 MB 往返、空文件、远程退出码、403 和超长命令；12-01 的真实会话用的是同样的远程命令，当时是手工执行。
