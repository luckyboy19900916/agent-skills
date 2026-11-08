#!/usr/bin/env python3
"""Install privacy hooks into the common Git directory, including old worktrees."""
import json
import os
from pathlib import Path
import shutil
import subprocess

root=Path(__file__).resolve().parent.parent
def git(*args):return subprocess.check_output(['git','-C',str(root),*args],text=True).strip()
rules=json.loads((root/'.source-privacy/policy.json').read_text())
if rules.get('fingerprint_algorithm')=='hmac-sha256-v1':
    key=Path.home()/'.config/source-privacy/key'
    if not key.is_file() or len(key.read_bytes())!=32:raise SystemExit('Provision the private privacy key on this account before installing or uploading.')
common=Path(git('rev-parse','--path-format=absolute','--git-common-dir'))
hooks=common/'privacy-hooks';hooks.mkdir(exist_ok=True)
for name in ['privacy.py','policy.json','commit.py']:
    shutil.copy2(root/'.source-privacy'/name,hooks/name)
project='''if test -f scripts/check-source.py; then python3 scripts/check-source.py; fi
''' if (root/'scripts/check-source.py').is_file() else ''
scripts={
 'pre-commit':'#!/bin/sh\nset -eu\npython3 "$(dirname "$0")/privacy.py" commit\n'+project,
 'commit-msg':'#!/bin/sh\nset -eu\npython3 "$(dirname "$0")/privacy.py" message "$1"\n',
 'pre-push':'''#!/bin/sh
set -eu
umask 077
updates=$(mktemp)
trap 'rm -f "$updates"' EXIT HUP INT TERM
cat > "$updates"
python3 "$(dirname "$0")/privacy.py" push < "$updates"
'''+project+'''git lfs pre-push "$@" < "$updates"
''',
}
for name,data in scripts.items():
    file=hooks/name;file.write_text(data);file.chmod(0o755)
profile=json.loads((root/'.source-privacy/profile.json').read_text())
for key,value in [('user.name',profile['name']),('user.email',profile['email']),('user.useConfigOnly','true'),('core.hooksPath',str(hooks)),('alias.private-commit','!python3 "$(git rev-parse --git-common-dir)/privacy-hooks/commit.py"')]:git('config','--local',key,value)
print('Privacy hooks installed for this repository and its linked worktrees.')
