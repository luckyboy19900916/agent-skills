#!/usr/bin/env python3
"""Validate the agent Skills and their local references."""

from __future__ import annotations

import ast
import json
import re
import sys
from pathlib import Path

try:
    import tomllib
except ModuleNotFoundError:  # Python 3.9-3.10
    from _vendor import tomli as tomllib


ROOT = Path(__file__).resolve().parents[1]
VALIDATOR_VERSION = 22
OLD_SKILLS = ("task-router", "expert-role-router", "context-offload-router", "sol-ultra-handoff")
REMOVED_FILES = (
    "skills/task-orchestrator/references/expert-roles.md",
    "skills/task-orchestrator/references/models.toml",
    "skills/task-orchestrator/scripts/thread_registry.py",
    "skills/task-orchestrator/scripts/worker_guard.py",
    "tests/evals/expert_thread_cases.json",
)
REQUIRED_ROLES = {
    "evidence_extractor", "summary_worker", "code_explorer", "bounded_implementer",
    "complex_implementer", "test_log_analyst", "root_cause_debugger", "independent_reviewer",
    "security_reviewer", "performance_analyst",
    "researcher", "product_visionary", "principal_system_architect", "senior_psychologist",
    "experience_architect", "creative_director", "design_auditor", "critical_thinker", "scientist",
    "social_thinker", "game_director", "world_architect",
}
LOCAL_LINK = re.compile(r"\[[^\]]+\]\(([^)]+)\)")


def constants(path: Path) -> dict[str, object]:
    result = {}
    for node in ast.parse(path.read_text(encoding="utf-8")).body:
        if (
            isinstance(node, ast.Assign)
            and len(node.targets) == 1
            and isinstance(node.targets[0], ast.Name)
            and isinstance(node.value, ast.Constant)
        ):
            result[node.targets[0].id] = node.value.value
    return result


def validate_markdown_links(root: Path) -> None:
    for path in root.rglob("*.md"):
        for target in LOCAL_LINK.findall(path.read_text(encoding="utf-8")):
            target = target.split("#", 1)[0]
            if not target or "://" in target or target.startswith("mailto:"):
                continue
            resolved = (path.parent / target).resolve()
            assert resolved.exists(), f"broken Markdown link: {path.relative_to(root)} -> {target}"


def validate(root: Path = ROOT) -> None:
    if sys.flags.optimize:
        raise RuntimeError("repository validation cannot run with Python -O")
    skill = root / "skills" / "task-orchestrator"
    text = (skill / "SKILL.md").read_text(encoding="utf-8")
    assert text.startswith("---\nname: task-orchestrator\n")
    for mode in ("main_thread", "single_sidecar", "parallel_evidence", "evidence_judgment_pipeline",
                 "independent_review", "contrast"):
        assert mode in text
    for channel in ("direct_inherit", "relay", "mixed", "sustained"):
        assert channel in text
    assert "fork_context: false" in text
    assert "## Light Ignition" in text
    assert "## Checkpoints" in text
    assert "## Load On Demand" in text
    assert "Single-trajectory loss" in text
    assert "Mechanism choice" in text
    assert "Independent-loop test" in text
    assert "closed set of positive triggers" not in text
    assert len(text) <= 5_000, "SKILL.md exceeds the lightweight implicit-routing budget"
    assert len(text.split()) <= 650, "SKILL.md exceeds the lightweight word budget"
    assert 'fork_turns="none"' in (skill / "references" / "delegation.md").read_text(encoding="utf-8")

    yaml = (skill / "agents" / "openai.yaml").read_text(encoding="utf-8")
    assert yaml.startswith("interface:\n")
    assert "policy:\n" in yaml
    assert "allow_implicit_invocation: true" in yaml

    falsifiable = root / "skills" / "falsifiable-design-loop"
    falsifiable_text = (falsifiable / "SKILL.md").read_text(encoding="utf-8")
    assert falsifiable_text.startswith("---\nname: falsifiable-design-loop\n")
    assert "Use this Skill only when the user explicitly invokes" in falsifiable_text
    assert "Do not activate it from topic similarity alone" in falsifiable_text
    falsifiable_yaml = (falsifiable / "agents" / "openai.yaml").read_text(encoding="utf-8")
    assert "allow_implicit_invocation: false" in falsifiable_yaml

    installed = next(node.value for node in ast.parse((root / "scripts" / "install.py").read_text(encoding="utf-8")).body
                     if isinstance(node, ast.Assign) and getattr(node.targets[0], "id", "") == "SKILLS")
    managed = {element.value for element in installed.elts}
    folders = {path.name for path in (root / "skills").iterdir() if path.is_dir()}
    assert managed == folders, f"installer SKILLS and skills/ folders differ: {sorted(managed ^ folders)}"
    for name in sorted(folders):
        skill_text = (root / "skills" / name / "SKILL.md").read_text(encoding="utf-8")
        assert skill_text.startswith(f"---\nname: {name}\ndescription: "), name
        skill_yaml = (root / "skills" / name / "agents" / "openai.yaml").read_text(encoding="utf-8")
        assert skill_yaml.startswith("interface:\n") and "policy:\n" in skill_yaml, name
        if name in {"design-translator", "on-contradiction", "on-practice"}:
            assert "allow_implicit_invocation: true" in skill_yaml
        elif name != "task-orchestrator":
            assert "allow_implicit_invocation: false" in skill_yaml, f"{name} must be explicit-only"

    roles_path = skill / "references" / "roles.toml"
    with roles_path.open("rb") as handle:
        roles = tomllib.load(handle)["roles"]
    contracts_path = skill / "references" / "output-contracts.toml"
    with contracts_path.open("rb") as handle:
        contracts = tomllib.load(handle)["contracts"]
    with (skill / "references" / "panels.toml").open("rb") as handle:
        panels = tomllib.load(handle)["panels"]
    assert set(roles) == REQUIRED_ROLES
    assert (roles["evidence_extractor"]["recommended_model"], roles["evidence_extractor"]["recommended_reasoning_effort"]) == ("gpt-5.6-luna", "low")
    assert (roles["code_explorer"]["recommended_model"], roles["code_explorer"]["recommended_reasoning_effort"]) == ("gpt-5.6-terra", "medium")
    assert roles["bounded_implementer"]["recommended_agent_type"] == "worker"
    assert (roles["principal_system_architect"]["recommended_model"], roles["principal_system_architect"]["recommended_reasoning_effort"]) == ("gpt-5.6-sol", "high")
    assert (roles["senior_psychologist"]["recommended_model"], roles["senior_psychologist"]["recommended_reasoning_effort"]) == ("gpt-5.6-sol", "high")
    for role_id, role in roles.items():
        assert role["kind"] in {"execution", "expert"}, role_id
        assert role["cognitive_class"] in {"evidence", "semantic_engineering", "critical_judgment"}, role_id
        assert role["minimum_runtime_class"] in {"throughput", "balanced", "frontier"}, role_id
        assert role["judgment_scope"] in {"none", "bounded", "final_candidate"}, role_id
        assert role["evidence_dependency"] in {"none", "preferred", "required"}, role_id
        assert role["verification_difficulty"] in {"easy", "moderate", "difficult"}, role_id
        assert role["recommended_agent_type"] in {"default", "explorer", "worker"}, role_id
        assert role["write_authority"] in {"none", "bounded"}, role_id
        runtime_class = {"gpt-5.6-luna": "throughput", "gpt-5.6-terra": "balanced",
                         "gpt-5.6-sol": "frontier"}.get(role["recommended_model"])
        assert runtime_class is not None, role_id
        ranks = {"throughput": 0, "balanced": 1, "frontier": 2}
        assert ranks[runtime_class] >= ranks[role["minimum_runtime_class"]], role_id
        if role["judgment_scope"] == "final_candidate":
            assert role["evidence_dependency"] in {"preferred", "required"}, role_id
        if role["kind"] == "expert":
            assert role["write_authority"] == "none", role_id
            assert role["recommended_agent_type"] in {"default", "explorer"}, role_id
        assert role["context_policy"] == "compact_no_fork", role_id
        prompt = skill / role["prompt"]
        assert prompt.is_file(), prompt
        prompt_text = prompt.read_text(encoding="utf-8")
        assert prompt_text.startswith("# "), prompt
        contract_id = role["output_contract"]
        assert contract_id in contracts, role_id
        assert f"Return the exact fields required by `{contract_id}`." in prompt_text, role_id
        fields = contracts[contract_id].get("fields")
        assert isinstance(fields, list) and fields and fields[0] == "role_id", contract_id
        assert all(isinstance(field, str) and field for field in fields), contract_id
        assert len(fields) == len(set(fields)), contract_id
    assert set(contracts) == {role["output_contract"] for role in roles.values()} | {"contrast_decision"}
    assert {len(value["roles"]) for value in panels.values()} <= {2, 3}
    assert all(len(value["roles"]) == len(set(value["roles"])) for value in panels.values())
    assert all(all(role in roles and roles[role]["kind"] == "expert" for role in value["roles"])
               for value in panels.values())
    assert (skill / "prompts" / "_shared.md").is_file()
    assert (skill / "scripts" / "resolve_role.py").is_file()
    assert (skill / "scripts" / "relay_manager.py").is_file()
    assert (skill / "scripts" / "panel_manager.py").is_file()
    assert (skill / "scripts" / "contrast_manager.py").is_file()
    assert (skill / "scripts" / "spawn_adapter.py").is_file()
    assert (root / "tests" / "task-orchestrator" / "live_dispatch_eval.py").is_file()
    assert (skill / "prompts" / "runtime_relay.md").is_file()
    delegation = skill / "references" / "delegation.md"
    advanced = skill / "references" / "advanced-routing.md"
    assert delegation.is_file() and advanced.is_file()
    assert "## Role And Runtime Selection" in delegation.read_text(encoding="utf-8")
    assert "## Runtime Relay" in advanced.read_text(encoding="utf-8")
    assert (skill / "scripts" / "_vendor" / "tomli" / "__init__.py").is_file()
    assert (skill / "scripts" / "_vendor" / "tomli" / "LICENSE").is_file()
    contracts_text = (skill / "references" / "contracts.md").read_text(encoding="utf-8")
    assert "## Parent Orchestration Choice" in contracts_text
    assert "execution_mode: main_thread" in contracts_text
    assert "## Contrast Run" in contracts_text
    assert "## Spawn Capability Record" in contracts_text

    route_cases = json.loads((root / "tests" / "task-orchestrator" / "evals" / "route_cases.json").read_text(encoding="utf-8"))
    assert all({"execution_mode", "runtime_channel", "lifecycle"} <= set(case["expected"])
               for case in route_cases)
    route_schema = json.loads((root / "tests" / "task-orchestrator" / "evals" / "route_output.schema.json").read_text(encoding="utf-8"))
    dispatch_cases = json.loads((root / "tests" / "task-orchestrator" / "evals" / "dispatch_cases.json").read_text(encoding="utf-8"))
    assert {case["expected_status"] for case in dispatch_cases} >= {"complete", "main_thread", "unsupported"}
    dispatch_schema = json.loads((root / "tests" / "task-orchestrator" / "evals" / "dispatch_output.schema.json").read_text(encoding="utf-8"))
    quality_cases = json.loads((root / "tests" / "task-orchestrator" / "evals" / "quality_cases.json").read_text(encoding="utf-8"))
    assert {case["name"] for case in quality_cases} == {
        "small_fix", "repository_assessment", "architecture_alternatives"}
    assert (root / "tests" / "task-orchestrator" / "quality_eval.py").is_file()
    unsupported_schema_keywords = {"allOf", "if", "then", "uniqueItems", "minLength", "maxLength", "maxItems"}
    def schema_keys(value):
        if isinstance(value, dict):
            return set(value) | set().union(*(schema_keys(child) for child in value.values()))
        if isinstance(value, list):
            return set().union(*(schema_keys(child) for child in value))
        return set()
    assert not (schema_keys(route_schema) & unsupported_schema_keywords)
    assert not (schema_keys(dispatch_schema) & unsupported_schema_keywords)
    role_cases = json.loads((root / "tests" / "task-orchestrator" / "evals" / "role_resolution_cases.json").read_text(encoding="utf-8"))
    assert {case["role_id"] for case in role_cases} == set(roles)

    assert not list((root / "agents").glob("*.toml")) if (root / "agents").exists() else True
    for name in OLD_SKILLS:
        assert not (root / "skills" / name / "SKILL.md").exists(), f"legacy skill still present: {name}"
    for relative in REMOVED_FILES:
        assert not (root / relative).exists(), f"removed contract still present: {relative}"

    install_values = constants(root / "scripts" / "install.py")
    assert install_values["INSTALLER_VERSION"] == 22
    assert install_values["VALIDATOR_VERSION"] == VALIDATOR_VERSION
    install_tree = ast.parse((root / "scripts" / "install.py").read_text(encoding="utf-8"))
    packages_node = next(node.value for node in install_tree.body
                         if isinstance(node, ast.AnnAssign) and getattr(node.target, "id", "") == "PACKAGES")
    profiles_node = next(node.value for node in install_tree.body
                         if isinstance(node, ast.AnnAssign) and getattr(node.target, "id", "") == "PROFILES")
    packages_map = {k.value: {e.value for e in v.elts} for k, v in zip(packages_node.keys, packages_node.values)}
    profiles_map = {k.value: [e.value for e in v.elts] for k, v in zip(profiles_node.keys, profiles_node.values)}
    all_pkg_skills = set().union(*packages_map.values())
    assert all_pkg_skills == managed, f"PACKAGES union != SKILLS: {sorted(all_pkg_skills ^ managed)}"
    for prof, pkgs in profiles_map.items():
        for pkg in pkgs:
            assert pkg in packages_map, f"unknown package {pkg} in profile {prof}"
    assert set().union(*(packages_map[p] for p in profiles_map["all"])) == managed, "profile 'all' must cover all SKILLS"
    validate_markdown_links(root)


def main() -> int:
    if sys.version_info < (3, 9):
        raise SystemExit("Python 3.9 or newer is required")
    if sys.flags.optimize:
        raise SystemExit("repository validation must run without Python -O because assertions are safety checks")
    validate()
    print("agent skills repository validation passed")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
