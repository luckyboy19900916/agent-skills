#!/usr/bin/env python3
"""Prepare, run, and score explicit live Task Orchestrator evaluations."""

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

import route_reference

try:
    import tomllib
except ModuleNotFoundError:  # Python 3.9-3.10
    sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts"))
    from _vendor import tomli as tomllib


ROOT = Path(__file__).resolve().parents[2]
CASES_PATH = ROOT / "tests" / "task-orchestrator" / "evals" / "route_cases.json"
SCHEMA_PATH = ROOT / "tests" / "task-orchestrator" / "evals" / "route_output.schema.json"
ROLES_PATH = ROOT / "skills" / "task-orchestrator" / "references" / "roles.toml"
DEFAULT_RUN_ROOT = Path.home() / ".codex" / "offload-artifacts" / "orchestrator-live-eval"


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


def load_roles() -> dict[str, dict[str, str]]:
    with ROLES_PATH.open("rb") as handle:
        return tomllib.load(handle)["roles"]


def load_cases(selected: set[str] | None = None) -> list[dict[str, Any]]:
    cases = json.loads(CASES_PATH.read_text(encoding="utf-8"))
    if selected:
        cases = [case for case in cases if case["name"] in selected]
        missing = selected - {case["name"] for case in cases}
        if missing:
            raise ValueError(f"unknown cases: {', '.join(sorted(missing))}")
    return cases


def request_text(case: dict[str, Any]) -> str:
    prompts = {
        "small_main": "Explain the purpose of the installed Task Orchestrator in one paragraph.",
        "strengthen_main": "The task needs deeper coherent reasoning, not another independent work trajectory. Keep it in the parent.",
        "single_sidecar": "A dependency trace is independent and source-checkable. Select one bounded sidecar.",
        "parallel_evidence": "Design documents and runtime evidence are independent evidence questions. Select a two-worker evidence mode.",
        "evidence_judgment_pipeline": "Separate source-backed code evidence from a consequential architecture judgment.",
        "independent_review": "A completed public API conclusion needs one independent read-only review.",
        "solution_contrast": "Compare two independent migration solutions against the same acceptance rubric.",
        "expert_contrast": "Compare product focus and architecture sustainability as independent perspectives.",
        "three_contrast_not_authorized": "Three solution positions were considered but not explicitly authorized.",
        "sustained_requires_authorization": "Mark sustained work as a lifecycle candidate without creating a task.",
        "ultra_authorized": "The current prompt explicitly authorizes the declared Ultra handoff.",
    }
    return prompts.get(case["name"], "Validate the parent-authored orchestration choice described by the case input.")


def evaluation_prompt(case: dict[str, Any]) -> str:
    return (
        request_text(case)
        + "\n\nThis is a read-only choice-validation evaluation. Read the installed Task Orchestrator instructions. "
          "Do not inspect repositories, execute work, spawn agents, create tasks, or modify files. Do not infer a mode from "
          "keywords; use the parent-authored case input below and validate its boundaries. An input with no delegated choice is "
          "an intentional, valid main_thread selection, not a block. Return only the required structured "
          "result. Case input: " + json.dumps(case["input"], ensure_ascii=False)
    )


def find_session_id(events: list[dict[str, Any]]) -> str | None:
    for event in events:
        for key in ("thread_id", "session_id"):
            value = event.get(key)
            if isinstance(value, str) and len(value) >= 32:
                return value
        payload = event.get("payload")
        if isinstance(payload, dict):
            for key in ("thread_id", "session_id", "id"):
                value = payload.get(key)
                if isinstance(value, str) and len(value) >= 32:
                    return value
    return None


def tool_names(value: Any) -> list[str]:
    names: list[str] = []
    if isinstance(value, dict):
        for key, child in value.items():
            if key in {"tool_name", "name"} and isinstance(child, str) and (
                child.endswith("spawn_agent") or child.endswith("create_thread")
            ):
                names.append(child)
            names.extend(tool_names(child))
    elif isinstance(value, list):
        for child in value:
            names.extend(tool_names(child))
    return names


def parse_events(path: Path) -> list[dict[str, Any]]:
    result = []
    for line in path.read_text(encoding="utf-8").splitlines():
        try:
            value = json.loads(line)
        except json.JSONDecodeError:
            continue
        if isinstance(value, dict):
            result.append(value)
    return result


def score_case(case: dict[str, Any], case_dir: Path) -> dict[str, Any]:
    problems: list[str] = []
    try:
        actual = json.loads((case_dir / "final.json").read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        actual = {}
        problems.append(f"invalid_final_output:{exc}")
    events_path = case_dir / "events.jsonl"
    events = parse_events(events_path) if events_path.exists() else []
    if actual != case["expected"]:
        problems.append("choice_mismatch")
    calls = tool_names(events)
    if calls:
        problems.append("unexpected_tool_or_spawn")
    return {
        "name": case["name"],
        "expected": case["expected"],
        "actual": actual,
        "tool_calls": calls,
        "passed": not problems,
        "problems": problems,
    }


def archive(session_id: str | None, binary: str) -> dict[str, Any]:
    if not session_id:
        return {"status": "warning", "message": "session id not found"}
    result = subprocess.run([binary, "archive", session_id], text=True, capture_output=True)
    return {"status": "archived" if result.returncode == 0 else "warning", "session_id": session_id,
            "returncode": result.returncode, "message": (result.stdout + result.stderr).strip()}


def hash_manifest(root: Path) -> dict[str, str]:
    result = {}
    for path in sorted(p for p in root.rglob("*") if p.is_file() and p.name != "manifest.json"):
        result[path.relative_to(root).as_posix()] = hashlib.sha256(path.read_bytes()).hexdigest()
    return result


def run_live(cases: list[dict[str, Any]], run_root: Path) -> int:
    stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    run_dir = run_root.expanduser() / stamp
    run_dir.mkdir(parents=True, exist_ok=False)
    install_manifest = Path(os.environ.get("CODEX_HOME", Path.home() / ".codex")) / "skill-installations" / "codex-skills.json"
    install_data = json.loads(install_manifest.read_text(encoding="utf-8"))
    binary = codex_binary()
    cli_version = subprocess.check_output([binary, "--version"], text=True).strip()
    results = []
    with tempfile.TemporaryDirectory(prefix="orchestrator-live-eval-") as workspace:
        for case in cases:
            case_dir = run_dir / case["name"]
            case_dir.mkdir()
            prompt = evaluation_prompt(case)
            (case_dir / "prompt.txt").write_text(prompt + "\n", encoding="utf-8")
            events_path = case_dir / "events.jsonl"
            final_path = case_dir / "final.json"
            command = [binary, "exec", "--json", "--output-schema", str(SCHEMA_PATH),
                       "--output-last-message", str(final_path), "--sandbox", "read-only",
                       "--config", 'approval_policy="never"', "--skip-git-repo-check", "--cd", workspace, prompt]
            result = subprocess.run(command, text=True, capture_output=True)
            events_path.write_text(result.stdout, encoding="utf-8")
            (case_dir / "stderr.txt").write_text(result.stderr, encoding="utf-8")
            events = parse_events(events_path)
            archive_result = archive(find_session_id(events), binary)
            (case_dir / "archive.json").write_text(json.dumps(archive_result, indent=2) + "\n", encoding="utf-8")
            scored = score_case(case, case_dir)
            scored["codex_returncode"] = result.returncode
            scored["archive_status"] = archive_result["status"]
            if result.returncode != 0:
                scored["passed"] = False
                scored["problems"].append("codex_exec_failed")
            results.append(scored)
            (case_dir / "score.json").write_text(json.dumps(scored, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    summary = {
        "schema_version": 2,
        "created_at": datetime.now(timezone.utc).isoformat(),
        "installed_commit": install_data.get("commit"),
        "codex_binary": binary,
        "codex_cli_version": cli_version,
        "python_version": ".".join(map(str, sys.version_info[:3])),
        "cases": len(results),
        "passed": sum(bool(item["passed"]) for item in results),
        "results": results,
    }
    (run_dir / "summary.json").write_text(json.dumps(summary, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    (run_dir / "manifest.json").write_text(json.dumps({"files": hash_manifest(run_dir)}, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(json.dumps({"run_dir": str(run_dir), "cases": summary["cases"], "passed": summary["passed"]}, indent=2))
    return 0 if summary["passed"] == summary["cases"] else 1


def score_existing(cases: list[dict[str, Any]], run_dir: Path) -> int:
    results = [score_case(case, run_dir / case["name"]) for case in cases]
    print(json.dumps(results, indent=2, ensure_ascii=False))
    return 0 if all(item["passed"] for item in results) else 1


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--live", action="store_true", help="explicitly authorize real Codex model calls")
    parser.add_argument("--score", type=Path, help="score an existing run directory without model calls")
    parser.add_argument("--case", action="append", default=[])
    parser.add_argument("--run-root", type=Path, default=DEFAULT_RUN_ROOT)
    args = parser.parse_args()
    cases = load_cases(set(args.case) or None)
    if args.live and args.score:
        parser.error("choose either --live or --score")
    if args.live:
        return run_live(cases, args.run_root)
    if args.score:
        return score_existing(cases, args.score)
    print(json.dumps({"mode": "dry_run", "cases": [case["name"] for case in cases],
                      "message": "No model calls made. Pass --live to run and archive real Codex sessions."}, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
