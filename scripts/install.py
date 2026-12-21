#!/usr/bin/env python3
"""Install or verify this repository's Codex skills and agent templates."""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import shutil
import subprocess
import sys
import tempfile
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

try:
    import tomllib
except ModuleNotFoundError:  # Python 3.9-3.10
    from _vendor import tomli as tomllib


ROOT = Path(__file__).resolve().parents[1]
SKILLS = (
    "task-orchestrator",
    "falsifiable-design-loop",
    "design-translator",
    "on-contradiction",
    "on-practice",
    "decision-flow",
    "capability-delivery",
    "ui-draft-pipeline",
    "reference-video-to-threejs",
    "screen-motion-qa",
    "app-design-pipeline",
    "game-release-playtest",
    "sprite-animation-pipeline",
    "tripo-3d-web-pipeline",
    "game-art-2d-pipeline",
    "game-audio-soundscape",
    "game-feel-juice-opt",
    "game-mechanics-balance-opt",
    "web-game-perf-mobile-opt",
    "atmospheric-micro-experience",
    "interactive-picture-book",
    "devin-test-machine",
    "concept-to-print",
    "product-loop",
)
INSTALLER_VERSION = 21
VALIDATOR_VERSION = 21  # must match validate_repository.py


def digest(path: Path) -> str:
    value = hashlib.sha256()
    if path.is_file():
        value.update(path.read_bytes())
        return value.hexdigest()
    for item in sorted(p for p in path.rglob("*") if p.is_file() and "__pycache__" not in p.parts and p.suffix != ".pyc"):
        value.update(item.relative_to(path).as_posix().encode())
        value.update(b"\0")
        value.update(item.read_bytes())
    return value.hexdigest()


def revision(root: Path) -> str:
    return subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=root, text=True).strip()


def source_tree_state(root: Path) -> str:
    output = subprocess.check_output(
        ["git", "status", "--porcelain", "--untracked-files=all"], cwd=root, text=True
    )
    return "dirty" if output.strip() else "clean"


def atomic_tree(source: Path, target: Path) -> None:
    target.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix=f".{target.name}-", dir=target.parent) as temp:
        staged = Path(temp) / target.name
        shutil.copytree(source, staged, ignore=shutil.ignore_patterns("__pycache__", "*.pyc"))
        backup = target.parent / f".{target.name}.previous"
        if backup.exists():
            shutil.rmtree(backup)
        if target.exists() or target.is_symlink():
            os.replace(target, backup)
        os.replace(staged, target)
        if backup.exists():
            shutil.rmtree(backup)


def atomic_file(source: Path, target: Path) -> None:
    target.parent.mkdir(parents=True, exist_ok=True)
    fd, temp_name = tempfile.mkstemp(prefix=f".{target.name}-", dir=target.parent)
    os.close(fd)
    temp = Path(temp_name)
    try:
        shutil.copy2(source, temp)
        os.replace(temp, target)
    finally:
        temp.unlink(missing_ok=True)


def manifest_path(home: Path) -> Path:
    return home / "skill-installations" / "codex-skills.json"


def read_manifest(home: Path) -> dict[str, Any]:
    path = manifest_path(home)
    return json.loads(path.read_text(encoding="utf-8")) if path.exists() else {}


def source_inventory(root: Path) -> tuple[dict[str, str], dict[str, str]]:
    skills = {name: digest(root / "skills" / name) for name in SKILLS}
    agents = {path.name: digest(path) for path in sorted((root / "agents").glob("*.toml"))}
    return skills, agents


def backup_root(home: Path) -> Path:
    return home / "skill-installations" / "backups"


def assert_managed_files_match(home: Path, manifest: dict[str, Any]) -> None:
    problems = []
    for name, expected in (manifest.get("skills") or {}).items():
        target = home / "skills" / name
        if target.exists() and digest(target) != expected:
            problems.append(f"modified managed skill: {name}")
    for name, expected in (manifest.get("agents") or {}).items():
        target = home / "agents" / name
        if target.exists() and digest(target) != expected:
            problems.append(f"modified managed agent: {name}")
    if problems:
        raise ValueError("; ".join(problems))


def uninstall(home: Path) -> None:
    manifest = read_manifest(home)
    if not manifest:
        raise ValueError(f"missing install manifest: {manifest_path(home)}")
    if manifest.get("status") == "uninstalled":
        raise ValueError("managed router package is already uninstalled")
    assert_managed_files_match(home, manifest)
    stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    destination = backup_root(home) / stamp
    (destination / "skills").mkdir(parents=True)
    (destination / "agents").mkdir()
    for name in (manifest.get("skills") or {}):
        target = home / "skills" / name
        if target.exists():
            shutil.copytree(target, destination / "skills" / name)
            shutil.rmtree(target)
    for name in (manifest.get("agents") or {}):
        target = home / "agents" / name
        if target.exists():
            shutil.copy2(target, destination / "agents" / name)
            target.unlink()
    (destination / "manifest.json").write_text(json.dumps(manifest, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    state = dict(manifest)
    state.update({"status": "uninstalled", "uninstalled_at": datetime.now(timezone.utc).isoformat(),
                  "backup_path": str(destination)})
    manifest_path(home).write_text(json.dumps(state, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(f"uninstalled {len(manifest.get('skills') or {})} skills and {len(manifest.get('agents') or {})} agents; backup={destination}")


def check_uninstalled(home: Path) -> None:
    manifest = read_manifest(home)
    if manifest.get("status") != "uninstalled":
        raise ValueError("install manifest is not marked uninstalled")
    present = []
    for name in (manifest.get("skills") or {}):
        if (home / "skills" / name).exists():
            present.append(f"skill:{name}")
    for name in (manifest.get("agents") or {}):
        if (home / "agents" / name).exists():
            present.append(f"agent:{name}")
    backup = Path(manifest.get("backup_path") or "")
    if present or not (backup / "manifest.json").exists():
        raise ValueError(f"uninstall verification failed: present={present} backup={backup}")
    print(f"verified managed package is uninstalled; backup={backup}")


def restore(home: Path, backup: Path | None = None) -> None:
    state = read_manifest(home)
    source = (backup or Path(state.get("backup_path") or "")).expanduser().resolve()
    if not (source / "manifest.json").exists():
        raise ValueError(f"invalid backup: {source}")
    if state.get("status") == "installed":
        assert_managed_files_match(home, state)
        for name in (state.get("skills") or {}):
            target = home / "skills" / name
            if target.exists():
                shutil.rmtree(target)
        for name in (state.get("agents") or {}):
            (home / "agents" / name).unlink(missing_ok=True)
    original = json.loads((source / "manifest.json").read_text(encoding="utf-8"))
    for name in (original.get("skills") or {}):
        atomic_tree(source / "skills" / name, home / "skills" / name)
    for name in (original.get("agents") or {}):
        atomic_file(source / "agents" / name, home / "agents" / name)
    original.update({"status": "installed", "restored_at": datetime.now(timezone.utc).isoformat(),
                     "restored_from": str(source)})
    manifest_path(home).write_text(json.dumps(original, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(f"restored {len(original.get('skills') or {})} skills and {len(original.get('agents') or {})} agents")


def assert_max_depth(home: Path) -> None:
    config = home / "config.toml"
    if not config.exists():
        return
    with config.open("rb") as handle:
        data = tomllib.load(handle)
    if (data.get("agents") or {}).get("max_depth") != 1:
        raise ValueError(f"{config}: [agents] max_depth must equal 1")


def install(root: Path, home: Path, adopt_existing: bool = False) -> None:
    previous = read_manifest(home)
    skills, agents = source_inventory(root)
    assert_max_depth(home)
    if previous.get("status") == "installed":
        assert_managed_files_match(home, previous)
    previous_skills = set((previous.get("skills") or {}).keys())
    previous_agents = set((previous.get("agents") or {}).keys())
    unmanaged_skills = [name for name in skills if name not in previous_skills and (home / "skills" / name).exists()]
    unmanaged_agents = [name for name in agents if name not in previous_agents and (home / "agents" / name).exists()]
    conflicts = [str(home / "skills" / name) for name in unmanaged_skills]
    conflicts += [str(home / "agents" / name) for name in unmanaged_agents]
    if conflicts and not adopt_existing:
        raise ValueError("refusing to overwrite unmanaged targets: " + ", ".join(conflicts))
    if conflicts:
        stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
        adopted = backup_root(home) / f"adopted-{stamp}"
        for name in unmanaged_skills:
            destination = adopted / "skills" / name
            destination.parent.mkdir(parents=True, exist_ok=True)
            shutil.copytree(home / "skills" / name, destination)
        for name in unmanaged_agents:
            destination = adopted / "agents" / name
            destination.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(home / "agents" / name, destination)
    for name in previous_skills - set(skills):
        target = home / "skills" / name
        if target.exists():
            shutil.rmtree(target)
    for name in SKILLS:
        atomic_tree(root / "skills" / name, home / "skills" / name)
    for name in previous_agents - set(agents):
        (home / "agents" / name).unlink(missing_ok=True)
    for name in agents:
        atomic_file(root / "agents" / name, home / "agents" / name)
    payload = {
        "schema_version": 1,
        "installer_version": INSTALLER_VERSION,
        "validator_version": VALIDATOR_VERSION,
        "python_version": ".".join(map(str, sys.version_info[:3])),
        "status": "installed",
        "repository": subprocess.check_output(["git", "remote", "get-url", "origin"], cwd=root, text=True).strip(),
        "commit": revision(root),
        "source_tree_state": source_tree_state(root),
        "installed_at": datetime.now(timezone.utc).isoformat(),
        "skills": skills,
        "agents": agents,
    }
    destination = manifest_path(home)
    destination.parent.mkdir(parents=True, exist_ok=True)
    fd, temp_name = tempfile.mkstemp(prefix=".codex-skills-", dir=destination.parent)
    os.close(fd)
    temp = Path(temp_name)
    temp.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    os.replace(temp, destination)
    print(
        f"installed {len(skills)} skills and {len(agents)} agents from "
        f"{payload['commit']} ({payload['source_tree_state']})"
    )


def check(root: Path, home: Path) -> None:
    manifest = read_manifest(home)
    if not manifest:
        raise ValueError(f"missing install manifest: {manifest_path(home)}")
    skills, agents = source_inventory(root)
    problems: list[str] = []
    if manifest.get("commit") != revision(root):
        problems.append("installed commit does not match repository HEAD")
    if manifest.get("skills") != skills or manifest.get("agents") != agents:
        problems.append("manifest inventory does not match repository")
    for name, expected in skills.items():
        target = home / "skills" / name
        if not target.exists() or digest(target) != expected:
            problems.append(f"skill mismatch: {name}")
    for name, expected in agents.items():
        target = home / "agents" / name
        if not target.exists() or digest(target) != expected:
            problems.append(f"agent mismatch: {name}")
    assert_max_depth(home)
    if problems:
        raise ValueError("; ".join(problems))
    print(f"verified {len(skills)} skills and {len(agents)} agents at {manifest['commit']}")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    parser.add_argument("--uninstall", action="store_true")
    parser.add_argument("--check-uninstalled", action="store_true")
    parser.add_argument("--restore", action="store_true")
    parser.add_argument("--backup", type=Path)
    parser.add_argument("--adopt-existing", action="store_true")
    parser.add_argument("--codex-home", type=Path, default=Path(os.environ.get("CODEX_HOME", Path.home() / ".codex")))
    parser.add_argument("--source", type=Path, default=ROOT)
    args = parser.parse_args()
    selected = sum((args.check, args.uninstall, args.check_uninstalled, args.restore))
    if selected > 1:
        parser.error("choose only one action")
    home = args.codex_home.expanduser().resolve()
    if args.uninstall:
        uninstall(home)
    elif args.check_uninstalled:
        check_uninstalled(home)
    elif args.restore:
        restore(home, args.backup)
    elif args.check:
        check(args.source.resolve(), home)
    else:
        install(args.source.resolve(), home, args.adopt_existing)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
