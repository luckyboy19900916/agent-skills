#!/usr/bin/env python3
"""Use a Devin cloud session as a throwaway test machine.

  devin_box.py sessions [--wait SECS]           list the account's cloud sessions (id, updated, title)
  devin_box.py run ID 'command' [--timeout S]   run one shell command on the session's machine
  devin_box.py push ID LOCAL_FILE REMOTE_PATH   upload a file in chunks, verified by SHA-256
  devin_box.py pull ID REMOTE_PATH LOCAL_FILE   download a file in chunks, verified by SHA-256

Drives the logged-in Devin CLI (`$DEVIN_BIN`, default `devin`). It never reads or changes credentials.
REMOTE_PATH may start with `~/`. Works against Ubuntu and macOS sessions (bash -ic on the remote side).
"""
import argparse
import base64
import fcntl
import hashlib
import json
import os
import pty
import re
import select
import shlex
import signal
import struct
import subprocess
import sys
import termios
import time
import uuid
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

DEVIN = os.environ.get("DEVIN_BIN", "devin")
MAX_COMMAND = 30000      # the server rejects a command of 30000 or more characters (HTTP 400)
PUSH_CHUNK = 28000       # base64 characters per upload command, leaving room for the wrapper
PULL_CHUNK = 1000000     # base64 characters per download command (1 MB of stdout verified)
PARALLEL = 4
BEGIN, END = "@@DEVIN_BOX_BEGIN@@", "@@DEVIN_BOX_END@@"
TERMINAL_NOISE = re.compile(r"\x1b\][^\x07]*\x07|\x1b\[[0-9;?]*[ -/]*[@-~]|\x1b[()][A-Z0-9]|\x1b[=>]")
SHELL_NOISE = ("Sourcing shell config", "cannot set terminal process group", "no job control in this shell")


def drs(session, command, timeout=120):
    """Run one command through `devin cloud drs run`; return (status, exit_code, stdout, stderr) unmodified."""
    if len(command) >= MAX_COMMAND:
        sys.exit(f"command is {len(command)} characters; the server only accepts fewer than {MAX_COMMAND}")
    proc = subprocess.run([DEVIN, "cloud", "drs", "run", "--devin-id", session, "--command", command,
                           "--timeout", str(timeout)],
                          stdin=subprocess.DEVNULL, capture_output=True, text=True, timeout=timeout + 60)
    try:
        reply = json.loads(proc.stdout)
    except json.JSONDecodeError:
        detail = (proc.stdout + proc.stderr).strip()[:1500]
        hint = " (403 also means: no such session, or the id is not a cloud session id)" if "403" in detail else ""
        sys.exit(f"drs run failed, rc={proc.returncode}{hint}: {detail}")
    response = reply.get("response", {})
    return reply.get("status"), response.get("exit_code"), response.get("stdout") or "", response.get("stderr") or ""


def framed(session, command, timeout=120):
    """Run a command whose stdout must come back byte-exact; fail on a nonzero exit."""
    status, code, out, err = drs(session, f"printf %s {BEGIN}; {command}; rc=$?; printf %s {END}; exit $rc", timeout)
    if code != 0 or BEGIN not in out or END not in out:
        sys.exit(f"remote command failed (status={status}, exit={code}): {command[:200]}\n{err.strip()[-1500:]}")
    return out.split(BEGIN, 1)[1].rsplit(END, 1)[0]


def remote_path(path):
    return '"$HOME/' + path[2:].replace('"', '\\"') + '"' if path.startswith("~/") else shlex.quote(path)


def remote_sha256(quoted):
    return f"{{ sha256sum {quoted} 2>/dev/null || shasum -a 256 {quoted}; }} | cut -d' ' -f1"


def cmd_sessions(args):
    pid, fd = pty.fork()
    if pid == 0:
        fcntl.ioctl(0, termios.TIOCSWINSZ, struct.pack("HHHH", 50, 220, 0, 0))
        os.environ["TERM"] = "xterm-256color"
        os.execvp(DEVIN, [DEVIN, "ssh"])
    screen = b""
    deadline = time.time() + args.wait
    while time.time() < deadline:
        ready, _, _ = select.select([fd], [], [], 0.5)
        if ready:
            try:
                screen += os.read(fd, 65536)
            except OSError:
                break
    os.kill(pid, signal.SIGTERM)  # the picker is our own child; nothing was selected
    os.waitpid(pid, 0)
    text = TERMINAL_NOISE.sub("", screen.decode("utf-8", "replace")).replace("\r", "\n")
    rows = {}
    for line in text.splitlines():
        match = re.search(r"●\s*(.*?)\s{2,}(devin-[0-9a-f]{32})\s+\S+\s+\S*\s+(.*?)\s*$", line)
        if match:
            rows[match.group(2)] = (match.group(3), match.group(1))
    counts = re.findall(r"(\d+) sessions?\b", text)
    if not rows:
        print(f"no cloud sessions listed (header count: {counts[-1] if counts else 'not shown'})")
        if not counts:
            print("picker output tail:\n" + "\n".join(l for l in text.splitlines() if l.strip())[-1500:])
        return
    for session, (updated, title) in rows.items():
        print(f"{session}\t{updated}\t{title}")


def cmd_run(args):
    status, code, out, err = drs(args.session, args.command, args.timeout)
    out = TERMINAL_NOISE.sub("", out)
    err = TERMINAL_NOISE.sub("", err)
    print("\n".join(l for l in out.split("\n") if not l.startswith(SHELL_NOISE[0])), end="")
    err = "\n".join(l for l in err.splitlines() if not any(n in l for n in SHELL_NOISE)).strip()
    if err:
        print(err, file=sys.stderr)
    if status != "completed":
        print(f"[status={status}]", file=sys.stderr)
    sys.exit(code if isinstance(code, int) else 1)


def cmd_push(args):
    data = Path(args.local).read_bytes()
    digest = hashlib.sha256(data).hexdigest()
    text = base64.b64encode(data).decode()
    parts = [text[i:i + PUSH_CHUNK] for i in range(0, len(text), PUSH_CHUNK)] or [""]
    staging = f'"$HOME/.devin_box/{uuid.uuid4().hex}"'
    framed(args.session, f"mkdir -p {staging}")
    with ThreadPoolExecutor(PARALLEL) as pool:
        list(pool.map(lambda i: framed(args.session, f"printf %s '{parts[i]}' > {staging}/c.{i:05d}", 90),
                      range(len(parts))))
    target = remote_path(args.remote)
    remote_digest = framed(args.session, f'mkdir -p "$(dirname {target})" && cat {staging}/c.* | base64 -d > {target}'
                                         f" && rm -rf {staging} && {remote_sha256(target)}").strip()
    if remote_digest != digest:
        sys.exit(f"SHA-256 mismatch after upload: local {digest}, remote {remote_digest}")
    print(f"pushed {len(data)} bytes in {len(parts)} chunks, sha256 {digest}")


def cmd_pull(args):
    source = remote_path(args.remote)
    staging = f'"$HOME/.devin_box/{uuid.uuid4().hex}.b64"'
    size, digest = framed(args.session, f'mkdir -p "$HOME/.devin_box" && base64 < {source} | tr -d "\\n" > {staging}'
                                        f" && wc -c < {staging} && {remote_sha256(source)}").split()
    count = max(1, -(-int(size) // PULL_CHUNK))
    with ThreadPoolExecutor(PARALLEL) as pool:
        chunks = list(pool.map(lambda k: framed(args.session, f"dd if={staging} bs={PULL_CHUNK} skip={k} count=1 2>/dev/null", 180),
                               range(count)))
    framed(args.session, f"rm -f {staging}")
    data = base64.b64decode("".join(chunks))
    if hashlib.sha256(data).hexdigest() != digest:
        sys.exit(f"SHA-256 mismatch after download: remote {digest}, local {hashlib.sha256(data).hexdigest()}")
    Path(args.local).write_bytes(data)
    print(f"pulled {len(data)} bytes in {count} chunks, sha256 {digest}")


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = parser.add_subparsers(dest="action", required=True)
    p = sub.add_parser("sessions")
    p.add_argument("--wait", type=float, default=15, help="seconds to let the picker load (default 15)")
    p.set_defaults(func=cmd_sessions)
    p = sub.add_parser("run")
    p.add_argument("session")
    p.add_argument("command")
    p.add_argument("--timeout", type=int, default=120, help="server-side timeout in seconds (default 120)")
    p.set_defaults(func=cmd_run)
    p = sub.add_parser("push")
    p.add_argument("session")
    p.add_argument("local")
    p.add_argument("remote")
    p.set_defaults(func=cmd_push)
    p = sub.add_parser("pull")
    p.add_argument("session")
    p.add_argument("remote")
    p.add_argument("local")
    p.set_defaults(func=cmd_pull)
    args = parser.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
