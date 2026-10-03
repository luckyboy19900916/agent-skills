#!/usr/bin/env python3
"""Resolve a Task Orchestrator Role into prompt and recommended spawn fields."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

try:
    import tomllib
except ModuleNotFoundError:  # Python 3.9-3.10
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    from _vendor import tomli as tomllib


ROOT = Path(__file__).resolve().parents[1]
ROLES_PATH = ROOT / "references" / "roles.toml"
OUTPUT_CONTRACTS_PATH = ROOT / "references" / "output-contracts.toml"
PANELS_PATH = ROOT / "references" / "panels.toml"
SHARED_PROMPT_PATH = ROOT / "prompts" / "_shared.md"


def load_roles(path: Path = ROLES_PATH) -> dict[str, dict[str, str]]:
    with path.open("rb") as handle:
        data = tomllib.load(handle)
    roles = data.get("roles")
    if not isinstance(roles, dict):
        raise ValueError("roles.toml must contain [roles.*] entries")
    return roles


def load_output_contracts(path: Path = OUTPUT_CONTRACTS_PATH) -> dict[str, dict[str, list[str]]]:
    with path.open("rb") as handle:
        data = tomllib.load(handle)
    contracts = data.get("contracts")
    if not isinstance(contracts, dict):
        raise ValueError("output-contracts.toml must contain [contracts.*] entries")
    return contracts


def load_panels(path: Path = PANELS_PATH) -> dict[str, dict[str, list[str]]]:
    with path.open("rb") as handle:
        panels = tomllib.load(handle).get("panels")
    if not isinstance(panels, dict):
        raise ValueError("panels.toml must contain [panels.*] entries")
    return panels


def resolve_panel(panel_id: str) -> dict[str, object]:
    panels = load_panels()
    if panel_id not in panels:
        raise ValueError(f"unknown panel: {panel_id}")
    role_ids = panels[panel_id].get("roles")
    if not isinstance(role_ids, list) or len(role_ids) not in {2, 3} or len(set(role_ids)) != len(role_ids):
        raise ValueError(f"invalid panel roles: {panel_id}")
    roles = load_roles()
    if any(role_id not in roles or roles[role_id]["kind"] != "expert" for role_id in role_ids):
        raise ValueError(f"panel must contain published expert roles: {panel_id}")
    fields = load_output_contracts()["contrast_decision"]["fields"]
    return {"panel_id": panel_id, "roles": role_ids, "output_contract": "contrast_decision",
            "output_fields": fields, "protocol": "independent_positions_then_conflict_resolution"}


def prompt_path(role: dict[str, str]) -> Path:
    path = (ROOT / role["prompt"]).resolve()
    if ROOT not in path.parents or not path.is_file():
        raise ValueError(f"invalid prompt path: {path}")
    return path


def resolve(
    role_id: str,
    *,
    agent_type: str | None = None,
    model: str | None = None,
    reasoning_effort: str | None = None,
    runtime_reason: str | None = None,
    include_prompt: bool = True,
) -> dict[str, object]:
    roles = load_roles()
    if role_id not in roles:
        raise ValueError(f"unknown role: {role_id}")
    role = roles[role_id]
    if role.get("kind") not in {"execution", "expert"}:
        raise ValueError(f"invalid role kind for {role_id}: {role.get('kind')}")
    contracts = load_output_contracts()
    contract_id = role["output_contract"]
    if contract_id not in contracts:
        raise ValueError(f"unknown output contract for {role_id}: {contract_id}")
    output_fields = contracts[contract_id].get("fields")
    if (
        not isinstance(output_fields, list)
        or not output_fields
        or output_fields[0] != "role_id"
        or not all(isinstance(field, str) and field for field in output_fields)
        or len(output_fields) != len(set(output_fields))
    ):
        raise ValueError(f"invalid output contract fields: {contract_id}")
    path = prompt_path(role)
    selected = {
        "agent_type": agent_type or role["recommended_agent_type"],
        "model": model or role["recommended_model"],
        "reasoning_effort": reasoning_effort or role["recommended_reasoning_effort"],
        "fork_context": False,
    }
    runtime_overridden = any(
        selected[key] != role[f"recommended_{key}"]
        for key in ("agent_type", "model", "reasoning_effort")
    )
    if runtime_reason is not None and not runtime_reason.strip():
        raise ValueError("runtime_reason must not be blank")
    if runtime_overridden and runtime_reason is None:
        raise ValueError("runtime_reason is required when overriding a Role runtime")
    result: dict[str, object] = {
        "role_id": role_id,
        "kind": role["kind"],
        "description": role["description"],
        "quality_profile": {key: role[key] for key in (
            "cognitive_class", "minimum_runtime_class", "judgment_scope",
            "evidence_dependency", "verification_difficulty")},
        "recommended_runtime": {
            "agent_type": role["recommended_agent_type"],
            "model": role["recommended_model"],
            "reasoning_effort": role["recommended_reasoning_effort"],
        },
        "selected_runtime": selected,
        "runtime_overridden": runtime_overridden,
        "runtime_reason": runtime_reason.strip() if runtime_reason else "catalog_recommendation",
        "write_authority": role["write_authority"],
        "context_policy": role["context_policy"],
        "prompt_path": str(path),
        "output_contract": contract_id,
        "output_fields": output_fields,
    }
    if include_prompt:
        result["prompt_parts"] = [str(SHARED_PROMPT_PATH), str(path)]
        result["prompt"] = (
            SHARED_PROMPT_PATH.read_text(encoding="utf-8").rstrip()
            + "\n\n"
            + path.read_text(encoding="utf-8").lstrip()
        )
    return result


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("role_id", nargs="?")
    parser.add_argument("--list", action="store_true")
    parser.add_argument("--agent-type")
    parser.add_argument("--model")
    parser.add_argument("--reasoning-effort")
    parser.add_argument("--runtime-reason")
    parser.add_argument("--without-prompt", action="store_true")
    parser.add_argument("--panel")
    args = parser.parse_args()
    roles = load_roles()
    if args.panel:
        print(json.dumps(resolve_panel(args.panel), indent=2, ensure_ascii=False))
        return 0
    if args.list:
        print(json.dumps({name: {"kind": value["kind"], "description": value["description"]}
                          for name, value in roles.items()}, indent=2, ensure_ascii=False))
        return 0
    if not args.role_id:
        parser.error("role_id is required unless --list is used")
    try:
        result = resolve(args.role_id, agent_type=args.agent_type, model=args.model,
                         reasoning_effort=args.reasoning_effort, runtime_reason=args.runtime_reason,
                         include_prompt=not args.without_prompt)
    except ValueError as exc:
        parser.error(str(exc))
    print(json.dumps(result, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
