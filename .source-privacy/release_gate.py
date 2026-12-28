#!/usr/bin/env python3
"""Pilot: check one immutable Agent Skills release candidate before upload."""
import argparse
import os
from pathlib import Path
import re
import subprocess
import sys

# Only the separately reviewed installation pins these values.
REPO = None
ORIGIN = None
TARGET = 'refs/heads/main'


def staged(candidate, upload=False):
    stage = Path(__file__).resolve().with_name('staging.git')
    if stage.is_symlink() or not os.access(stage / 'hooks/pre-receive', os.X_OK):
        raise ValueError('staging receiver is unavailable')
    if not re.fullmatch(r'[0-9a-f]{40}', candidate):
        raise ValueError('supply the complete candidate commit ID')
    env = {k: v for k, v in os.environ.items() if not k.startswith('GIT_')}
    env.update(GIT_ALLOW_PROTOCOL='file', GIT_NO_LAZY_FETCH='1', GIT_NO_REPLACE_OBJECTS='1')
    real_hooks = subprocess.check_output(
        ['git', '--git-dir', str(stage), 'config', '--get', 'core.hooksPath'], env=env, text=True,
    ).strip()
    if real_hooks != str(stage / 'hooks'):
        raise ValueError('staging receiving check is not enabled')
    if upload:
        subprocess.run(['git', '-C', str(REPO), 'push', '--no-follow-tags',
                        '--recurse-submodules=no', str(stage), f'{candidate}:{TARGET}'],
                       env=env, check=True)
    tip = subprocess.check_output(['git', '--git-dir', str(stage), 'rev-parse',
                                   '--verify', TARGET], env=env, text=True).strip()
    if tip != candidate:
        raise ValueError('this exact commit has not been accepted into staging')


def gate(repo, validator, candidate, destination, *, publish=False, publish_fixture=False):
    if publish and (not REPO or not ORIGIN or repo != REPO or destination != ORIGIN or publish_fixture):
        raise ValueError("production release is fixed to Agent Skills main")
    env = {k: v for k, v in os.environ.items() if not k.startswith('GIT_')}
    env.update(GIT_OPTIONAL_LOCKS='0', GIT_NO_LAZY_FETCH='1',
               GIT_NO_REPLACE_OBJECTS='1', GIT_TERMINAL_PROMPT='0')
    env['GIT_ALLOW_PROTOCOL'] = 'file' if publish_fixture else 'ssh'
    def git(*args, offline=False):
        e = dict(env, GIT_ALLOW_PROTOCOL='') if offline else env
        return subprocess.check_output(['git', '-c', 'core.fsmonitor=false',
                                        '-c', 'core.useReplaceRefs=false',
                                        '-C', str(repo), *args], env=e, text=True).strip()

    if not re.fullmatch(r'[0-9a-f]{40}', candidate):
        raise ValueError('supply the complete candidate commit ID')
    project_release = repo == REPO and destination == ORIGIN
    required_push = (str(Path(__file__).resolve().with_name('staging.git'))
                     if project_release else destination)
    if (git('remote', 'get-url', '--all', 'origin', offline=True) != destination or
            git('remote', 'get-url', '--push', '--all', 'origin', offline=True) != required_push):
        raise ValueError('unexpected origin destination; ordinary pushes must go to staging')
    if git('rev-parse', '--is-shallow-repository', offline=True) != 'false':
        raise ValueError('shallow checkout cannot establish complete history')
    for path in ('info/grafts', 'objects/info/alternates'):
        if Path(git('rev-parse', '--path-format=absolute', '--git-path', path, offline=True)).exists():
            raise ValueError('external or modified object history is not supported')
    if git('cat-file', '-t', candidate, offline=True) != 'commit':
        raise ValueError('only a commit can release to main')

    def upstream_main():
        line = git('ls-remote', '--exit-code', destination, TARGET)
        fields = line.split()
        if len(fields) != 2 or fields[1] != TARGET or not re.fullmatch(r'[0-9a-f]{40}', fields[0]):
            raise ValueError('could not pin the current remote main')
        return fields[0]

    if publish:
        staged(candidate)
    before = upstream_main()
    git('merge-base', '--is-ancestor', before, candidate, offline=True)
    subprocess.run([sys.executable, '-B', str(validator), 'push', '--read-only'],
                   input=f'{TARGET} {candidate} {TARGET} {before}\n', text=True,
                   cwd=repo, env=dict(env, GIT_ALLOW_PROTOCOL=''), check=True)
    if upstream_main() != before:
        raise ValueError('remote main changed during the scan; rerun the gate')
    if publish_fixture and not Path(destination).is_absolute():
        raise ValueError('test publication requires an absolute local path')
    if publish:
        staged(candidate)
    if (publish or publish_fixture) and candidate != before:
        # Real Git update is non-forced; a competing non-fast-forward update is rejected.
        git('push', '--porcelain', '--no-follow-tags', '--recurse-submodules=no',
            destination, f'{candidate}:{TARGET}')
        if upstream_main() != candidate:
            raise ValueError('could not verify the candidate at remote main after push')
    return before


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('commit', help='full Git commit ID, not a moving branch name')
    actions = p.add_mutually_exclusive_group()
    actions.add_argument('--publish', action='store_true', help='push this exact staged and checked commit to Agent Skills main')
    actions.add_argument('--stage', action='store_true', help='submit this exact commit to the local staging receiver')
    args = p.parse_args()
    if not REPO or not ORIGIN:
        p.error('run the separately installed pilot with a pinned checkout and origin')
    if Path(__file__).resolve().parent == REPO / '.source-privacy':
        p.error('run the separately installed pilot, not the candidate checkout copy')
    try:
        if args.stage:
            staged(args.commit, upload=True)
            print(f'PASS: {args.commit} accepted by staging; GitHub not changed.')
            return 0
        before = gate(REPO, Path(__file__).resolve().with_name('privacy.py'), args.commit, ORIGIN, publish=args.publish)
    except (ValueError, OSError, subprocess.CalledProcessError) as exc:
        print(f'BLOCKED: {exc}', file=sys.stderr)
        return 1
    if args.publish:
        action = 'already on GitHub main; no upload needed' if before == args.commit else 'GitHub main updated and verified'
    else:
        action = 'no upload performed'
    print(f'PASS: {args.commit} checked against main {before}; {action}.')
    return 0

if __name__ == '__main__':
    sys.exit(main())
