"""Real Git receive-pack integration tests; no network or real credentials."""
from pathlib import Path
import shlex
import subprocess
import sys
import unittest
from test_source_privacy_readonly import SourcePrivacyReadOnlyTests as Fixture

SCRIPT = Path(__file__).resolve().parents[1] / ".source-privacy" / "receive_gate.py"


class ReceiveGateTests(unittest.TestCase):
    def test_plain_push_cannot_deliver_rejected_object(self):
        fx = Fixture()
        self.addCleanup(fx.doCleanups)
        fx.setUp()
        remote = fx.repo.parent / "receive.git"
        subprocess.run(["git", "init", "--bare", "-q", str(remote)], check=True, env=fx.env)
        fx.git("remote", "add", "origin", str(remote))
        fx.git("push", "origin", "HEAD:refs/heads/main")
        program = remote / "hooks/pre-receive"
        launch = shlex.join([sys.executable, "-B", str(SCRIPT), str(fx.script)])
        program.write_text("#!/bin/sh\nexec " + launch + '\n')
        program.chmod(0o700)

        fx.commit(b"ordinary test change\n")
        allowed = fx.git("rev-parse", "HEAD")
        fx.git("push", "origin", "HEAD:refs/heads/main")
        fx.commit(b"-----BEGIN " + b"OPENSSH PRIVATE KEY-----\n")
        denied = fx.git("rev-parse", "HEAD")
        with self.assertRaises(subprocess.CalledProcessError) as err:
            fx.git("push", "origin", "HEAD:refs/heads/main")
        self.assertIn(b"credential-shaped sensitive content detected", err.exception.stderr)
        self.assertEqual(fx.git("ls-remote", "origin", "refs/heads/main").split()[0], allowed)
        self.assertNotEqual(subprocess.run(["git", "--git-dir", str(remote), "cat-file", "-e", denied],
                                           capture_output=True).returncode, 0)
        self.assertFalse((remote / "privacy-audit-proof.json").exists())
        with self.assertRaises(subprocess.CalledProcessError):
            fx.git("push", "origin", "HEAD:refs/heads/other")
