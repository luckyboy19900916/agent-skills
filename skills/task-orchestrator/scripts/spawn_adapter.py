#!/usr/bin/env python3
"""Normalize a declared spawn schema into a safe Task Orchestrator dispatch plan."""

from __future__ import annotations

import argparse
import json
from typing import Any


def _supported(parameters: dict[str, Any], name: str) -> bool:
    value = parameters.get(name)
    return value is True or (isinstance(value, dict) and value.get("supported") is True)


def plan_spawn(selected_runtime: dict[str, str], capabilities: dict[str, Any], *,
               explicit_agent_requested: bool = False, runtime_materiality: str = "none",
               healthy_relay_available: bool = False) -> dict[str, Any]:
    """Return arguments and status; never infer support from interface version labels."""
    parameters = capabilities.get("parameters") or {}
    policy = capabilities.get("policy_mode", "implicitAllowed")
    if policy == "explicitRequestOnly" and not explicit_agent_requested:
        return {"dispatch_status": "authorization_required", "spawn_args": {},
                "runtime_status": "not_applied",
                "fallback_reason": "platform requires an explicit ordinary-agent request"}

    spawn_args: dict[str, Any] = {}
    if _supported(parameters, "fork_context"):
        spawn_args["fork_context"] = False
        context_mode = "fork_context_false"
    else:
        turns = parameters.get("fork_turns")
        no_history_value = turns.get("no_history_value") if isinstance(turns, dict) else None
        no_history_verified = (isinstance(turns, dict) and turns.get("supported") is True
                               and turns.get("no_history_semantics_verified") is True
                               and no_history_value in (0, "none"))
        legacy_zero_is_safe = (isinstance(turns, dict) and turns.get("supported") is True
                               and turns.get("zero_means_no_history") is True
                               and turns.get("minimum", 0) <= 0)
        if no_history_verified or legacy_zero_is_safe:
            spawn_args["fork_turns"] = no_history_value if no_history_verified else 0
            context_mode = "fork_turns_no_history"
        else:
            return {"dispatch_status": "unsupported", "spawn_args": {},
                    "runtime_status": "not_applied",
                    "fallback_reason": "spawn schema has no verified zero-history context mode"}

    for field in ("agent_type",):
        value = selected_runtime.get(field)
        if value and value != "inherit_parent" and _supported(parameters, field):
            spawn_args[field] = value

    unsupported_runtime = []
    for field in ("model", "reasoning_effort"):
        value = selected_runtime.get(field)
        if not value or value == "inherit_parent":
            continue
        if _supported(parameters, field):
            spawn_args[field] = value
        else:
            unsupported_runtime.append(field)

    if unsupported_runtime and runtime_materiality == "material":
        if healthy_relay_available:
            return {"dispatch_status": "relay_required", "spawn_args": {},
                    "runtime_status": "unsupported_direct",
                    "context_mode": context_mode,
                    "fallback_reason": "material runtime fields require the matching authorized relay"}
        return {"dispatch_status": "unsupported", "spawn_args": {},
                "runtime_status": "unsupported",
                "context_mode": context_mode,
                "fallback_reason": "material runtime fields are unavailable and no healthy relay matches"}

    return {
        "dispatch_status": "ready",
        "spawn_args": spawn_args,
        "runtime_status": "inherited" if unsupported_runtime else "applied",
        "context_mode": context_mode,
        "fallback_reason": ("non-material runtime fields will inherit from the parent"
                            if unsupported_runtime else None),
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("selected_runtime", help="JSON object")
    parser.add_argument("capabilities", help="JSON object")
    parser.add_argument("--explicit-agent-requested", action="store_true")
    parser.add_argument("--runtime-materiality", default="none", choices=("none", "minor", "material"))
    parser.add_argument("--healthy-relay-available", action="store_true")
    args = parser.parse_args()
    result = plan_spawn(json.loads(args.selected_runtime), json.loads(args.capabilities),
                        explicit_agent_requested=args.explicit_agent_requested,
                        runtime_materiality=args.runtime_materiality,
                        healthy_relay_available=args.healthy_relay_available)
    print(json.dumps(result, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
