"""Exercise the pre-push protocol with synthetic Git objects and no personal key."""
import hashlib
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / ".source-privacy"))
import privacy


class PrivacyPushTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.addCleanup(os.chdir, os.getcwd())
        os.chdir(tmp.name)
        subprocess.run(["git", "init", "-q"], check=True)
        self.rules = dict(name="Workspace", email="workspace@example.invalid",
                          private_home_hashes=[], private_email_hashes=[
                              hashlib.sha256(b"old@example.invalid").hexdigest()])
        self.old = self.commit(name="Old")
        self.tip = self.commit(self.old)

    def commit(self, *parents, name="Workspace", message="ok", date="-0800"):
        tree = privacy.git("mktree", data=b"").strip().decode()
        email = "old" if name == "Old" else "workspace"
        identity = f"{name} <{email}@example.invalid> 1704067200 {date}"
        raw = f"tree {tree}\n" + "".join(f"parent {p}\n" for p in parents)
        raw += f"author {identity}\ncommitter {identity}\n\n{message}\n"
        return privacy.git("hash-object", "-t", "commit", "-w", "--stdin",
                           data=raw.encode()).strip().decode()

    def update(self, tip, base):
        return f"refs/heads/main {tip} refs/heads/main {base}"

    def test_existing_branch_and_full_audit(self):
        privacy.push_audit([self.update(self.tip, self.old)], self.rules)
        with self.assertRaisesRegex(ValueError, "anonymous"):
            privacy.audit([self.tip], self.rules)

    def test_each_destination_needs_its_own_history(self):
        for base in ["0" * 40, "a" * 40]:
            with self.assertRaisesRegex(ValueError, "anonymous"):
                privacy.push_audit([self.update(self.tip, self.old),
                                    self.update(self.tip, base)], self.rules)

    def test_new_metadata_including_merged_commits(self):
        bad = self.commit(self.old, name="Old")
        for tip in [bad, self.commit(self.tip, bad), self.commit(self.tip, date="+0000")]:
            with self.assertRaisesRegex(ValueError, "anonymous|Los_Angeles"):
                privacy.push_audit([self.update(tip, self.old)], self.rules)

    def test_published_message_still_scanned(self):
        base = self.commit(name="Old", message="old@example.invalid")
        with self.assertRaisesRegex(ValueError, "private email"):
            privacy.push_audit([self.update(self.commit(base), base)], self.rules)
