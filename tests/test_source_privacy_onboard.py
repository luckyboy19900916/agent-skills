from pathlib import Path
import os
import shutil
import subprocess
import sys
import tempfile
import unittest

SOURCE = Path(__file__).resolve().parents[1] / ".source-privacy"


@unittest.skipUnless(shutil.which("git") and shutil.which("git-lfs"), "Git and Git LFS required")
class OnboardTests(unittest.TestCase):
    def setUp(self):
        self.scope = tempfile.TemporaryDirectory()
        self.addCleanup(self.scope.cleanup)
        self.root = Path(self.scope.name)
        self.repo = self.root / "repo"
        self.repo.mkdir()
        self.home = self.root / "home"
        key = self.home / ".config/source-privacy/key"
        key.parent.mkdir(parents=True)
        key.write_bytes(b"x" * 32)  # synthetic fixture key, never a fleet credential
        self.env = dict(os.environ, HOME=str(self.home), GIT_CONFIG_NOSYSTEM="1",
                        GIT_CONFIG_GLOBAL=os.devnull, PYTHONDONTWRITEBYTECODE="1")
        self.assertEqual(self.git("init", "-q").returncode, 0)
        shutil.copytree(SOURCE, self.repo / ".source-privacy")

    def run_cmd(self, *args):
        return subprocess.run(args, cwd=self.repo, env=self.env, text=True, capture_output=True)

    def git(self, *args):
        return self.run_cmd("git", *args)

    def gate(self, *args):
        return self.run_cmd(sys.executable, "-B", ".source-privacy/onboard.py", *args)

    def test_new_repo_and_noop_hooks(self):
        initial = self.gate("--install")
        self.assertEqual(initial.returncode, 0, initial.stderr)
        self.assertEqual(self.gate().returncode, 0)
        self.assertNotEqual(self.git("rev-parse", "--verify", "HEAD").returncode, 0)
        hooks = self.repo / ".git/privacy-hooks"
        for name in ("pre-push", "pre-commit"):
            file = hooks / name
            original = file.read_bytes()
            file.write_bytes(b"#!/bin/sh\nexit 0\n")
            try:
                failed = self.gate()
                self.assertNotEqual(failed.returncode, 0)
                self.assertIn("canonical wrapper", failed.stderr)
                self.assertNotEqual(self.gate("--install").returncode, 0)
            finally:
                file.write_bytes(original)
        self.assertEqual(self.gate().returncode, 0)

    def test_refuses_unknown_path(self):
        self.assertEqual(self.git("config", "core.hooksPath", str(self.root / "custom")).returncode, 0)
        result = self.gate("--install")
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("non-managed hooksPath", result.stderr)
        self.assertFalse((self.repo / ".git/privacy-hooks").exists())
        self.assertNotEqual(self.run_cmd(sys.executable, "-B", ".source-privacy/install.py").returncode, 0)
        self.assertFalse((self.repo / ".git/privacy-hooks").exists())

    def test_refuses_missing_key_before_writes(self):
        (self.home / ".config/source-privacy/key").unlink()
        result = self.gate("--install")
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("missing, unreadable or wrong size", result.stderr)
        self.assertFalse((self.repo / ".git/privacy-hooks").exists())
