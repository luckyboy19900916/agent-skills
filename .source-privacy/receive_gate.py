#!/usr/bin/env python3
"""Tested staging receive gate; install it only with a separate trusted publisher."""
import os
from pathlib import Path
import re
import subprocess
import sys

TARGET = "refs/heads/main"
OID = re.compile(r"[0-9a-f]{40}\Z")
ZERO = "0" * 40


def main():
    if len(sys.argv) != 2:
        sys.exit("BLOCKED: missing trusted validator path")
    validator = Path(sys.argv[1])
    if not validator.is_absolute() or not validator.is_file():
        sys.exit("BLOCKED: trusted validator is not available")
    raw = sys.stdin.read(1025)
    if len(raw) > 1024:
        sys.exit("BLOCKED: update records are too large")
    updates = raw.splitlines()
    if len(updates) != 1:
        sys.exit("BLOCKED: only a single main-branch update is accepted")
    record = updates[0].split()
    if (len(record) != 3 or record[2] != TARGET or
            any(not OID.fullmatch(oid) or oid == ZERO for oid in record[:2])):
        sys.exit("BLOCKED: branch creation, deletion or alternate refs are not accepted")
    old, new, _ = record
    # Preserve receive-pack quarantine so the validator can read candidate objects.
    env = dict(os.environ, GIT_NO_REPLACE_OBJECTS="1", GIT_NO_LAZY_FETCH="1",
               GIT_ALLOW_PROTOCOL="", GIT_OPTIONAL_LOCKS="0")
    def git(*args):
        return subprocess.check_output(["git", *args], env=env, text=True).strip()
    try:
        if git("rev-parse", "--is-bare-repository") != "true" or not env.get("GIT_QUARANTINE_PATH"):
            sys.exit("BLOCKED: run only inside Git's isolated receive operation")
        if git("rev-parse", "--is-shallow-repository") != "false":
            sys.exit("BLOCKED: incomplete history")
        if git("rev-parse", "--verify", TARGET) != old:
            sys.exit("BLOCKED: outdated base")
        if git("cat-file", "-t", new) != "commit":
            sys.exit("BLOCKED: new main must be a commit")
        git("merge-base", "--is-ancestor", old, new)
        subprocess.run([sys.executable, "-B", str(validator), "push", "--read-only"],
                       input=f"{TARGET} {new} {TARGET} {old}\n",
                       env=env, text=True, check=True)
    except (OSError, subprocess.CalledProcessError):
        sys.exit("BLOCKED: candidate did not pass the receive check")

if __name__ == "__main__":
    main()
