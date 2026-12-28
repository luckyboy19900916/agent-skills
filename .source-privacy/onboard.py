#!/usr/bin/env python3
"""Qualify a writing clone using the actual Git process, account and HOME."""

import argparse
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile

sys.dont_write_bytecode = True
from _hooks import managed_hooks

HOOKS = ("pre-commit", "commit-msg", "pre-push")
SOURCE_FILES = ("privacy.py", "policy.json", "commit.py")
PRIVATE_COMMIT = '!python3 "$(git rev-parse --git-common-dir)/privacy-hooks/commit.py"'


def qualify(repo: Path, install: bool) -> None:
    def git(*args, check=True):
        return subprocess.run(
            ["git", "-C", str(repo), *args],
            capture_output=True, text=True, check=check,
        )

    root = Path(git("rev-parse", "--show-toplevel").stdout.strip()).resolve()
    source = root / ".source-privacy"
    profile = json.loads((source / "profile.json").read_text())
    policy = json.loads((source / "policy.json").read_text())
    if (profile["name"], profile["email"]) != (policy["name"], policy["email"]):
        raise ValueError("policy and installation profile declare different identities")
    if not (profile["name"].endswith(" Workspace") and profile["email"] == "workspace@example.invalid"):
        raise ValueError("installation profile is not an anonymous Workspace identity")
    if policy.get("fingerprint_algorithm") == "hmac-sha256-v1":
        key = Path.home() / ".config/source-privacy/key"
        if not (key.is_file() and os.access(key, os.R_OK) and key.stat().st_size == 32):
            raise ValueError("privacy key is missing, unreadable or wrong size in this writer's HOME")

    common = Path(git("rev-parse", "--path-format=absolute", "--git-common-dir").stdout.strip()).resolve()
    expected = common / "privacy-hooks"
    wrappers = managed_hooks(root)
    configured = git("config", "--get", "core.hooksPath", check=False)
    hook_path = Path(git("rev-parse", "--path-format=absolute", "--git-path", "hooks").stdout.strip())

    if git("lfs", "version", check=False).returncode:
        raise ValueError("git lfs is unavailable in this writer environment")

    if install:
        if configured.returncode not in (0, 1):
            raise ValueError("could not read effective core.hooksPath")
        if (hook_path.is_symlink() or expected.is_symlink() or
                any((expected / x).is_symlink() for x in (*HOOKS, *SOURCE_FILES))):
            raise ValueError("will not install into a symbolic-link hook directory")
        if configured.returncode == 0 and hook_path != expected:
            raise ValueError("will not overwrite an existing non-managed hooksPath")
        if configured.returncode == 1 and hook_path.is_dir() and any(
            p.is_file() and not p.name.endswith(".sample") for p in hook_path.iterdir()
        ):
            raise ValueError("will not shadow existing repository hooks")
        for name, data in wrappers.items():
            prior = expected / name
            if prior.exists() and (not prior.is_file() or prior.read_bytes() != data.encode()):
                raise ValueError(f"will not overwrite an unrecognized managed-location hook: {name}")
        from install import install_managed

        install_managed(root)
        configured = git("config", "--get", "core.hooksPath", check=False)
        hook_path = Path(git("rev-parse", "--path-format=absolute", "--git-path", "hooks").stdout.strip())

    if configured.returncode != 0 or hook_path != expected or hook_path.is_symlink():
        raise ValueError("effective hooksPath is not the managed Git common directory")
    if any(not (hook_path / h).is_file() or (hook_path / h).is_symlink()
           or not os.access(hook_path / h, os.X_OK) for h in HOOKS):
        raise ValueError("missing or non-executable managed hooks")
    if any((hook_path / f).is_symlink() or (source / f).read_bytes() != (hook_path / f).read_bytes()
           for f in SOURCE_FILES):
        raise ValueError("installed privacy validator, policy or wrapper differs from repository source")
    for key, expected_value in (("user.name", profile["name"]), ("user.email", profile["email"]),
                                ("user.useConfigOnly", "true"), ("alias.private-commit", PRIVATE_COMMIT)):
        if git("config", "--get", key).stdout.strip() != expected_value:
            raise ValueError(f"effective writer configuration does not match: {key}")

    if any((hook_path / name).read_bytes() != data.encode() for name, data in wrappers.items()):
        raise ValueError("an installed hook differs from its canonical wrapper; not executing it")

    with tempfile.TemporaryDirectory(prefix="source-privacy-probe-") as d:
        message = Path(d) / "commit-message"
        message.write_text("Verify repository privacy onboarding\n")
        if git("hook", "run", "commit-msg", "--", str(message), check=False).returncode:
            raise ValueError("commit-msg rejected the compliant probe")
        message.write_text("-----BEGIN " + "OPENSSH PRIVATE KEY-----\n")
        result = git("hook", "run", "commit-msg", "--", str(message), check=False)
        if not result.returncode or "credential-shaped sensitive content detected" not in result.stderr:
            raise ValueError("commit-msg did not reject the synthetic credential for the expected reason")

    print(f"PASS: managed hooks and writer configuration verified at {hook_path}")


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("repo", type=Path, nargs="?", default=Path.cwd())
    parser.add_argument("--install", action="store_true", help="install before checking; refuse to shadow unknown hooks")
    args = parser.parse_args(argv)
    try:
        qualify(args.repo.resolve(), args.install)
    except (OSError, KeyError, ValueError, subprocess.CalledProcessError) as exc:
        if isinstance(exc, subprocess.CalledProcessError):
            exc = ValueError("a required Git or installer operation failed")
        print(f"BLOCKED: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
