#!/usr/bin/env python3
"""Install or verify this repository's Codex and custom-directory agent skills."""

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
from typing import Any, Sequence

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
    "game-polish-pipeline",
    "app-polish-pipeline",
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
PACKAGES: dict[str, tuple[str, ...]] = {
    "core": ("design-translator", "on-contradiction", "on-practice"),
    "game": (
        "game-polish-pipeline",
        "game-mechanics-balance-opt",
        "game-feel-juice-opt",
        "web-game-perf-mobile-opt",
        "game-release-playtest",
    ),
    "art-2d": ("game-art-2d-pipeline", "sprite-animation-pipeline"),
    "art-3d": ("tripo-3d-web-pipeline",),
    "game-audio": ("game-audio-soundscape",),
    "app": ("app-polish-pipeline",),
    "ui": ("ui-draft-pipeline", "app-design-pipeline"),
    "visual-qa": ("screen-motion-qa",),
    "hardware": ("concept-to-print",),
    "ambient": ("atmospheric-micro-experience", "screen-motion-qa"),
    "storybook": ("interactive-picture-book",),
    "reconstruction": ("reference-video-to-threejs",),
    "collab": ("task-orchestrator", "decision-flow"),
    "delivery": ("capability-delivery",),
    "planning": ("product-loop",),
    "validation": ("falsifiable-design-loop",),
    "remote-test": ("devin-test-machine",),
}
PROFILES: dict[str, tuple[str, ...]] = {
    "all": (
        "core", "game", "art-2d", "art-3d", "game-audio",
        "app", "ui", "visual-qa", "hardware", "ambient", "storybook",
        "reconstruction", "collab", "delivery", "planning", "validation", "remote-test",
    ),
    "core": ("core",),
    "game": ("core", "game"),
    "game-2d": ("core", "game", "art-2d"),
    "game-3d": ("core", "game", "art-3d"),
    "game-full": ("core", "game", "art-2d", "art-3d", "game-audio"),
    "app": ("core", "app", "ui", "visual-qa"),
    "hardware": ("core", "hardware"),
    "ambient": ("core", "ambient"),
    "storybook": ("core", "storybook"),
    "reconstruction": ("core", "reconstruction"),
}
INSTALLER_VERSION = 22
VALIDATOR_VERSION = 22  # must match validate_repository.py


def resolve_skills(profile: str = "all", extra_packages: Sequence[str] = ()) -> list[str]:
    if profile not in PROFILES:
        raise ValueError(f"unknown profile: {profile!r}; available: {', '.join(PROFILES)}")
    unknown = [pkg for pkg in extra_packages if pkg not in PACKAGES]
    if unknown:
        raise ValueError(f"unknown package(s): {', '.join(unknown)}; available: {', '.join(PACKAGES)}")
    selected: set[str] = set()
    for pkg in (*PROFILES[profile], *extra_packages):
        selected.update(PACKAGES[pkg])
    return [name for name in SKILLS if name in selected]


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


def _layout(home: Path, target_dir: Path | None) -> tuple[Path, Path | None, Path, Path, bool]:
    if target_dir is None:
        return (
            home / "skills",
            home / "agents",
            home / "skill-installations" / "codex-skills.json",
            home / "skill-installations" / "backups",
            True,
        )
    resolved = target_dir.expanduser().resolve()
    return (
        resolved,
        None,
        resolved / ".agent-skills-manifest.json",
        resolved / ".agent-skills-backups",
        False,
    )


def manifest_path(home: Path, target_dir: Path | None = None) -> Path:
    return _layout(home, target_dir)[2]


def read_manifest(home: Path, target_dir: Path | None = None) -> dict[str, Any]:
    path = manifest_path(home, target_dir)
    return json.loads(path.read_text(encoding="utf-8")) if path.exists() else {}


def source_inventory(
    root: Path,
    selected_skills: Sequence[str] | None = None,
    include_agents: bool = True,
) -> tuple[dict[str, str], dict[str, str]]:
    names = list(SKILLS) if selected_skills is None else list(selected_skills)
    skills = {name: digest(root / "skills" / name) for name in names}
    agents = (
        {path.name: digest(path) for path in sorted((root / "agents").glob("*.toml"))}
        if include_agents
        else {}
    )
    return skills, agents


def backup_root(home: Path, target_dir: Path | None = None) -> Path:
    return _layout(home, target_dir)[3]


def assert_managed_files_match(home: Path, manifest: dict[str, Any], target_dir: Path | None = None) -> None:
    skills_dir, agents_dir, _, _, _ = _layout(home, target_dir)
    problems = []
    for name, expected in (manifest.get("skills") or {}).items():
        target = skills_dir / name
        if target.exists() and digest(target) != expected:
            problems.append(f"modified managed skill: {name}")
    if agents_dir is not None:
        for name, expected in (manifest.get("agents") or {}).items():
            target = agents_dir / name
            if target.exists() and digest(target) != expected:
                problems.append(f"modified managed agent: {name}")
    if problems:
        raise ValueError("; ".join(problems))


def uninstall(home: Path, target_dir: Path | None = None) -> None:
    skills_dir, agents_dir, m_path, b_root, _ = _layout(home, target_dir)
    manifest = read_manifest(home, target_dir)
    if not manifest:
        raise ValueError(f"missing install manifest: {m_path}")
    if manifest.get("status") == "uninstalled":
        raise ValueError("managed router package is already uninstalled")
    assert_managed_files_match(home, manifest, target_dir)
    stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    destination = b_root / stamp
    (destination / "skills").mkdir(parents=True)
    (destination / "agents").mkdir()
    for name in (manifest.get("skills") or {}):
        target = skills_dir / name
        if target.exists():
            shutil.copytree(target, destination / "skills" / name)
            shutil.rmtree(target)
    if agents_dir is not None:
        for name in (manifest.get("agents") or {}):
            target = agents_dir / name
            if target.exists():
                shutil.copy2(target, destination / "agents" / name)
                target.unlink()
    (destination / "manifest.json").write_text(json.dumps(manifest, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    state = dict(manifest)
    state.update({"status": "uninstalled", "uninstalled_at": datetime.now(timezone.utc).isoformat(),
                  "backup_path": str(destination)})
    m_path.write_text(json.dumps(state, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(f"uninstalled {len(manifest.get('skills') or {})} skills and {len(manifest.get('agents') or {})} agents; backup={destination}")


def check_uninstalled(home: Path, target_dir: Path | None = None) -> None:
    skills_dir, agents_dir, _, _, _ = _layout(home, target_dir)
    manifest = read_manifest(home, target_dir)
    if manifest.get("status") != "uninstalled":
        raise ValueError("install manifest is not marked uninstalled")
    present = []
    for name in (manifest.get("skills") or {}):
        if (skills_dir / name).exists():
            present.append(f"skill:{name}")
    if agents_dir is not None:
        for name in (manifest.get("agents") or {}):
            if (agents_dir / name).exists():
                present.append(f"agent:{name}")
    backup = Path(manifest.get("backup_path") or "")
    if present or not (backup / "manifest.json").exists():
        raise ValueError(f"uninstall verification failed: present={present} backup={backup}")
    print(f"verified managed package is uninstalled; backup={backup}")


def restore(home: Path, backup: Path | None = None, target_dir: Path | None = None) -> None:
    skills_dir, agents_dir, m_path, _, _ = _layout(home, target_dir)
    state = read_manifest(home, target_dir)
    source = (backup or Path(state.get("backup_path") or "")).expanduser().resolve()
    if not (source / "manifest.json").exists():
        raise ValueError(f"invalid backup: {source}")
    if state.get("status") == "installed":
        assert_managed_files_match(home, state, target_dir)
        for name in (state.get("skills") or {}):
            target = skills_dir / name
            if target.exists():
                shutil.rmtree(target)
        if agents_dir is not None:
            for name in (state.get("agents") or {}):
                (agents_dir / name).unlink(missing_ok=True)
    original = json.loads((source / "manifest.json").read_text(encoding="utf-8"))
    for name in (original.get("skills") or {}):
        atomic_tree(source / "skills" / name, skills_dir / name)
    if agents_dir is not None:
        for name in (original.get("agents") or {}):
            atomic_file(source / "agents" / name, agents_dir / name)
    original.update({"status": "installed", "restored_at": datetime.now(timezone.utc).isoformat(),
                     "restored_from": str(source)})
    m_path.write_text(json.dumps(original, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(f"restored {len(original.get('skills') or {})} skills and {len(original.get('agents') or {})} agents")


def assert_max_depth(home: Path) -> None:
    config = home / "config.toml"
    if not config.exists():
        return
    with config.open("rb") as handle:
        data = tomllib.load(handle)
    if (data.get("agents") or {}).get("max_depth") != 1:
        raise ValueError(f"{config}: [agents] max_depth must equal 1")


def install(
    root: Path,
    home: Path,
    adopt_existing: bool = False,
    profile: str = "all",
    extra_packages: Sequence[str] = (),
    target_dir: Path | None = None,
) -> None:
    skills_dir, agents_dir, m_path, b_root, check_depth = _layout(home, target_dir)
    selected_skills = resolve_skills(profile, extra_packages)
    previous = read_manifest(home, target_dir)
    skills, agents = source_inventory(root, selected_skills, include_agents=agents_dir is not None)
    if check_depth:
        assert_max_depth(home)
    if previous.get("status") == "installed":
        assert_managed_files_match(home, previous, target_dir)
    previous_skills = set((previous.get("skills") or {}).keys())
    previous_agents = set((previous.get("agents") or {}).keys())
    unmanaged_skills = [name for name in skills if name not in previous_skills and (skills_dir / name).exists()]
    unmanaged_agents = (
        [name for name in agents if name not in previous_agents and (agents_dir / name).exists()]
        if agents_dir is not None
        else []
    )
    conflicts = [str(skills_dir / name) for name in unmanaged_skills]
    if agents_dir is not None:
        conflicts += [str(agents_dir / name) for name in unmanaged_agents]
    if conflicts and not adopt_existing:
        raise ValueError("refusing to overwrite unmanaged targets: " + ", ".join(conflicts))
    if conflicts:
        stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
        adopted = b_root / f"adopted-{stamp}"
        for name in unmanaged_skills:
            destination = adopted / "skills" / name
            destination.parent.mkdir(parents=True, exist_ok=True)
            shutil.copytree(skills_dir / name, destination)
        if agents_dir is not None:
            for name in unmanaged_agents:
                destination = adopted / "agents" / name
                destination.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(agents_dir / name, destination)
    for name in previous_skills - set(skills):
        target = skills_dir / name
        if target.exists():
            shutil.rmtree(target)
    for name in selected_skills:
        atomic_tree(root / "skills" / name, skills_dir / name)
    if agents_dir is not None:
        for name in previous_agents - set(agents):
            (agents_dir / name).unlink(missing_ok=True)
        for name in agents:
            atomic_file(root / "agents" / name, agents_dir / name)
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
        "profile": profile,
        "with_packages": list(extra_packages),
        "skills": skills,
        "agents": agents,
    }
    m_path.parent.mkdir(parents=True, exist_ok=True)
    fd, temp_name = tempfile.mkstemp(prefix=".agent-skills-manifest-", dir=m_path.parent)
    os.close(fd)
    temp = Path(temp_name)
    temp.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    os.replace(temp, m_path)
    extra_desc = f" +with={','.join(extra_packages)}" if extra_packages else ""
    print(
        f"installed {len(skills)} skills and {len(agents)} agents "
        f"(profile={profile}{extra_desc}) from {payload['commit']} ({payload['source_tree_state']})"
    )


def check(
    root: Path,
    home: Path,
    profile: str | None = None,
    extra_packages: Sequence[str] | None = None,
    target_dir: Path | None = None,
) -> None:
    skills_dir, agents_dir, m_path, _, check_depth = _layout(home, target_dir)
    manifest = read_manifest(home, target_dir)
    if not manifest:
        raise ValueError(f"missing install manifest: {m_path}")
    effective_profile = profile if profile is not None else manifest.get("profile", "all")
    effective_extra = list(extra_packages) if extra_packages is not None else list(manifest.get("with_packages") or [])
    selected_skills = resolve_skills(effective_profile, effective_extra)
    skills, agents = source_inventory(root, selected_skills, include_agents=agents_dir is not None)
    problems: list[str] = []
    if manifest.get("commit") != revision(root):
        problems.append("installed commit does not match repository HEAD")
    if manifest.get("skills") != skills or manifest.get("agents") != agents:
        problems.append("manifest inventory does not match repository")
    for name, expected in skills.items():
        target = skills_dir / name
        if not target.exists() or digest(target) != expected:
            problems.append(f"skill mismatch: {name}")
    if agents_dir is not None:
        for name, expected in agents.items():
            target = agents_dir / name
            if not target.exists() or digest(target) != expected:
                problems.append(f"agent mismatch: {name}")
    if check_depth:
        assert_max_depth(home)
    if problems:
        raise ValueError("; ".join(problems))
    print(f"verified {len(skills)} skills and {len(agents)} agents (profile={effective_profile}) at {manifest['commit']}")


def print_profiles() -> None:
    print("Profiles:")
    for name, pkgs in PROFILES.items():
        resolved = resolve_skills(name)
        print(f"  {name:<15} ({len(resolved):2d} skills)  packages: {', '.join(pkgs)}")
    print("\nOptional --with packages:")
    for name, members in PACKAGES.items():
        print(f"  {name:<15} ({len(members):2d} skills)  skills: {', '.join(members)}")


def _parse_with_args(raw: Sequence[str] | None) -> list[str]:
    if not raw:
        return []
    result: list[str] = []
    for chunk in raw:
        for item in chunk.split(","):
            name = item.strip()
            if name and name not in result:
                result.append(name)
    return result


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    parser.add_argument("--uninstall", action="store_true")
    parser.add_argument("--check-uninstalled", action="store_true")
    parser.add_argument("--restore", action="store_true")
    parser.add_argument("--list-profiles", action="store_true")
    parser.add_argument("--backup", type=Path)
    parser.add_argument("--adopt-existing", action="store_true")
    parser.add_argument("--profile", type=str, default=None, help="Named skill profile (default: all)")
    parser.add_argument("--with", dest="with_packages", action="append", default=None,
                        help="Comma-separated optional package(s) to include alongside --profile")
    parser.add_argument("--target-dir", type=Path, default=None,
                        help="Custom skills directory (e.g. ~/.agents/skills); uses isolated manifest")
    parser.add_argument("--codex-home", type=Path, default=Path(os.environ.get("CODEX_HOME", Path.home() / ".codex")))
    parser.add_argument("--source", type=Path, default=ROOT)
    args = parser.parse_args()
    selected = sum((args.check, args.uninstall, args.check_uninstalled, args.restore, args.list_profiles))
    if selected > 1:
        parser.error("choose only one action")
    if args.list_profiles:
        print_profiles()
        return 0
    home = args.codex_home.expanduser().resolve()
    target_dir = args.target_dir.expanduser().resolve() if args.target_dir is not None else None
    extra = _parse_with_args(args.with_packages)
    if args.uninstall:
        uninstall(home, target_dir=target_dir)
    elif args.check_uninstalled:
        check_uninstalled(home, target_dir=target_dir)
    elif args.restore:
        restore(home, args.backup, target_dir=target_dir)
    elif args.check:
        check(
            args.source.resolve(),
            home,
            profile=args.profile,
            extra_packages=extra if args.with_packages is not None else None,
            target_dir=target_dir,
        )
    else:
        install(
            args.source.resolve(),
            home,
            adopt_existing=args.adopt_existing,
            profile=args.profile or "all",
            extra_packages=extra,
            target_dir=target_dir,
        )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
