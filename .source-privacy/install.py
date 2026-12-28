#!/usr/bin/env python3
"""Install privacy hooks into the common Git directory, including old worktrees."""
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys

sys.dont_write_bytecode = True
from _hooks import managed_hooks

def install_managed(root: Path) -> None:
    def git(*args):return subprocess.check_output(['git','-C',str(root),*args],text=True).strip()
    rules=json.loads((root/'.source-privacy/policy.json').read_text())
    if rules.get('fingerprint_algorithm')=='hmac-sha256-v1':
        key=Path.home()/'.config/source-privacy/key'
        if not key.is_file() or len(key.read_bytes())!=32:raise SystemExit('Provision the private privacy key on this account before installing or uploading.')
    common=Path(git('rev-parse','--path-format=absolute','--git-common-dir'))
    hooks=common/'privacy-hooks';hooks.mkdir(exist_ok=True)
    for name in ['privacy.py','policy.json','commit.py']:
        shutil.copy2(root/'.source-privacy'/name,hooks/name)
    scripts=managed_hooks(root)
    for name,data in scripts.items():
        file=hooks/name;file.write_text(data);file.chmod(0o755)
    profile=json.loads((root/'.source-privacy/profile.json').read_text())
    for key,value in [('user.name',profile['name']),('user.email',profile['email']),('user.useConfigOnly','true'),('core.hooksPath',str(hooks)),('alias.private-commit','!python3 "$(git rev-parse --git-common-dir)/privacy-hooks/commit.py"')]:git('config','--local',key,value)
    print('Privacy hooks installed for this repository and its linked worktrees.')


if __name__ == "__main__":
    from onboard import main

    sys.exit(main(["--install", str(Path(__file__).resolve().parent.parent)]))
