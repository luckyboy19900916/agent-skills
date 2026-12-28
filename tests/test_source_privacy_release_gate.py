"""Release pilot acceptance via real Git transfers into a disposable bare remote."""
import importlib.util
import os
from pathlib import Path
import subprocess
import tempfile
import unittest
from unittest.mock import patch

source = Path(__file__).resolve().parents[1] / '.source-privacy' / 'release_gate.py'
spec = importlib.util.spec_from_file_location("release_gate", source)
release_gate = importlib.util.module_from_spec(spec)
spec.loader.exec_module(release_gate)
from test_source_privacy_readonly import SourcePrivacyReadOnlyTests as ReadonlyFixture


class ReleasePilotTests(unittest.TestCase):
    def test_real_fixture_accepts_clean_and_blocks_rejected_upload(self):
        fx = ReadonlyFixture()
        self.addCleanup(fx.doCleanups)
        fx.setUp()
        store = fx.repo.parent / 'bare.git'
        subprocess.run(['git', 'init', '--bare', '-q', str(store)], check=True, env=fx.env)
        fx.git('remote', 'add', 'origin', str(store))
        fx.git('push', 'origin', 'HEAD:refs/heads/main')
        old = fx.git('rev-parse', 'HEAD')
        fx.commit(b'updated ordinary fixture\n')
        ok = fx.git('rev-parse', 'HEAD')
        with patch.dict(os.environ, {'HOME': fx.env['HOME'], 'XDG_CONFIG_HOME': fx.env['XDG_CONFIG_HOME']}):
            self.assertEqual(release_gate.gate(fx.repo, fx.script, ok, str(store), publish_fixture=True), old)
            self.assertEqual(fx.git('ls-remote', 'origin', 'refs/heads/main').split()[0], ok)
            fx.commit(b'-----BEGIN ' + b'OPENSSH PRIVATE KEY-----\n')
            bad = fx.git('rev-parse', 'HEAD')
            with self.assertRaises(subprocess.CalledProcessError):
                release_gate.gate(fx.repo, fx.script, bad, str(store), publish_fixture=True)
            self.assertEqual(fx.git('ls-remote', 'origin', 'refs/heads/main').split()[0], ok)
            self.assertNotEqual(subprocess.run(['git', '--git-dir', str(store), 'cat-file',
                                                '-e', bad], capture_output=True).returncode, 0)
            with self.assertRaises(ValueError):
                release_gate.gate(fx.repo, fx.script, 'HEAD', str(store), publish_fixture=True)
        self.assertFalse(fx.proof.exists())
