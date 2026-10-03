#!/usr/bin/env python3
"""Create and validate file-backed independent contrast runs."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

SCRIPT_ROOT = Path(__file__).resolve().parent
if str(SCRIPT_ROOT) not in sys.path:
    sys.path.insert(0, str(SCRIPT_ROOT))
from relay_manager import REQUEST_ID, atomic_json, default_state_root, digest, now, secure_directory, state_lock
from resolve_role import resolve, resolve_panel


CONTRAST_MODES = {"solution", "expert_perspective"}
REQUIRED_BRIEF = {
    "decision", "evidence", "constraints", "confirmed_decisions", "open_questions",
    "non_goals", "candidate_options", "acceptance_criteria",
}


def contrast_root(state: Path, run_id: str) -> Path:
    if not REQUEST_ID.fullmatch(run_id) or run_id in {".", ".."}:
        raise ValueError("invalid contrast run_id")
    root = (state / "contrasts").resolve()
    result = (root / run_id).resolve()
    if result.parent != root:
        raise ValueError("contrast run_id escapes state root")
    return result


def _positions(mode: str, specs: list[dict] | None, panel_id: str | None) -> list[dict]:
    if mode not in CONTRAST_MODES:
        raise ValueError("invalid contrast_mode")
    if mode == "expert_perspective":
        if not panel_id:
            raise ValueError("expert_perspective requires panel_id")
        panel = resolve_panel(panel_id)
        specs = [
            {"position_id": f"position_{index + 1}", "role_id": role_id, "prompt_lens": role_id}
            for index, role_id in enumerate(panel["roles"])
        ]
    if not isinstance(specs, list) or len(specs) not in {2, 3}:
        raise ValueError("contrast requires two or three positions")
    normalized = []
    seen = set()
    for item in specs:
        if set(item) != {"position_id", "role_id", "prompt_lens"}:
            raise ValueError("invalid position specification")
        position_id = item["position_id"]
        if not REQUEST_ID.fullmatch(position_id) or position_id in seen:
            raise ValueError("invalid or duplicate position_id")
        resolve(item["role_id"], include_prompt=False)
        if not isinstance(item["prompt_lens"], str) or not item["prompt_lens"].strip():
            raise ValueError("prompt_lens is required")
        seen.add(position_id)
        normalized.append(dict(item))
    return normalized


def create_contrast(contrast_mode: str, brief: dict, positions: list[dict] | None = None,
                    panel_id: str | None = None, state: Path | None = None,
                    run_id: str | None = None, three_position_authorized: bool = False) -> dict:
    state = state or default_state_root()
    run_id = run_id or f"contrast-{contrast_mode}-{now().replace(':', '').replace('+', '-')}"
    normalized = _positions(contrast_mode, positions, panel_id)
    if len(normalized) == 3 and not three_position_authorized:
        raise ValueError("three positions require explicit authorization")
    missing = sorted(REQUIRED_BRIEF - set(brief))
    if missing:
        raise ValueError(f"missing contrast brief fields: {', '.join(missing)}")
    root = contrast_root(state, run_id)
    if root.exists():
        raise FileExistsError(root)
    secure_directory(root)
    secure_directory(root / "positions")
    brief_path = root / "brief.json"
    atomic_json(brief_path, brief)
    atomic_json(root / "conflicts.json", {"conflicts": []})
    (root / "decision.md").touch(mode=0o600)
    records = []
    for item in normalized:
        result_path = root / "positions" / f"{item['position_id']}.md"
        result_path.touch(mode=0o600)
        records.append({**item, "result_path": str(result_path)})
    manifest = {
        "schema_version": 1,
        "run_id": run_id,
        "contrast_mode": contrast_mode,
        "panel_id": panel_id,
        "status": "positions_pending",
        "independent_initial_positions": True,
        "brief_path": str(brief_path),
        "brief_sha256": digest(brief_path),
        "positions": records,
        "position_hashes": {},
        "conflicts_path": str(root / "conflicts.json"),
        "decision_path": str(root / "decision.md"),
        "created_at": now(),
        "completed_at": None,
    }
    atomic_json(root / "manifest.json", manifest)
    return manifest


def _manifest(state: Path, run_id: str) -> tuple[Path, dict]:
    path = contrast_root(state, run_id) / "manifest.json"
    return path, json.loads(path.read_text(encoding="utf-8"))


def record_position(run_id: str, position_id: str, state: Path | None = None) -> dict:
    state = state or default_state_root()
    with state_lock(state):
        path, manifest = _manifest(state, run_id)
        if manifest["status"] != "positions_pending":
            raise ValueError("contrast positions are sealed")
        records = {item["position_id"]: item for item in manifest["positions"]}
        if position_id not in records:
            raise ValueError("position is not in contrast")
        result = Path(records[position_id]["result_path"])
        if not result.read_text(encoding="utf-8").strip():
            raise ValueError("position is empty")
        manifest["position_hashes"][position_id] = digest(result)
        if set(manifest["position_hashes"]) == set(records):
            manifest.update({"status": "positions_sealed", "sealed_at": now()})
            for item in records.values():
                Path(item["result_path"]).chmod(0o400)
        atomic_json(path, manifest)
        return manifest


def verify_sealed_positions(manifest: dict) -> None:
    records = {item["position_id"]: item for item in manifest["positions"]}
    if set(manifest["position_hashes"]) != set(records):
        raise ValueError("independent positions are incomplete")
    for position_id, expected in manifest["position_hashes"].items():
        if digest(Path(records[position_id]["result_path"])) != expected:
            raise ValueError("sealed contrast position changed")


def record_conflicts(run_id: str, conflicts: list[dict], state: Path | None = None) -> dict:
    state = state or default_state_root()
    path, manifest = _manifest(state, run_id)
    if manifest["status"] != "positions_sealed":
        raise ValueError("independent positions are incomplete")
    verify_sealed_positions(manifest)
    for conflict in conflicts:
        if set(conflict) != {"question", "positions", "shared_facts", "decision_needed"}:
            raise ValueError("invalid conflict record")
    root = contrast_root(state, run_id)
    atomic_json(root / "conflicts.json", {"conflicts": conflicts})
    manifest.update({"status": "synthesis_ready", "conflicts_sha256": digest(root / "conflicts.json")})
    atomic_json(path, manifest)
    return manifest


def finish_contrast(run_id: str, state: Path | None = None) -> dict:
    state = state or default_state_root()
    path, manifest = _manifest(state, run_id)
    if manifest["status"] != "synthesis_ready":
        raise ValueError("conflict review is incomplete")
    verify_sealed_positions(manifest)
    decision = Path(manifest["decision_path"])
    if not decision.read_text(encoding="utf-8").strip():
        raise ValueError("contrast decision is empty")
    manifest.update({"status": "complete", "decision_sha256": digest(decision), "completed_at": now()})
    atomic_json(path, manifest)
    return manifest


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("contrast_mode", choices=sorted(CONTRAST_MODES))
    parser.add_argument("--brief", type=Path, required=True)
    parser.add_argument("--positions", type=Path)
    parser.add_argument("--panel-id")
    parser.add_argument("--run-id")
    parser.add_argument("--state-root", type=Path)
    parser.add_argument("--authorize-three", action="store_true")
    args = parser.parse_args()
    positions = json.loads(args.positions.read_text(encoding="utf-8")) if args.positions else None
    result = create_contrast(
        args.contrast_mode, json.loads(args.brief.read_text(encoding="utf-8")), positions,
        args.panel_id, args.state_root, args.run_id, args.authorize_three,
    )
    print(json.dumps(result, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
