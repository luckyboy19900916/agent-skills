"""Exercise the source privacy CLI with isolated synthetic Git repositories."""
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

SCRIPT = Path(__file__).resolve().parents[1] / '.source-privacy' / 'privacy.py'
NAME = 'Test Workspace'
EMAIL = 'workspace@example.invalid'
STAMP = '1704067200 -0800'


class SourcePrivacyReadOnlyTests(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        fixture = Path(temporary.name)
        self.repo = fixture / 'repo'
        self.repo.mkdir()
        home = fixture / 'home'
        key = home / '.config' / 'source-privacy' / 'key'
        key.parent.mkdir(parents=True)
        key.write_bytes(bytes(range(32)))
        source = fixture / 'checker'
        source.mkdir()
        self.script = source / 'privacy.py'
        self.script.write_bytes(SCRIPT.read_bytes())
        (source / 'policy.json').write_text(json.dumps({
            'name': NAME,
            'email': EMAIL,
            'fingerprint_algorithm': 'hmac-sha256-v1',
            'private_email_hashes': [],
            'private_home_hashes': [],
        }), encoding='utf-8')
        self.env = {name: value for name, value in os.environ.items() if not name.startswith('GIT_')}
        self.env.update(
            HOME=str(home), XDG_CONFIG_HOME=str(home / '.config'), GIT_CONFIG_NOSYSTEM='1',
            GIT_CONFIG_GLOBAL=os.devnull, GIT_AUTHOR_NAME=NAME, GIT_COMMITTER_NAME=NAME,
            GIT_AUTHOR_EMAIL=EMAIL, GIT_COMMITTER_EMAIL=EMAIL,
            GIT_AUTHOR_DATE=STAMP, GIT_COMMITTER_DATE=STAMP,
        )
        self.git('init', '-q')
        self.git('config', 'core.hooksPath', os.devnull)
        self.git('config', 'commit.gpgSign', 'false')
        self.proof = self.repo / '.git' / 'privacy-audit-proof.json'
        self.commit(b'an ordinary file\n')

    def git(self, *args):
        return subprocess.check_output(
            ['git', *args], cwd=self.repo, env=self.env, stderr=subprocess.PIPE, timeout=15,
        ).decode().strip()

    def commit(self, data):
        (self.repo / 'sample.txt').write_bytes(data)
        self.git('add', 'sample.txt')
        self.git('commit', '-qm', 'synthetic fixture')

    def check(self, *args, tip=None):
        payload = ''
        if args[0] == 'push':
            tip = tip or self.git('rev-parse', 'HEAD')
            payload = f'HEAD {tip} refs/heads/synthetic {"0" * len(tip)}\n'
        return subprocess.run(
            [sys.executable, str(self.script), *args], cwd=self.repo, env=self.env,
            input=payload, text=True, capture_output=True, timeout=15,
        )

    def snapshot(self):
        return {
            path.relative_to(self.repo): (path.stat().st_mtime_ns, hashlib.sha256(path.read_bytes()).hexdigest())
            for path in self.repo.rglob('*') if path.is_file()
        }

    def test_clean_push_and_audit_are_read_only(self):
        before = self.snapshot()
        for args in [('push', '--read-only'), ('audit', '--read-only', 'HEAD')]:
            with self.subTest(args=args):
                result = self.check(*args)
                self.assertEqual(result.returncode, 0, result.stderr)
                self.assertIn('Privacy audit passed:', result.stdout)
                self.assertEqual(self.snapshot(), before)
        self.assertFalse(self.proof.exists())

    def test_read_only_still_blocks_sensitive_outgoing_blob(self):
        self.commit(b'-----BEGIN ' + b'OPENSSH PRIVATE KEY-----\n')
        before = self.snapshot()
        result = self.check('push', '--read-only')
        self.assertEqual(result.returncode, 1, result.stdout)
        self.assertIn('credential-shaped sensitive content detected', result.stderr)
        self.assertEqual(self.snapshot(), before)

    def test_legacy_push_and_audit_still_pass(self):
        for args in [('push',), ('audit', 'HEAD')]:
            with self.subTest(args=args):
                result = self.check(*args)
                self.assertEqual(result.returncode, 0, result.stderr)

    def test_bad_read_only_option_fails_closed(self):
        before = self.snapshot()
        result = self.check('push', '--readonly')
        self.assertEqual(result.returncode, 1, result.stdout)
        self.assertIn('push accepts only the --read-only option', result.stderr)
        self.assertEqual(self.snapshot(), before)


if __name__ == '__main__':
    unittest.main()
