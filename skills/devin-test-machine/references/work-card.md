# 交给 Devin 代理的工单

步骤多、要装环境时，让 Devin 代理自己在测试机上执行，本机只负责传产物和收结果。这个模式尚未在本方法里完整跑过，首次使用后把结果写进 [evidence.md](evidence.md)。原生端工单的更多经验见 [screen-motion-qa 的 remote-native-runs.md](../../screen-motion-qa/references/remote-native-runs.md)。

## 发单前

1. 会话已用保活 sleep 开好，产物已用 `devin_box.py push` 传到 `~/job/`，并记下 SHA-256。
2. 在 REPL 按两次 `Escape` 打断保活，查出远程 sleep 的 PID 并 kill 掉。
3. 把下面的工单填好，用 `tmux send-keys -l` 作为一条消息发出，再按 `Enter`。

## 模板

工单用英文写，一条消息发完，每一步都是可以照抄执行的命令：

```text
You are a test runner on this machine. Rules: do not write or change any code, do not use git,
do not upload or send anything anywhere, do not install anything not listed below, do not judge results.

Input: ~/job/artifacts.tgz, sha256 <SHA256>.
1. cd ~/job && (shasum -a 256 artifacts.tgz || sha256sum artifacts.tgz). If the hash differs,
   write "BAD INPUT" to ~/job/DONE and skip to the last step.
2. tar -xzf artifacts.tgz && mkdir -p ~/job/out
3. <setup command, exact>
4. <test command, exact; results written under ~/job/out/>
For every step, save its output to ~/job/out/step-<n>.log and its exit code to ~/job/out/step-<n>.rc.
If a step fails, record it and continue with the next step; do not try to fix anything.
5. Write ~/job/DONE with one line per step: "step <n> rc=<code>".
6. Finally run `sleep <SECONDS>` in the foreground as a keepalive, and reply 'done' only after it finishes.
```

## 发单后

- 本机每隔不超过 3 分钟用 `devin_box.py run <ID> 'cat ~/job/DONE 2>/dev/null || ls ~/job/out'` 查进度。这也是一次远程活动。
- 以 `~/job/DONE` 和 `~/job/out/` 里的文件为准。代理的最终回复可能丢失，也可能和文件不一致。
- 出现 `DONE` 后，立即拉回 `~/job/out/` 下的文件，然后按 SKILL.md 的"关机"一节收尾。不要等第 6 步的 sleep 到点。
- `<SECONDS>` 取会话预算剩余的秒数，保证代理做完第 5 步后 VM 仍在线，直到本机拉完结果。
