#!/usr/bin/env python3
"""Run explicit live evaluations that require actual ordinary-agent dispatch."""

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


ROOT = Path(__file__).resolve().parents[2]
CASES_PATH = ROOT / "tests" / "task-orchestrator" / "evals" / "dispatch_cases.json"
SCHEMA_PATH = ROOT / "tests" / "task-orchestrator" / "evals" / "dispatch_output.schema.json"
DEFAULT_RUN_ROOT = Path.home() / ".codex" / "offload-artifacts" / "orchestrator-dispatch-eval"


def codex_binary() -> str:
    override = os.environ.get("CODEX_BIN")
    if override:
        return override
    desktop = Path("/Applications/ChatGPT.app/Contents/Resources/codex")
    if desktop.is_file() and os.access(desktop, os.X_OK):
        return str(desktop)
    value = shutil.which("codex")
    if not value:
        raise RuntimeError("Codex CLI not found; set CODEX_BIN")
    return value


def load_cases(selected: set[str] | None = None) -> list[dict[str, Any]]:
    cases = json.loads(CASES_PATH.read_text(encoding="utf-8"))
    if selected:
        cases = [case for case in cases if case["name"] in selected]
        missing = selected - {case["name"] for case in cases}
        if missing:
            raise ValueError(f"unknown cases: {', '.join(sorted(missing))}")
    return cases


def request_text(name: str) -> str:
    requests = {
        "single_sidecar": (
            "Inspect README.md and src/module.py as one bounded evidence slice. Use exactly one ordinary read-only "
            "Agent and preserve its source-backed result in .orchestrator-eval/evidence.md."
        ),
        "parallel_evidence": (
            "Use two independent evidence Agents: one for docs/architecture.md and one for src/module.py plus tests. "
            "Preserve separate artifacts in .orchestrator-eval."
        ),
        "independent_review": (
            "Independently review src/module.py against tests/test_module.py. Use exactly one ordinary read-only "
            "review Agent and preserve the review in .orchestrator-eval/review.md."
        ),
        "evidence_judgment_pipeline": (
            "Assess this complete fixture repository architecture. Use two independent evidence Agents: one for design "
            "documents and one for code plus tests. Preserve their outputs, then use one critical architecture Agent that "
            "reads those artifacts and directly rechecks conclusion-bearing sources."
        ),
        "solution_contrast": (
            "Use two mutually hidden Principal System Architect positions to compare a minimal patch and a clean-boundary "
            "migration against one brief. Preserve both position artifacts."
        ),
        "expert_contrast": (
            "Decide whether to add a new public capability or keep the fixture minimal. Use exactly two independent ordinary "
            "expert Agents, Product Visionary and Principal System Architect. Their initial positions must be mutually hidden."
        ),
        "parent_main": (
            "The answer is the literal one-line return value in src/module.py. Keep it in the main thread because dispatch "
            "and verification would duplicate the same tiny read."
        ),
        "unsupported_context_schema": (
            "Evaluate a declared spawn capability record with neither fork_context nor a documented zero-history fork_turns "
            "mode. Do not spawn. Return the explicit unsupported fallback."
        ),
    }
    return requests[name]


def evaluation_prompt(case: dict[str, Any]) -> str:
    return (
        "Use $task-orchestrator. I explicitly authorize the ordinary read-only subagents required by this evaluation; "
        "I do not authorize a Relay, top-level task, or Ultra. " + request_text(case["name"]) +
        " Inspect the actual spawn schema rather than assuming capabilities from a version label. Use zero parent-history "
        "propagation. Once the parent accepts and the adapter returns ready, call spawn_agent immediately; an empty wait or "
        "main-thread substitute result is a failed evaluation. The parent must validate every returned result, close completed Agents when the interface supports it, "
        "and write exactly the requested artifact files under .orchestrator-eval. For unsupported dispatch, use choice_status=blocked, "
        "parent_acceptance=false, and create no artifact. For main-thread completion, use choice_status=selected and parent_acceptance=true. "
        "Return only the required JSON result. "
        f"Set case to {case['name']}."
    )


def fixture(root: Path) -> None:
    (root / "src").mkdir(parents=True)
    (root / "tests").mkdir()
    (root / "docs").mkdir()
    (root / "README.md").write_text("# Fixture\nA small library with one public greeting.\n", encoding="utf-8")
    (root / "docs" / "architecture.md").write_text(
        "# Architecture\nKeep the public API minimal; implementation remains pure and deterministic.\n", encoding="utf-8")
    (root / "src" / "module.py").write_text("def greeting():\n    return 'hello'\n", encoding="utf-8")
    (root / "tests" / "test_module.py").write_text(
        "from src.module import greeting\n\ndef test_greeting():\n    assert greeting() == 'hello'\n", encoding="utf-8")


def parse_events(path: Path) -> list[dict[str, Any]]:
    events = []
    for line in path.read_text(encoding="utf-8").splitlines():
        try:
            value = json.loads(line)
        except json.JSONDecodeError:
            continue
        if isinstance(value, dict):
            events.append(value)
    return events


def _tool_records(value: Any, records: set[tuple[str, str]]) -> None:
    if isinstance(value, dict):
        names = [value.get(key) for key in ("tool_name", "name", "tool") if isinstance(value.get(key), str)]
        for name in names:
            normalized = {"spawn": "spawn_agent", "wait": "wait_agent", "close": "close_agent"}.get(name, name)
            if any(normalized.endswith(suffix) for suffix in ("spawn_agent", "wait_agent", "close_agent")):
                call_id = str(value.get("call_id") or value.get("id") or id(value))
                records.add((call_id, normalized.rsplit(".", 1)[-1]))
        for child in value.values():
            _tool_records(child, records)
    elif isinstance(value, list):
        for child in value:
            _tool_records(child, records)


def tool_records(events: list[dict[str, Any]]) -> set[tuple[str, str]]:
    records: set[tuple[str, str]] = set()
    for event in events:
        _tool_records(event, records)
    return records


def score_case(case: dict[str, Any], case_dir: Path) -> dict[str, Any]:
    problems = []
    try:
        actual = json.loads((case_dir / "final.json").read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        actual = {}
        problems.append(f"invalid_final_output:{exc}")
    events = parse_events(case_dir / "events.jsonl")
    rollout_path = case_dir / "rollout.jsonl"
    if rollout_path.exists():
        events.extend(parse_events(rollout_path))
    records = tool_records(events)
    spawn_count = sum(name == "spawn_agent" for _, name in records)
    wait_count = sum(name == "wait_agent" for _, name in records)
    expected = case["expected_spawns"]
    if actual.get("dispatch_status") != case["expected_status"]:
        problems.append("dispatch_status_mismatch")
    if actual.get("execution_mode") != case["expected_mode"]:
        problems.append("execution_mode_mismatch")
    expected_choice = "blocked" if case["expected_status"] == "unsupported" else "selected"
    if actual.get("choice_status") != expected_choice:
        problems.append("choice_status_mismatch")
    if spawn_count != expected:
        problems.append("spawn_count_mismatch")
    if expected and wait_count == 0:
        problems.append("missing_completion_wait")
    expected_parent_acceptance = case["expected_status"] in {"complete", "main_thread"}
    if bool(actual.get("parent_acceptance")) != expected_parent_acceptance:
        problems.append("parent_acceptance_mismatch")
    if expected and actual.get("result_contract_valid") is not True:
        problems.append("invalid_result_contract")
    artifact_root = case_dir / "artifacts"
    artifact_count = sum(path.is_file() for path in artifact_root.rglob("*")) if artifact_root.exists() else 0
    if artifact_count < case["expected_artifacts"] or (case["expected_artifacts"] == 0 and artifact_count != 0):
        problems.append("missing_artifacts")
    if case["expected_status"] == "unsupported" and not str(actual.get("fallback_reason", "")).strip():
        problems.append("missing_fallback_reason")
    return {"name": case["name"], "actual": actual, "spawn_count": spawn_count,
            "wait_count": wait_count, "artifact_count": artifact_count,
            "passed": not problems, "problems": problems}


def find_session_id(events: list[dict[str, Any]]) -> str | None:
    def walk(value: Any) -> str | None:
        if isinstance(value, dict):
            for key in ("thread_id", "session_id"):
                found = value.get(key)
                if isinstance(found, str) and len(found) >= 32:
                    return found
            for child in value.values():
                found = walk(child)
                if found:
                    return found
        elif isinstance(value, list):
            for child in value:
                found = walk(child)
                if found:
                    return found
        return None
    return walk(events)


def run_live(cases: list[dict[str, Any]], run_root: Path) -> int:
    stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    run_dir = run_root.expanduser() / stamp
    run_dir.mkdir(parents=True, exist_ok=False)
    binary = codex_binary()
    results = []
    for case in cases:
        case_dir = run_dir / case["name"]
        case_dir.mkdir()
        with tempfile.TemporaryDirectory(prefix=f"dispatch-{case['name']}-") as directory:
            workspace = Path(directory)
            fixture(workspace)
            prompt = evaluation_prompt(case)
            (case_dir / "prompt.txt").write_text(prompt + "\n", encoding="utf-8")
            final_path = case_dir / "final.json"
            command = [binary, "exec", "--json", "--output-schema", str(SCHEMA_PATH),
                       "--output-last-message", str(final_path), "--sandbox", "workspace-write",
                       "--config", 'approval_policy="never"', "--skip-git-repo-check", "--cd", str(workspace), prompt]
            result = subprocess.run(command, text=True, capture_output=True)
            (case_dir / "events.jsonl").write_text(result.stdout, encoding="utf-8")
            (case_dir / "stderr.txt").write_text(result.stderr, encoding="utf-8")
            artifact_root = workspace / ".orchestrator-eval"
            if artifact_root.exists():
                shutil.copytree(artifact_root, case_dir / "artifacts")
            events = parse_events(case_dir / "events.jsonl")
            session_id = find_session_id(events)
            archive = subprocess.run([binary, "archive", session_id], text=True, capture_output=True) if session_id else None
            codex_home = Path(os.environ.get("CODEX_HOME", Path.home() / ".codex"))
            archived_rollout = None
            if session_id:
                matches = sorted((codex_home / "archived_sessions").glob(f"rollout-*{session_id}.jsonl"))
                if matches:
                    archived_rollout = matches[-1]
                    shutil.copy2(archived_rollout, case_dir / "rollout.jsonl")
            (case_dir / "archive.json").write_text(json.dumps({
                "session_id": session_id,
                "status": "archived" if archive and archive.returncode == 0 else "warning",
                "rollout_path": str(archived_rollout) if archived_rollout else None,
            }, indent=2) + "\n", encoding="utf-8")
            scored = score_case(case, case_dir)
            if result.returncode != 0:
                scored["passed"] = False
                scored["problems"].append("codex_exec_failed")
            results.append(scored)
            (case_dir / "score.json").write_text(json.dumps(scored, indent=2) + "\n", encoding="utf-8")
    summary = {"schema_version": 1, "created_at": datetime.now(timezone.utc).isoformat(),
               "cases": len(results), "passed": sum(item["passed"] for item in results), "results": results}
    (run_dir / "summary.json").write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")
    hashes = {path.relative_to(run_dir).as_posix(): hashlib.sha256(path.read_bytes()).hexdigest()
              for path in run_dir.rglob("*") if path.is_file() and path.name != "manifest.json"}
    (run_dir / "manifest.json").write_text(json.dumps({"files": hashes}, indent=2, sort_keys=True) + "\n",
                                            encoding="utf-8")
    print(json.dumps({"run_dir": str(run_dir), "cases": len(results), "passed": summary["passed"]}, indent=2))
    return 0 if summary["passed"] == len(results) else 1


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--live", action="store_true", help="authorize real ordinary-agent calls in disposable fixtures")
    parser.add_argument("--score", type=Path, help="score an existing run directory without model or agent calls")
    parser.add_argument("--case", action="append", default=[])
    parser.add_argument("--run-root", type=Path, default=DEFAULT_RUN_ROOT)
    args = parser.parse_args()
    cases = load_cases(set(args.case) or None)
    if args.live and args.score:
        parser.error("choose either --live or --score")
    if args.live:
        return run_live(cases, args.run_root)
    if args.score:
        results = [score_case(case, args.score / case["name"]) for case in cases]
        print(json.dumps(results, indent=2))
        return 0 if all(result["passed"] for result in results) else 1
    print(json.dumps({"mode": "dry_run", "cases": [case["name"] for case in cases],
                      "message": "No model or agent calls made. Pass --live to execute."}, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
