---
name: devin-test-machine
description: "Explicit-only remote test machine skill (Devin 云端测试机): runs checks the local host cannot run, such as real-GPU WebGL renderer and frame-time checks, WebKit/Safari smoke tests, macOS/Xcode/iOS Simulator or Windows runs, on a throwaway Devin cloud session (macOS, Ubuntu or Windows). Ships only build artifacts and standalone scripts, keeps the box awake while it works, pulls results back verified by SHA-256, and shuts the session down as soon as the job ends. Use only when the user invokes $devin-test-machine or explicitly asks to run tests on a Devin session or Devin test machine; do not activate implicitly."
---

# Devin 云端测试机

把一个 Devin 云端会话当一次性测试机。本机做不了的检查（真 GPU、macOS、WebKit、Xcode）放到那台机器上跑，只传构建产物和独立脚本，结果文件拉回本机再下结论。任务一结束立即关机。

## 何时用

- 本机没有 GPU 或不是 macOS，需要：真 GPU 下的 WebGL 渲染器与帧时间、WebKit（Safari 内核）冒烟、iOS 模拟器截图、macOS 或 Windows 上的构建与安装检查。
- 不用于：需要源码仓库、私有仓库、凭证或账号权限的任务；让 Devin 写代码或改仓库。

## 平台

| 平台 | 实测（2026-12-01） | 适合 |
| --- | --- | --- |
| macOS（用 `/platform` 选） | macOS 26.6.2，`Apple M4 Pro (Virtual)`，12 核，16 GB，显卡 `AppleParavirtGPU`。系统 Chrome 在 `/Applications/Google Chrome.app`，WebGL 渲染器 `ANGLE Metal Renderer: Apple Paravirtual device`。Playwright WebKit 不装系统库即可用。Node 24，Homebrew（有 `cwebp`）。文档：预装 Xcode 与 iOS 模拟器，计费目前与 Linux 相同（促销价） | 真 GPU 网页性能、WebKit、iOS/Xcode |
| Ubuntu（默认） | Ubuntu 22.04（AWS），8 核，31 GB，无 GPU，Chrome 为 `llvmpipe` 软件渲染；Playwright WebKit 缺 `libgtk-4` 等系统库 | 只做 CPU 任务，不能做 GPU 检查 |
| Windows | 未实测 | — |

## 硬规则

1. 只传构建产物（如 `dist/`）和不依赖源码树的检查脚本。不传源码、`.git`、`.env`、凭证、`~/.ssh`、`~/.config`、本机私人路径。打包后先 grep 一遍主机路径、邮箱和账号名。
2. 不重新登录，不读不改 Devin 的凭证文件，不找其他凭证。不改组织默认平台（会影响同账号所有会话），只用 `/platform` 选本会话的系统。
3. 同一账号同一时刻只开一个会话：开之前用 `devin_box.py sessions` 看账号上的会话、用 `ps` 看全机的 `devin` 进程，并用调用方约定的锁文件 `flock -n`。不同 OS 用户看不到彼此的锁文件，所以账号级检查不能省。
4. 每个会话先定时间预算（没有约定时不超过 30 分钟），到点前必须收尾。
5. Devin 代理只当执行者：不写代码、不改仓库、不提交、不上传到别处。产品判断留在本机。
6. 结果以拉回本机、SHA-256 一致的文件为准，不以 Devin 的聊天回复为准。阈值和断言不在远程改。

## 保活：任务进行中不能让它睡着

- 会话的对话一结束（代理回复完），约 5 分钟后就休眠。文档写的是默认闲置 5 分钟休眠，Windows 与 GPU 机为 30 分钟。休眠时只把磁盘存成快照，正在跑的进程全部丢失。
- 已验证的保活方法：让 Devin 代理在前台跑 `sleep N`，N 取会话预算剩余的秒数。代理处于"正在执行"时 VM 一直在线，本机照常用 `drs run` 干活。
- 交给代理的工单，最后一步也必须是前台 `sleep N`（见 [references/work-card.md](references/work-card.md)），否则它一回复完就开始倒计时。
- 预算内还没做完而 sleep 快到点时，在 REPL 里再发一条 sleep 消息续上。不要等它睡了再唤醒：进程已经丢了，环境要重建。
- 只靠 `drs run` 能否阻止休眠未验证，不要依赖。

## 关机：任务一结束立即关，不等 sleep 到点

按顺序做完：

1. 拉回所有结果，核对 SHA-256。
2. 删掉远程工作目录（休眠时会存进快照）。
3. 在 REPL 按两次 `Escape`，打断代理。
4. 用 `devin_box.py run <ID> 'ps -axo pid,etime,command | grep -E "[s]leep <N>"'` 查出保活 sleep 的 PID，再 `kill <PID>`。只对本机进程发 SIGINT 不会结束远程 sleep。
5. 在 REPL 输入 `/archive` 归档会话。它能否立即停机还没实测，首次使用后把结果写进 evidence。
6. `/exit` 退出 REPL，再 `tmux -L devbox kill-server` 关掉自己开的 tmux。
7. 用 `devin_box.py sessions` 确认没有残留，然后记账。

`devin rm` 删不掉云端会话。做完第 3、4 步后代理已经空闲，就算归档没有让它立即停机，平台也会在约 5 分钟后让它休眠。

## 流程

### 0. 本机准备（不占会话）

- 从已提交版本构建，不用工作树：`D=$(mktemp -d) && git -C <repo> archive HEAD | tar -x -C "$D"`，在 `$D` 里构建。
- 把产物和独立脚本打成一个 tgz，记下 SHA-256，按硬规则 1 grep 一遍。
- 写好远程要跑的命令，或者要交给代理的工单。`devin` 不在 PATH 时设 `DEVIN_BIN`。

### 1. 开会话（交互式 REPL，用 tmux 驱动）

`devin --cloud -p` 不能选平台，所以用交互式 REPL：

```bash
tmux -L devbox new-session -d -s dv -x 180 -y 48 -c <不属于任何 git 仓库的空目录> \
  "flock -n <锁文件> $DEVIN_BIN --cloud; echo EXITED rc=\$?; sleep 600"
tmux -L devbox capture-pane -p -t dv      # 等出现输入框
tmux -L devbox send-keys -t dv -l '/platform'; tmux -L devbox send-keys -t dv Enter
# 屏幕出现 "Which OS should Devin continue in?"：1 Ubuntu / 2 macOS / 3 Windows
# 用 Down 移到目标、Enter 确认，屏幕应出现 "✓ Platform set to macOS"
tmux -L devbox send-keys -t dv -l "Run \`sleep 1500\` in the foreground and do nothing else; reply 'done' after it finishes."
tmux -L devbox send-keys -t dv Enter       # 这一刻才真正创建云端会话
```

每按一步先 `capture-pane` 看屏幕；界面文字和预期不符就停下来，不要盲按。

### 2. 取会话 ID

运行 `devin_box.py sessions`：开会话之前没有、更新时间为 "just now" 的那一条就是。日志里的 `session_id=` 是本机交接层的 ID，拿它调 `ssh-info` 或 `drs run` 只会得到 403。

### 3. 传产物、执行

- **本机中转**（命令少、要精确控制时，已验证）：
  `devin_box.py push <ID> artifacts.tgz '~/job/artifacts.tgz'`，
  `devin_box.py run <ID> 'cd ~/job && tar -xzf artifacts.tgz && …' --timeout 300`
- **交给 Devin 代理**（步骤多、要装环境时推荐，未实测）：先 push 产物，再按两次 `Escape` 打断保活 sleep，按 PID kill 掉它，然后在 REPL 发一张工单，格式见 [references/work-card.md](references/work-card.md)。本机每隔不超过 3 分钟用 `run` 查一次 `~/job/DONE`。

### 4. 拉结果

`devin_box.py pull <ID> '~/job/out/result.json' ./result.json`，每个结果文件都要拉。脚本会核对 SHA-256，不一致就报错退出。

### 5. 关机、记账

按"关机"一节做完。账本记：会话 ID、平台、用途、起止时间、结果、结果文件路径。

## 已知限制与报错

- `drs run` 单条命令必须少于 30000 字符，否则返回 400 "Command is too long"。脚本按每块 28000 字符上传、每块 1 MB 下载。
- `drs run` 返回的 stdout 带 `Sourcing shell config` 和 `ESC]633;…BEL` 控制序列。`run` 会清掉；push 和 pull 用定界符取原样字节。
- `ssh-info` 或 `drs run` 报 403：会话 ID 不存在、不属于你，或者用了日志里的交接层 ID。这不是账号权限问题，不要重新登录。
- `drs whoami` 报 "no organization configured"：开过一次云端会话后，CLI 会自动把 `org_id` 写进用户配置。
- `devin ssh` 没有 TTY 时报 `No such device or address (os error 6)`；直连 `ssh <ID>@ssh.devin.ai` 要在浏览器里审批。无人值守时一律走 `drs run`。
- `drs sandbox-create --repo` 必须挂一个仓库，违反硬规则 1，不用。
- 远程账户：macOS 是用户 `devin`、家目录 `/Users/devin`；Ubuntu 是用户 `ubuntu`。命令都由 `bash -ic` 执行。

## 脚本

[scripts/devin_box.py](scripts/devin_box.py)：`sessions` 列出账号上的云端会话；`run` 执行一条远程命令，并返回远程退出码；`push` 和 `pull` 分块传文件并核对 SHA-256。脚本只调用已登录的 Devin CLI，不读凭证。

实测记录见 [references/evidence.md](references/evidence.md)。
