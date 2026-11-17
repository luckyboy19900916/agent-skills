#!/usr/bin/env python3
from __future__ import annotations

import importlib.util
import json
import subprocess
import sys
import tempfile
import threading
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))


def load(name: str, path: Path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    assert spec.loader
    spec.loader.exec_module(module)
    return module


router = load("route_reference", ROOT / "scripts" / "route_reference.py")
installer = load("installer", ROOT / "scripts" / "install.py")
validator = load("validator", ROOT / "scripts" / "validate_repository.py")
live_eval = load("live_eval", ROOT / "scripts" / "live_eval.py")
live_dispatch_eval = load("live_dispatch_eval", ROOT / "scripts" / "live_dispatch_eval.py")
resolver = load("resolve_role", ROOT / "skills" / "task-orchestrator" / "scripts" / "resolve_role.py")
spawn_adapter = load("spawn_adapter", ROOT / "skills" / "task-orchestrator" / "scripts" / "spawn_adapter.py")
relay = load("relay_manager", ROOT / "skills" / "task-orchestrator" / "scripts" / "relay_manager.py")
contrast_manager = load("contrast_manager", ROOT / "skills" / "task-orchestrator" / "scripts" / "contrast_manager.py")
panel_manager = load("panel_manager", ROOT / "skills" / "task-orchestrator" / "scripts" / "panel_manager.py")


class RoutingTests(unittest.TestCase):
    def test_reference_cases(self):
        cases = json.loads((ROOT / "tests" / "evals" / "route_cases.json").read_text())
        for case in cases:
            with self.subTest(case["name"]):
                self.assertEqual(router.route(case["input"]), case["expected"])

    def test_router_never_discovers_roles_or_modes(self):
        result = router.orchestration_choice({
            "files": 500, "modules": 20, "positive_trigger": "repository_wide_assessment",
        })
        self.assertEqual(result["execution_mode"], "main_thread")
        self.assertEqual(result["selected_roles"], [])

    def test_delegated_choice_requires_three_economic_gates(self):
        base = {
            "execution_mode": "single_sidecar", "single_trajectory_loss": "a trace may be missed",
            "trajectory_strategy": "add_independent", "independent_value": "independent search path",
            "delegated_slices": ["trace"], "selected_roles": ["code_explorer"],
            "acceptance_strategy": "check cited symbols", "reason": "independent progress",
            "context_can_be_compact": True,
        }
        for missing, expected in (
            ("independently_sliceable", "work_not_independently_sliceable"),
            ("result_verifiable", "result_not_economically_verifiable"),
            ("material_benefit", "benefit_not_above_coordination_cost"),
        ):
            case = {**base, "independently_sliceable": True, "result_verifiable": True,
                    "material_benefit": True, missing: False}
            self.assertEqual(router.orchestration_choice(case)["fallback_reason"], expected)

    def test_same_trajectory_remedy_cannot_dispatch(self):
        choice = router.orchestration_choice({
            "execution_mode": "single_sidecar",
            "single_trajectory_loss": "the parent needs deeper reasoning",
            "trajectory_strategy": "strengthen_main",
            "independent_value": "none",
            "delegated_slices": ["think harder"],
            "selected_roles": ["critical_thinker"],
            "acceptance_strategy": "parent review",
            "reason": "depth",
            "independently_sliceable": True,
            "result_verifiable": True,
            "material_benefit": True,
            "context_can_be_compact": True,
        })
        self.assertEqual(choice["execution_mode"], "main_thread")
        self.assertEqual(choice["fallback_reason"], "independent_trajectory_not_selected")

    def test_solution_contrast_allows_repeated_role(self):
        case = next(item["input"] for item in json.loads(
            (ROOT / "tests" / "evals" / "route_cases.json").read_text())
                    if item["name"] == "solution_contrast")
        choice = router.orchestration_choice(case)
        self.assertEqual(choice["execution_mode"], "contrast")
        self.assertEqual(choice["selected_roles"], ["principal_system_architect"] * 2)

    def test_route_checkpoints_recheck_material_transitions_only(self):
        for transition in router.CHECKPOINT_TRANSITIONS:
            with self.subTest(transition=transition):
                self.assertTrue(router.should_recheck({"from_phase": transition[0], "to_phase": transition[1]}))
        self.assertTrue(router.should_recheck({"independent_slice_emerged": True}))
        self.assertTrue(router.should_recheck({"runtime_needs_changed": True}))
        self.assertFalse(router.should_recheck({"from_phase": "implementation", "to_phase": "implementation",
                                                "action": "rerun_tests"}))

    def test_orchestrator_is_implicit_and_uses_supported_context_field(self):
        yaml = (ROOT / "skills" / "task-orchestrator" / "agents" / "openai.yaml").read_text()
        package = "\n".join(path.read_text() for path in (ROOT / "skills" / "task-orchestrator").rglob("*") if path.is_file() and "__pycache__" not in path.parts)
        self.assertIn("allow_implicit_invocation: true", yaml)
        self.assertIn("strengthen it or add an independent trajectory", yaml)
        self.assertIn("fork_context: false", package)
        self.assertIn('fork_turns="none"', package)
        skill = (ROOT / "skills" / "task-orchestrator" / "SKILL.md").read_text()
        self.assertIn("## Light Ignition", skill)
        self.assertIn("## Checkpoints", skill)
        self.assertIn("## Load On Demand", skill)
        self.assertIn("Single-trajectory loss", skill)
        self.assertIn("Mechanism choice", skill)
        self.assertIn("Independent-loop test", skill)
        self.assertNotIn("closed set of positive triggers", skill)
        self.assertLessEqual(len(skill), 5_000)
        self.assertLessEqual(len(skill.split()), 650)
        self.assertIn("## Role And Runtime Selection", package)
        self.assertIn("adapter_status: ready", package)
        for name in validator.OLD_SKILLS:
            self.assertFalse((ROOT / name / "SKILL.md").exists())

    def test_live_eval_schema_uses_supported_response_format_subset(self):
        schema = json.loads((ROOT / "tests" / "evals" / "route_output.schema.json").read_text())
        def keys(value):
            if isinstance(value, dict):
                return set(value) | set().union(*(keys(child) for child in value.values()))
            if isinstance(value, list):
                return set().union(*(keys(child) for child in value))
            return set()
        for keyword in ("allOf", "if", "then", "uniqueItems", "minLength", "maxLength", "maxItems"):
            self.assertNotIn(keyword, keys(schema))

    def test_dispatch_eval_scores_real_tool_events_not_final_claims(self):
        case = next(item for item in live_dispatch_eval.load_cases() if item["name"] == "single_sidecar")
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "final.json").write_text(json.dumps({
                "case": "single_sidecar", "execution_mode": "single_sidecar", "dispatch_status": "complete",
                "choice_status": "selected", "selected_roles": ["code_explorer"],
                "result_contract_valid": True, "parent_acceptance": True, "fallback_reason": "",
            }))
            (root / "events.jsonl").write_text("\n".join((
                json.dumps({"id": "spawn-1", "name": "spawn_agent"}),
                json.dumps({"id": "wait-1", "name": "wait_agent"}),
            )))
            artifacts = root / "artifacts"
            artifacts.mkdir()
            (artifacts / "evidence.md").write_text("evidence")
            self.assertTrue(live_dispatch_eval.score_case(case, root)["passed"])
            (root / "events.jsonl").write_text("")
            score = live_dispatch_eval.score_case(case, root)
            self.assertIn("spawn_count_mismatch", score["problems"])
            (root / "rollout.jsonl").write_text("\n".join((
                json.dumps({"type": "response_item", "payload": {"type": "function_call",
                    "call_id": "spawn-archive-1", "name": "spawn_agent"}}),
                json.dumps({"type": "response_item", "payload": {"type": "function_call",
                    "call_id": "wait-archive-1", "name": "wait_agent"}}),
            )))
            self.assertTrue(live_dispatch_eval.score_case(case, root)["passed"])

    def test_dispatch_eval_schema_uses_supported_response_format_subset(self):
        schema = json.loads((ROOT / "tests" / "evals" / "dispatch_output.schema.json").read_text())
        def keys(value):
            if isinstance(value, dict):
                return set(value) | set().union(*(keys(child) for child in value.values()))
            if isinstance(value, list):
                return set().union(*(keys(child) for child in value))
            return set()
        for keyword in ("allOf", "if", "then", "uniqueItems", "minLength", "maxLength", "maxItems"):
            self.assertNotIn(keyword, keys(schema))



class SpawnAdapterTests(unittest.TestCase):
    RUNTIME = {"agent_type": "explorer", "model": "gpt-5.6-terra",
               "reasoning_effort": "medium"}

    def test_current_schema_applies_supported_fields_without_history(self):
        result = spawn_adapter.plan_spawn(self.RUNTIME, {
            "policy_mode": "implicitAllowed", "parameters": {
                "fork_context": True, "agent_type": True, "model": True,
                "reasoning_effort": True,
            },
        })
        self.assertEqual(result["dispatch_status"], "ready")
        self.assertFalse(result["spawn_args"]["fork_context"])
        self.assertEqual(result["spawn_args"]["model"], "gpt-5.6-terra")

    def test_legacy_zero_turns_requires_explicit_schema_semantics(self):
        safe = {"policy_mode": "implicitAllowed", "parameters": {
            "fork_turns": {"supported": True, "no_history_value": "none",
                           "no_history_semantics_verified": True},
        }}
        result = spawn_adapter.plan_spawn(self.RUNTIME, safe)
        self.assertEqual(result["spawn_args"], {"fork_turns": "none"})
        unsafe = {"policy_mode": "implicitAllowed", "parameters": {
            "fork_turns": {"supported": True, "no_history_value": "none",
                           "no_history_semantics_verified": False},
        }}
        self.assertEqual(spawn_adapter.plan_spawn(self.RUNTIME, unsafe)["dispatch_status"], "unsupported")

    def test_explicit_only_policy_requires_current_prompt_authorization(self):
        capabilities = {"policy_mode": "explicitRequestOnly", "parameters": {"fork_context": True}}
        blocked = spawn_adapter.plan_spawn(self.RUNTIME, capabilities)
        self.assertEqual(blocked["dispatch_status"], "authorization_required")
        allowed = spawn_adapter.plan_spawn(self.RUNTIME, capabilities, explicit_agent_requested=True)
        self.assertEqual(allowed["dispatch_status"], "ready")

    def test_unavailable_runtime_inherits_only_when_non_material(self):
        capabilities = {"parameters": {"fork_context": True, "agent_type": True}}
        inherited = spawn_adapter.plan_spawn(self.RUNTIME, capabilities, runtime_materiality="minor")
        self.assertEqual(inherited["runtime_status"], "inherited")
        blocked = spawn_adapter.plan_spawn(self.RUNTIME, capabilities, runtime_materiality="material")
        self.assertEqual(blocked["dispatch_status"], "unsupported")
        relay_required = spawn_adapter.plan_spawn(
            self.RUNTIME, capabilities, runtime_materiality="material", healthy_relay_available=True)
        self.assertEqual(relay_required["dispatch_status"], "relay_required")


class RoleResolutionTests(unittest.TestCase):
    def test_catalog_cases_resolve_to_advisory_runtime(self):
        cases = json.loads((ROOT / "tests" / "evals" / "role_resolution_cases.json").read_text())
        for case in cases:
            with self.subTest(case["role_id"]):
                result = resolver.resolve(case["role_id"], include_prompt=False)
                selected = result["selected_runtime"]
                self.assertEqual(selected["agent_type"], case["agent_type"])
                self.assertEqual(selected["model"], case["model"])
                self.assertEqual(selected["reasoning_effort"], case["reasoning_effort"])
                self.assertFalse(selected["fork_context"])
                self.assertEqual(result["write_authority"], case["write_authority"])
                self.assertEqual(result["output_contract"], case["output_contract"])
                self.assertTrue(result["output_fields"])
                self.assertEqual(result["output_fields"][0], "role_id")
                self.assertEqual(result["runtime_reason"], "catalog_recommendation")

        self.assertEqual({case["role_id"] for case in cases}, set(resolver.load_roles()))

    def test_parent_can_override_role_runtime(self):
        result = resolver.resolve("code_explorer", model="gpt-5.6-sol", reasoning_effort="high",
                                  agent_type="default", runtime_reason="high-consequence trace",
                                  include_prompt=False)
        self.assertTrue(result["runtime_overridden"])
        self.assertEqual(result["selected_runtime"], {
            "agent_type": "default", "model": "gpt-5.6-sol", "reasoning_effort": "high",
            "fork_context": False,
        })
        self.assertEqual(result["recommended_runtime"]["model"], "gpt-5.6-terra")
        self.assertEqual(result["runtime_reason"], "high-consequence trace")

    def test_runtime_override_requires_reason(self):
        with self.assertRaisesRegex(ValueError, "runtime_reason"):
            resolver.resolve("code_explorer", model="gpt-5.6-sol", include_prompt=False)

    def test_explicit_catalog_value_is_not_an_override(self):
        result = resolver.resolve("code_explorer", model="gpt-5.6-terra", include_prompt=False)
        self.assertFalse(result["runtime_overridden"])
        self.assertEqual(result["runtime_reason"], "catalog_recommendation")

    def test_runtime_reason_must_not_be_blank(self):
        with self.assertRaisesRegex(ValueError, "blank"):
            resolver.resolve("code_explorer", model="gpt-5.6-sol", runtime_reason="   ",
                             include_prompt=False)

    def test_every_role_loads_shared_and_specific_prompt(self):
        for role_id in resolver.load_roles():
            with self.subTest(role_id):
                result = resolver.resolve(role_id)
                self.assertIn("# Shared Role Contract", result["prompt"])
                self.assertIn("Do not assume access to the parent's conversation history", result["prompt"])
                self.assertIn(
                    f"Return the exact fields required by `{result['output_contract']}`.", result["prompt"]
                )
                self.assertEqual(len(result["prompt_parts"]), 2)
                self.assertTrue(result["output_fields"])

    def test_expert_roles_are_read_only_ordinary_agent_templates(self):
        for role_id in ("product_visionary", "principal_system_architect", "senior_psychologist", "design_auditor", "security_reviewer", "performance_analyst"):
            role = resolver.resolve(role_id, include_prompt=False)
            self.assertEqual(role["kind"], "expert")
            self.assertEqual(role["write_authority"], "none")
            self.assertIn(role["selected_runtime"]["agent_type"], {"default", "explorer", "worker"})
            self.assertFalse(role["selected_runtime"]["fork_context"])

    def test_quality_profiles_and_panels_resolve(self):
        for role_id in resolver.load_roles():
            profile = resolver.resolve(role_id, include_prompt=False)["quality_profile"]
            self.assertIn(profile["cognitive_class"], {"evidence", "semantic_engineering", "critical_judgment"})
        self.assertEqual(resolver.resolve("evidence_extractor", include_prompt=False)["quality_profile"]["judgment_scope"], "none")
        self.assertEqual(resolver.resolve("principal_system_architect", include_prompt=False)["quality_profile"]["minimum_runtime_class"], "frontier")
        panel = resolver.resolve_panel("full_product_direction")
        self.assertEqual(len(panel["roles"]), 3)
        self.assertEqual(panel["output_contract"], "contrast_decision")

    def test_all_published_output_contracts_are_used(self):
        contracts = resolver.load_output_contracts()
        roles = resolver.load_roles()
        self.assertEqual(set(contracts), {role["output_contract"] for role in roles.values()} | {"contrast_decision"})
        for contract_id, contract in contracts.items():
            with self.subTest(contract_id):
                fields = contract["fields"]
                self.assertEqual(fields[0], "run_id" if contract_id == "contrast_decision" else "role_id")
                self.assertEqual(len(fields), len(set(fields)))


class RuntimeRelayTests(unittest.TestCase):
    def pool(self, root: Path, model: str = "gpt-5.6-terra", thinking: str = "medium"):
        return {"project_id": "project-1", "environment": "local", "workspace_root": str(root),
                "model": model, "thinking": thinking}

    def packet(self, root: Path):
        return {"goal": "Inspect the README title", "repository": str(root), "worktree": str(root),
                "revision_basis": "HEAD", "relevant_paths": [str(root / "README.md")],
                "confirmed_decisions": [], "known_facts": [], "open_questions": [], "non_goals": ["No edits"],
                "write_authority": "none", "permissions": ["read"],
                "acceptance_criteria": ["Report the title"], "validation": ["Read README.md"],
                "stop_conditions": ["README missing"]}

    def active(self, root: Path, state: Path, thread_id: str = "thread-1"):
        candidate = relay.register(self.pool(root), thread_id, root=state)
        self.assertEqual(candidate["status"], "candidate")
        return relay.promote(thread_id, "gpt-5.6-terra", "medium", state)

    def test_pool_key_isolates_runtime_and_workspace(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory); base = relay.pool_key(self.pool(root))
            self.assertNotEqual(base, relay.pool_key(self.pool(root, thinking="high")))
            self.assertNotEqual(base, relay.pool_key(self.pool(root, model="gpt-5.6-sol")))
            self.assertNotEqual(base, relay.pool_key(self.pool(root / "other")))

    def test_v1_registry_is_backed_up_and_migrated_read_only(self):
        with tempfile.TemporaryDirectory() as directory:
            state = Path(directory); relay.secure_directory(state)
            relay.atomic_json(relay.registry_path(state), {"schema_version": 1, "relays": [{
                "pool_key": relay.pool_key(self.pool(state)), "pool": self.pool(state), "thread_id": "old",
                "generation": 1, "status": "active", "job_count": 1, "estimated_tokens": 10}]})
            migrated = relay.load_registry(state)
            self.assertEqual(migrated["schema_version"], 2)
            self.assertEqual(migrated["relays"][0]["status"], "legacy")
            self.assertTrue(Path(migrated["migration_backup"]).exists())

    def test_candidate_requires_verified_runtime_before_selection(self):
        with tempfile.TemporaryDirectory() as directory:
            root, state = Path(directory), Path(directory) / "state"
            relay.register(self.pool(root), "thread-1", root=state)
            self.assertIsNone(relay.active_relay(self.pool(root), state))
            active = relay.promote("thread-1", "gpt-5.6-terra", "medium", state)
            self.assertEqual(active["health"], "healthy")
            self.assertEqual(relay.active_relay(self.pool(root), state)["thread_id"], "thread-1")

    def test_candidate_can_run_explicit_verification_job_but_is_not_routable(self):
        with tempfile.TemporaryDirectory() as directory:
            root, state = Path(directory), Path(directory) / "state"; (root / "README.md").write_text("# Demo\n")
            relay.register(self.pool(root), "candidate", root=state)
            relay.create_job("code_explorer", self.packet(root), state, "verify-job", verification=True)
            claimed = relay.claim_job("verify-job", "candidate", root=state)
            self.assertEqual(claimed["status"], "running")
            self.assertIsNone(relay.active_relay(self.pool(root), state))

    def test_candidate_rejects_business_job(self):
        with tempfile.TemporaryDirectory() as directory:
            root, state = Path(directory), Path(directory) / "state"; (root / "README.md").write_text("# Demo\n")
            relay.register(self.pool(root), "candidate", root=state)
            relay.create_job("code_explorer", self.packet(root), state, "business-job")
            with self.assertRaisesRegex(ValueError, "available"):
                relay.claim_job("business-job", "candidate", root=state)

    def test_retired_relay_requires_external_archive_acknowledgement(self):
        with tempfile.TemporaryDirectory() as directory:
            root, state = Path(directory), Path(directory) / "state"
            self.active(root, state)
            retired = relay.retire("thread-1", "test", state)
            self.assertTrue(retired["archive_required"])
            archived = relay.mark_archived("thread-1", state)
            self.assertFalse(archived["archive_required"])
            self.assertIn("archived_at", archived)

    def test_reconcile_repairs_interrupted_registry_manifest_transitions(self):
        with tempfile.TemporaryDirectory() as directory:
            root, state = Path(directory), Path(directory) / "state"; (root / "README.md").write_text("# Demo\n")
            self.active(root, state); job = relay.create_job("code_explorer", self.packet(root), state, "job-1")
            relay.claim_job("job-1", "thread-1", root=state)
            registry = relay.load_registry(state); registry["relays"][0]["inflight_job"] = None
            relay.atomic_json(relay.registry_path(state), registry)
            self.assertIn("restored:thread-1:job-1", relay.reconcile(state)["actions"])
            manifest = json.loads(Path(job["manifest_path"]).read_text()); manifest.update({"status":"complete","completed_at":relay.now()})
            relay.atomic_json(Path(job["manifest_path"]), manifest)
            self.assertIn("released:thread-1:job-1", relay.reconcile(state)["actions"])

    def test_registry_lock_rejects_competing_writer(self):
        with tempfile.TemporaryDirectory() as directory:
            state = Path(directory) / "state"
            with relay.state_lock(state):
                with self.assertRaises(TimeoutError):
                    with relay.state_lock(state, timeout=0.05):
                        pass

    def test_request_id_cannot_escape_and_files_are_private(self):
        with tempfile.TemporaryDirectory() as directory:
            root, state = Path(directory), Path(directory) / "state"; (root / "README.md").write_text("# Demo\n")
            with self.assertRaisesRegex(ValueError, "request_id"):
                relay.create_job("code_explorer", self.packet(root), state, "../escape")
            job = relay.create_job("code_explorer", self.packet(root), state, "job-safe")
            self.assertEqual(Path(job["context_path"]).stat().st_mode & 0o777, 0o600)
            self.assertEqual(Path(job["receipt_path"]).stat().st_mode & 0o777, 0o600)
            self.assertEqual(Path(job["context_path"]).parent.stat().st_mode & 0o777, 0o700)

    def test_job_uses_hashed_prompt_refs_and_minimal_control(self):
        with tempfile.TemporaryDirectory() as directory:
            root, state = Path(directory), Path(directory) / "state"; (root / "README.md").write_text("# Demo\n")
            job = relay.create_job("code_explorer", self.packet(root), state, "job-1")
            context = json.loads(Path(job["context_path"]).read_text())
            self.assertEqual(context["schema_version"], 3)
            self.assertIn("sha256", context["role_prompt"])
            self.assertNotIn("Inspect the README title", job["control_message"])
            self.assertLess(job["estimated_control_tokens"], 200)

    def test_final_candidate_job_carries_quality_gate(self):
        with tempfile.TemporaryDirectory() as directory:
            root, state = Path(directory), Path(directory) / "state"; (root / "README.md").write_text("# Demo\n")
            job = relay.create_job("principal_system_architect", self.packet(root), state, "job-quality")
            context = json.loads(Path(job["context_path"]).read_text())
            self.assertIn("critical_sources_rechecked", context["quality_gate"])
            self.assertIn("parent_acceptance_required", context["quality_gate"])

    def test_single_flight_lease_finish_and_strict_receipt(self):
        with tempfile.TemporaryDirectory() as directory:
            root, state = Path(directory), Path(directory) / "state"; (root / "README.md").write_text("# Demo\n")
            self.active(root, state)
            first = relay.create_job("code_explorer", self.packet(root), state, "job-1")
            second = relay.create_job("code_explorer", self.packet(root), state, "job-2")
            relay.claim_job("job-1", "thread-1", "agent-1", state)
            with self.assertRaisesRegex(ValueError, "available"):
                relay.claim_job("job-2", "thread-1", "agent-2", state)
            Path(first["result_path"]).write_text("role_id: code_explorer\nanswer: Demo\n")
            receipt = {"validation_status": "passed", "result_path": first["result_path"],
                       "status": "complete", "request_id": "job-1"}
            finished = relay.finish_job("job-1", receipt, {"model": "gpt-5.6-terra", "reasoning_effort": "medium"}, state)
            self.assertEqual(finished["status"], "complete")
            self.assertIsNone(relay.active_relay(self.pool(root), state)["inflight_job"])

    def test_same_job_cannot_be_claimed_by_two_relays(self):
        with tempfile.TemporaryDirectory() as directory:
            root, state = Path(directory), Path(directory) / "state"; (root / "README.md").write_text("# Demo\n")
            relay.register(self.pool(root), "candidate-1", root=state)
            relay.register(self.pool(root), "candidate-2", root=state)
            relay.create_job("code_explorer", self.packet(root), state, "verify-job", verification=True)
            barrier, outcomes = threading.Barrier(2), []
            def claim(thread_id):
                barrier.wait()
                try:
                    relay.claim_job("verify-job", thread_id, root=state)
                    outcomes.append("claimed")
                except ValueError:
                    outcomes.append("rejected")
            workers = [threading.Thread(target=claim, args=(name,)) for name in ("candidate-1", "candidate-2")]
            for worker in workers: worker.start()
            for worker in workers: worker.join()
            self.assertCountEqual(outcomes, ["claimed", "rejected"])
            registry = relay.load_registry(state)
            self.assertEqual(sum(item["inflight_job"] == "verify-job" for item in registry["relays"]), 1)

    def test_job_runtime_and_authority_are_enforced(self):
        with tempfile.TemporaryDirectory() as directory:
            root, state = Path(directory), Path(directory) / "state"; (root / "README.md").write_text("# Demo\n")
            packet = self.packet(root); packet["write_authority"] = "bounded"
            job = relay.create_job("principal_system_architect", packet, state, "expert-job")
            context = json.loads(Path(job["context_path"]).read_text())
            self.assertEqual(context["authority"]["write_authority"], "none")
            self.active(root, state)
            override = {"model": "gpt-5.6-sol", "reasoning_effort": "high", "agent_type": "default"}
            relay.create_job("code_explorer", self.packet(root), state, "sol-job",
                             selected_runtime=override, runtime_reason="critical judgment")
            with self.assertRaisesRegex(ValueError, "runtime does not match"):
                relay.claim_job("sol-job", "thread-1", root=state)

    def test_expired_lease_is_released(self):
        with tempfile.TemporaryDirectory() as directory:
            root, state = Path(directory), Path(directory) / "state"; (root / "README.md").write_text("# Demo\n")
            self.active(root, state); relay.create_job("code_explorer", self.packet(root), state, "job-1")
            relay.claim_job("job-1", "thread-1", root=state, lease_seconds=-1)
            self.assertEqual(relay.expire_leases(state), ["job-1"])
            self.assertIsNone(relay.active_relay(self.pool(root), state)["inflight_job"])

    def test_cleanup_is_dry_run_by_default(self):
        with tempfile.TemporaryDirectory() as directory:
            root, state = Path(directory), Path(directory) / "state"; (root / "README.md").write_text("# Demo\n")
            job = relay.create_job("code_explorer", self.packet(root), state, "job-old")
            manifest = json.loads(Path(job["manifest_path"]).read_text()); manifest.update({
                "status": "complete", "completed_at": "2020-01-01T00:00:00+00:00"})
            relay.atomic_json(Path(job["manifest_path"]), manifest)
            self.assertEqual(relay.cleanup(state), ["job-old"])
            self.assertTrue(Path(job["manifest_path"]).exists())
            relay.cleanup(state, apply=True)
            self.assertFalse(Path(job["manifest_path"]).exists())

    def test_relay_manager_loads_as_external_module(self):
        script = ROOT / "skills" / "task-orchestrator" / "scripts" / "relay_manager.py"
        probe = subprocess.run([sys.executable, "-c",
             "import importlib.util,sys; p=sys.argv[1]; s=importlib.util.spec_from_file_location('relay_probe',p); "
             "m=importlib.util.module_from_spec(s); s.loader.exec_module(m); assert m.SCHEMA_VERSION == 2",
             str(script)], text=True, capture_output=True)
        self.assertEqual(probe.returncode, 0, probe.stderr)


class ContrastTests(unittest.TestCase):
    def brief(self):
        return {"decision": "Choose product direction", "user_problem": "Workflow is unclear",
                "target_audience": "existing users", "current_product": "bounded prototype",
                "evidence": ["README.md"], "constraints": ["no scope expansion"],
                "confirmed_decisions": [], "open_questions": ["which promise matters"],
                "non_goals": ["implementation"], "candidate_options": ["focus", "expand"],
                "acceptance_criteria": ["one product and architecture decision"]}

    def test_expert_contrast_requires_independent_positions_before_decision(self):
        with tempfile.TemporaryDirectory() as directory:
            state = Path(directory)
            manifest = panel_manager.create_panel("product_architecture", self.brief(), state, "panel-1")
            self.assertEqual([item["role_id"] for item in manifest["positions"]],
                             ["product_visionary", "principal_system_architect"])
            self.assertEqual(manifest["contrast_mode"], "expert_perspective")
            with self.assertRaisesRegex(ValueError, "incomplete"):
                panel_manager.finish_panel("panel-1", state)
            for item in manifest["positions"]:
                Path(item["result_path"]).write_text(f"{item['role_id']}: independent position\n")
                updated = panel_manager.record_position("panel-1", item["position_id"], state)
            self.assertEqual(updated["status"], "positions_sealed")
            updated = panel_manager.record_conflicts("panel-1", [{"question": "focus or expand",
                "positions": ["focus", "expand"], "shared_facts": ["prototype"],
                "decision_needed": "choose one promise"}], state)
            self.assertEqual(updated["status"], "synthesis_ready")
            Path(updated["decision_path"]).write_text("Final decision with tradeoffs and validation.\n")
            self.assertEqual(panel_manager.finish_panel("panel-1", state)["status"], "complete")

    def test_solution_contrast_allows_same_role_with_unique_positions(self):
        with tempfile.TemporaryDirectory() as directory:
            specs = [
                {"position_id": "option-a", "role_id": "principal_system_architect", "prompt_lens": "minimal migration"},
                {"position_id": "option-b", "role_id": "principal_system_architect", "prompt_lens": "clean boundary"},
            ]
            manifest = contrast_manager.create_contrast(
                "solution", self.brief(), specs, state=Path(directory), run_id="solution-1")
            self.assertEqual([item["role_id"] for item in manifest["positions"]],
                             ["principal_system_architect"] * 2)
            self.assertEqual({item["position_id"] for item in manifest["positions"]}, {"option-a", "option-b"})

    def test_contrast_rejects_changed_sealed_position_and_invalid_brief(self):
        with tempfile.TemporaryDirectory() as directory:
            state = Path(directory)
            with self.assertRaisesRegex(ValueError, "missing contrast brief"):
                panel_manager.create_panel("product_architecture", {}, state, "bad-panel")
            self.assertFalse((state / "contrasts" / "bad-panel").exists())
            manifest = panel_manager.create_panel("product_architecture", self.brief(), state, "panel-2")
            for item in manifest["positions"]:
                Path(item["result_path"]).write_text(f"{item['role_id']}: position\n")
                sealed = panel_manager.record_position("panel-2", item["position_id"], state)
            changed = Path(sealed["positions"][0]["result_path"])
            changed.chmod(0o600); changed.write_text("changed after sealing\n")
            with self.assertRaisesRegex(ValueError, "sealed contrast position changed"):
                panel_manager.record_conflicts("panel-2", [], state)

    def test_contrast_rejects_path_escape_and_unauthorized_third_position(self):
        with tempfile.TemporaryDirectory() as directory:
            with self.assertRaisesRegex(ValueError, "run_id"):
                panel_manager.create_panel("product_architecture", self.brief(), Path(directory), "../panel")
            with self.assertRaisesRegex(ValueError, "explicit authorization"):
                panel_manager.create_panel("full_product_direction", self.brief(), Path(directory), "panel-3")


class RepositoryValidationTests(unittest.TestCase):
    def test_repository_contract(self):
        validator.validate(ROOT)

    def test_falsifiable_design_loop_is_explicit_only(self):
        skill = (ROOT / "skills" / "falsifiable-design-loop" / "SKILL.md").read_text()
        yaml = (ROOT / "skills" / "falsifiable-design-loop" / "agents" / "openai.yaml").read_text()
        self.assertIn("Do not activate it from topic similarity alone", skill)
        self.assertIn("allow_implicit_invocation: false", yaml)


class InstallerTests(unittest.TestCase):
    def test_install_preflight_preserves_unmanaged_target_and_accepts_default_depth(self):
        with tempfile.TemporaryDirectory() as directory:
            home = Path(directory); target = home / "skills" / "task-orchestrator"
            target.mkdir(parents=True); (target / "SKILL.md").write_text("user owned\n")
            with self.assertRaisesRegex(ValueError, "unmanaged targets"):
                installer.install(ROOT, home)
            self.assertEqual((target / "SKILL.md").read_text(), "user owned\n")
            self.assertFalse(installer.manifest_path(home).exists())

    def test_install_can_explicitly_adopt_existing_skill_with_backup(self):
        with tempfile.TemporaryDirectory() as directory:
            home = Path(directory); target = home / "skills" / "falsifiable-design-loop"
            target.mkdir(parents=True); (target / "SKILL.md").write_text("user owned\n")
            installer.install(ROOT, home, adopt_existing=True)
            backups = list((home / "skill-installations" / "backups").glob("adopted-*/skills/falsifiable-design-loop/SKILL.md"))
            self.assertEqual(len(backups), 1)
            self.assertEqual(backups[0].read_text(), "user owned\n")
            self.assertIn("Explicit-only", (target / "SKILL.md").read_text())

    def test_install_uninstall_restore_preserves_unowned(self):
        with tempfile.TemporaryDirectory() as directory:
            home = Path(directory)
            (home / "agents").mkdir()
            (home / "agents" / "user.toml").write_text("name='user'\n")
            (home / "config.toml").write_text("[agents]\nmax_depth = 1\n")
            installer.install(ROOT, home)
            installer.check(ROOT, home)
            installer.uninstall(home)
            installer.check_uninstalled(home)
            state = installer.read_manifest(home)
            backup = Path(state["backup_path"])
            self.assertTrue((home / "agents" / "user.toml").exists())
            installer.restore(home, backup)
            installer.check(ROOT, home)
            self.assertTrue((home / "agents" / "user.toml").exists())

    def test_uninstall_rejects_modified_managed_file(self):
        with tempfile.TemporaryDirectory() as directory:
            home = Path(directory)
            (home / "config.toml").write_text("[agents]\nmax_depth = 1\n")
            installer.install(ROOT, home)
            target = home / "skills" / "task-orchestrator" / "SKILL.md"
            target.write_text(target.read_text() + "changed\n")
            with self.assertRaisesRegex(ValueError, "modified managed skill"):
                installer.uninstall(home)

    def test_installed_resolver_carries_offline_toml_fallback(self):
        with tempfile.TemporaryDirectory() as directory:
            home = Path(directory)
            (home / "config.toml").write_text("[agents]\nmax_depth = 1\n")
            installer.install(ROOT, home)
            scripts = home / "skills" / "task-orchestrator" / "scripts"
            self.assertTrue((scripts / "_vendor" / "tomli" / "LICENSE").is_file())
            import_probe = subprocess.run(
                [sys.executable, "-c",
                 "import sys; sys.path.insert(0, sys.argv[1]); from _vendor import tomli; "
                 "assert tomli.loads('value = 1')['value'] == 1", str(scripts)],
                text=True, capture_output=True,
            )
            self.assertEqual(import_probe.returncode, 0, import_probe.stderr)
            resolver_probe = subprocess.run(
                [sys.executable, str(scripts / "resolve_role.py"), "evidence_extractor", "--without-prompt"],
                text=True, capture_output=True,
            )
            self.assertEqual(resolver_probe.returncode, 0, resolver_probe.stderr)
            self.assertEqual(json.loads(resolver_probe.stdout)["role_id"], "evidence_extractor")


if __name__ == "__main__":
    unittest.main()
