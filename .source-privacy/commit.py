#!/usr/bin/env python3
"""Commit anonymously with Los Angeles dates; preserve author time on amend."""
from datetime import datetime
import json
import os
from pathlib import Path
import subprocess
import sys
from zoneinfo import ZoneInfo

location=Path(__file__).resolve()
root=location.parent.parent if location.parent.name=='.source-privacy' else Path(subprocess.check_output(['git','rev-parse','--show-toplevel'],text=True).strip())
profile_path=root/'.source-privacy/profile.json'
if not profile_path.is_file():profile_path=location.with_name('policy.json')
profile=json.loads(profile_path.read_text())
args=sys.argv[1:]
for arg in args:
    if arg in {'--author','--date','--reset-author','--no-verify','-n','-C','-c','--reuse-message','--reedit-message'} or arg.startswith(('--author=','--date=','--reuse-message=','--reedit-message=')):
        raise SystemExit('Identity/date overrides are not supported by the privacy commit wrapper.')
zone=ZoneInfo('America/Los_Angeles');now=datetime.now(zone).isoformat(timespec='seconds');author=now
if '--amend' in args:
    epoch=int(subprocess.check_output(['git','-C',str(root),'show','-s','--format=%at','HEAD']))
    author=datetime.fromtimestamp(epoch,zone).isoformat(timespec='seconds')
env=dict(os.environ,TZ='America/Los_Angeles',GIT_AUTHOR_NAME=profile['name'],GIT_AUTHOR_EMAIL=profile['email'],GIT_COMMITTER_NAME=profile['name'],GIT_COMMITTER_EMAIL=profile['email'],GIT_AUTHOR_DATE=author,GIT_COMMITTER_DATE=now)
raise SystemExit(subprocess.call(['git','-C',str(root),'-c','commit.gpgsign=false','commit',*args,'--author='+profile['name']+' <'+profile['email']+'>','--date='+author],env=env))
