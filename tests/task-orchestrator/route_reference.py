#!/usr/bin/env python3
"""Deterministic boundary validator for parent-selected orchestration choices."""

from __future__ import annotations

import argparse
import json


EXECUTION_MODES = {
    "main_thread", "single_sidecar", "parallel_evidence",
    "evidence_judgment_pipeline", "independent_review", "contrast",
}
LIFECYCLES = {"bounded", "sustained", "ultra_candidate"}
EXECUTION_LOOPS = {"one_pass", "iterative"}
CONTRAST_MODES = {"none", "solution", "expert_perspective"}
TRAJECTORY_STRATEGIES = {"none", "strengthen_main", "add_independent"}
DELEGATED_MODES = EXECUTION_MODES - {"main_thread"}

VALID_ROLES = {
    "evidence_extractor", "summary_worker", "code_explorer", "bounded_implementer",
    "complex_implementer", "test_log_analyst", "root_cause_debugger", "independent_reviewer",
    "security_reviewer", "performance_analyst", "researcher", "product_visionary",
    "principal_system_architect", "senior_psychologist", "experience_architect",
    "creative_director", "design_auditor", "critical_thinker", "scientist", "social_thinker",
    "game_director", "world_architect",
    "product_designer", "industrial_designer",
}
EVIDENCE_ROLES = {"evidence_extractor", "summary_worker", "code_explorer", "test_log_analyst", "researcher"}
JUDGMENT_ROLES = {
    "root_cause_debugger", "independent_reviewer", "security_reviewer", "product_visionary",
    "principal_system_architect", "senior_psychologist", "critical_thinker", "scientist",
}

CHECKPOINT_TRANSITIONS = {
    ("analysis", "implementation"),
    ("local", "repository_wide"),
    ("evidence", "judgment"),
    ("implementation", "acceptance"),
    ("bounded", "sustained"),
}


def should_recheck(event: dict) -> bool:
    transition = (event.get("from_phase"), event.get("to_phase"))
    changed = any(event.get(key, False) for key in (
        "scope_changed", "risk_changed", "permissions_changed", "runtime_needs_changed",
        "coupling_changed", "independent_slice_emerged",
    ))
    return transition in CHECKPOINT_TRANSITIONS or changed


def _choice(case: dict) -> dict[str, object]:
    mode = case.get("execution_mode", "main_thread")
    lifecycle = case.get("lifecycle", "bounded")
    loop = case.get("execution_loop", "one_pass")
    contrast_mode = case.get("contrast_mode", "none")
    trajectory_strategy = case.get("trajectory_strategy", "none")
    roles = list(case.get("selected_roles") or [])
    slices = list(case.get("delegated_slices") or [])

    if mode not in EXECUTION_MODES:
        raise ValueError(f"invalid execution_mode: {mode}")
    if lifecycle not in LIFECYCLES:
        raise ValueError(f"invalid lifecycle: {lifecycle}")
    if loop not in EXECUTION_LOOPS:
        raise ValueError(f"invalid execution_loop: {loop}")
    if contrast_mode not in CONTRAST_MODES:
        raise ValueError(f"invalid contrast_mode: {contrast_mode}")
    if trajectory_strategy not in TRAJECTORY_STRATEGIES:
        raise ValueError(f"invalid trajectory_strategy: {trajectory_strategy}")

    return {
        "single_trajectory_loss": str(case.get("single_trajectory_loss", "")).strip(),
        "trajectory_strategy": trajectory_strategy,
        "independent_value": str(case.get("independent_value", "")).strip(),
        "execution_mode": mode,
        "delegated_slices": slices,
        "selected_roles": roles,
        "acceptance_strategy": str(case.get("acceptance_strategy", "")).strip(),
        "reason": str(case.get("reason", "")).strip(),
        "lifecycle": lifecycle,
        "execution_loop": loop,
        "contrast_mode": contrast_mode,
    }


def _mode_valid(choice: dict, case: dict) -> tuple[bool, str | None]:
    mode = choice["execution_mode"]
    roles = choice["selected_roles"]
    slices = choice["delegated_slices"]
    if mode == "main_thread":
        return True, None

    if choice["trajectory_strategy"] != "add_independent":
        return False, "independent_trajectory_not_selected"
    if case.get("user_forbids_agents"):
        return False, "user_forbids_agents"
    if case.get("focused_skill_owns_workflow"):
        return False, "focused_skill_owns_workflow"
    if not case.get("independently_sliceable", False):
        return False, "work_not_independently_sliceable"
    if not case.get("result_verifiable", False):
        return False, "result_not_economically_verifiable"
    if not case.get("material_benefit", False):
        return False, "benefit_not_above_coordination_cost"
    if not case.get("context_can_be_compact", False):
        return False, "context_not_compact"
    if not case.get("permissions_clear", True):
        return False, "permissions_unclear"
    if (not choice["single_trajectory_loss"] or not choice["independent_value"]
            or not choice["acceptance_strategy"] or not choice["reason"]):
        return False, "incomplete_parent_choice"
    if not roles or any(role not in VALID_ROLES for role in roles) or not slices:
        return False, "invalid_roles_or_slices"

    if mode in {"single_sidecar", "independent_review"} and (len(roles) != 1 or len(slices) != 1):
        return False, "mode_requires_one_agent"
    if mode == "parallel_evidence":
        if not (2 <= len(roles) <= 3) or len(slices) != len(roles):
            return False, "parallel_evidence_requires_two_or_three_agents"
        if not all(role in EVIDENCE_ROLES for role in roles):
            return False, "parallel_evidence_requires_evidence_roles"
    if mode == "evidence_judgment_pipeline":
        if not (2 <= len(roles) <= 3) or len(slices) != len(roles):
            return False, "pipeline_requires_two_or_three_agents"
        if not all(role in EVIDENCE_ROLES for role in roles[:-1]) or roles[-1] not in JUDGMENT_ROLES:
            return False, "pipeline_requires_evidence_then_judgment"
    if mode == "independent_review" and roles[0] not in JUDGMENT_ROLES:
        return False, "review_requires_judgment_role"
    if mode == "contrast":
        if choice["contrast_mode"] not in {"solution", "expert_perspective"}:
            return False, "contrast_mode_required"
        if len(roles) not in {2, 3} or len(slices) != len(roles):
            return False, "contrast_requires_two_or_three_positions"
        if len(roles) == 3 and not case.get("three_position_authorized", False):
            return False, "three_positions_require_authorization"
    elif choice["contrast_mode"] != "none":
        return False, "contrast_mode_only_valid_for_contrast"
    return True, None


def orchestration_choice(case: dict) -> dict[str, object]:
    """Validate a parent-authored choice without discovering or recommending one."""
    choice = _choice(case)
    valid, fallback = _mode_valid(choice, case)
    if not valid:
        choice.update({
            "execution_mode": "main_thread",
            "delegated_slices": [],
            "selected_roles": [],
            "contrast_mode": "none",
            "choice_status": "blocked",
            "fallback_reason": fallback,
        })
    else:
        choice.update({"choice_status": "selected", "fallback_reason": None})
    return choice


def route(case: dict) -> dict[str, object]:
    choice = orchestration_choice(case)
    mode = choice["execution_mode"]
    lifecycle = choice["lifecycle"]

    if lifecycle in {"sustained", "ultra_candidate"} and case.get("handoff_authorized_current_prompt"):
        runtime_channel = "sustained"
        handoff_status = "authorized"
    else:
        handoff_status = "authorization_required" if lifecycle in {"sustained", "ultra_candidate"} else "not_requested"
        if mode == "main_thread":
            runtime_channel = "main_thread"
        else:
            materialities = case.get("runtime_materialities") or [case.get("runtime_materiality", "none")]
            needs_relay = any(item == "material" for item in materialities)
            if not needs_relay:
                runtime_channel = "direct_inherit"
            elif case.get("healthy_relay_available") or case.get("relay_creation_authorized_current_prompt"):
                channels = case.get("role_channels") or ["relay"] * len(choice["selected_roles"])
                runtime_channel = channels[0] if len(set(channels)) == 1 else "mixed"
            else:
                runtime_channel = "main_thread"
                choice["choice_status"] = "blocked"
                choice["fallback_reason"] = "material runtime unavailable"

    return {
        "execution_mode": mode,
        "lifecycle": lifecycle,
        "execution_loop": choice["execution_loop"],
        "contrast_mode": choice["contrast_mode"],
        "runtime_channel": runtime_channel,
        "handoff_status": handoff_status,
        "choice_status": choice["choice_status"],
        "fallback_reason": choice["fallback_reason"],
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("case", help="JSON object")
    args = parser.parse_args()
    print(json.dumps(route(json.loads(args.case)), ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
