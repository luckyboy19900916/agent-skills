#!/usr/bin/env python3
"""Validate repeated Task Orchestrator quality-comparison result bundles."""

from __future__ import annotations

import argparse
import hashlib
import json
import math
import re
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
CASES_PATH = ROOT / "tests" / "task-orchestrator" / "evals" / "quality_cases.json"
CONTROL_FIELDS = ("model", "reasoning_effort", "budget", "fixture_sha256")


def load_cases() -> list[dict]:
    return json.loads(CASES_PATH.read_text(encoding="utf-8"))


def read_metrics(path: Path, required: list[str]) -> dict:
    value = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(value, dict):
        raise ValueError("result must be an object")
    for key in required:
        metric = value.get(key)
        if type(metric) not in (int, float) or metric < 0 or (type(metric) is float and not math.isfinite(metric)):
            raise ValueError(f"missing or invalid metric {key}")
    return value


def verified_artifact(directory: Path, item: object) -> tuple[Path, str]:
    if not isinstance(item, dict) or not isinstance(item.get("path"), str):
        raise ValueError("artifact requires a path and sha256")
    relative = Path(item["path"])
    target = (directory / relative).resolve()
    if relative.is_absolute() or not target.is_relative_to(directory.resolve()) or not target.is_file():
        raise ValueError("artifact must be a local file in its run directory")
    if target == (directory / "result.json").resolve() or not target.stat().st_size:
        raise ValueError("artifact is the result file or is empty")
    hasher = hashlib.sha256()
    with target.open("rb") as source:
        for block in iter(lambda: source.read(65536), b""):
            hasher.update(block)
    digest = hasher.hexdigest()
    if item.get("sha256") != digest:
        raise ValueError("artifact sha256 mismatch")
    return target, digest


def verify_session(trace: Path, run_id: str) -> None:
    started = False
    completed = False
    with trace.open(encoding="utf-8") as source:
        for line in source:
            if not line.strip():
                continue
            event = json.loads(line)
            if not isinstance(event, dict):
                raise ValueError("trace events must be JSON objects")
            kind = event.get("type")
            if kind in ("thread.started", "run.started"):
                if started or event.get("thread_id", event.get("run_id")) != run_id:
                    raise ValueError("trace does not identify exactly one matching session")
                started = True
            elif kind in ("turn.started", "turn.failed", "error", "run.failed"):
                completed = False
            elif kind in ("turn.completed", "run.completed"):
                if not started or (kind == "run.completed" and event.get("run_id") != run_id):
                    raise ValueError("completion without matching session")
                completed = True
    if not completed:
        raise ValueError("trace has no completed session")


def run_evidence(value: dict, directory: Path) -> tuple[str, str, tuple]:
    run_id = value.get("run_id")
    if not isinstance(run_id, str) or not run_id.strip():
        raise ValueError("run_id is missing")
    controls = value.get("controls")
    if not isinstance(controls, dict) or not all(isinstance(controls.get(k), str) and controls[k].strip() for k in CONTROL_FIELDS):
        raise ValueError("model, reasoning_effort, budget and fixture_sha256 are required")
    if not re.fullmatch("[0-9a-f]{64}", controls["fixture_sha256"]):
        raise ValueError("invalid fixture_sha256")
    if not value["wall_seconds"] or not value["total_tokens"]:
        raise ValueError("live runs require positive time and token counts")
    trace_path, trace = verified_artifact(directory, value.get("trace"))
    _, output = verified_artifact(directory, value.get("output"))
    verify_session(trace_path, run_id)
    if trace == output:
        raise ValueError("trace and output must be separate evidence")
    return run_id, trace, tuple(controls[k] for k in CONTROL_FIELDS)


def score(run_root: Path) -> dict:
    problems, evidence_problems, pairing_problems, results = [], [], [], []
    run_ids, traces = set(), set()
    for case in load_cases():
        paired = {}
        for variant in case["variants"]:
            folder = run_root / case["name"] / variant
            legacy = folder / "result.json"
            directories = sorted(p for p in folder.iterdir() if p.is_dir()) if folder.is_dir() else []
            if legacy.is_file() and directories:
                problems.append(f"{case['name']}:{variant}:mixed legacy and repeated layout")
            paths = [d / "result.json" for d in directories] if directories else [legacy]
            pairs = paired[variant] = {}
            for path in paths:
                repeat = path.parent.name if directories else None
                label = f"{case['name']}:{variant}:{repeat or 'legacy'}"
                try:
                    value = read_metrics(path, case["required_metrics"])
                except (OSError, ValueError) as exc:
                    problems.append(f"{label}:{exc}")
                    continue
                results.append({**value, "case": case["name"], "variant": variant, "repeat": repeat})
                if repeat is None:
                    evidence_problems.append(f"{label}:single legacy result")
                    continue
                try:
                    run_id, trace, controls = run_evidence(value, path.parent)
                    if run_id in run_ids or trace in traces:
                        raise ValueError("reused run_id or trace")
                    run_ids.add(run_id)
                    traces.add(trace)
                    pairs[repeat] = controls
                except (OSError, ValueError, RuntimeError) as exc:
                    evidence_problems.append(f"{label}:{exc}")
        reference = paired[case["variants"][0]]
        if len(reference) < 2 or any(pairs != reference for pairs in paired.values()):
            pairing_problems.append(f"{case['name']}:need at least two matched repeats with identical controls across variants")
    evidence_verified = bool(results) and not problems and not evidence_problems
    return {
        "status": "incomplete" if problems else "complete",
        "evidence_verified": evidence_verified,
        "comparison_claim_allowed": evidence_verified and not pairing_problems,
        "results": results,
        "problems": problems,
        "evidence_problems": evidence_problems,
        "pairing_problems": pairing_problems,
        "note": "Eligibility permits a descriptive comparison of the supplied runs. Independence, scoring validity and superiority require review.",
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--score", type=Path)
    parser.add_argument("--require-comparison", action="store_true", help="fail unless the paired evidence gate passes")
    args = parser.parse_args()
    if not args.score:
        if args.require_comparison:
            parser.error("--require-comparison requires --score")
        print(json.dumps({"mode": "dry_run", "cases": load_cases(),
                          "message": "Provide --score RUN_ROOT after collecting all three variants."}, indent=2, ensure_ascii=False))
        return 0
    result = score(args.score)
    print(json.dumps(result, indent=2, ensure_ascii=False))
    if args.require_comparison:
        return 0 if result["comparison_claim_allowed"] else 1
    return 0 if result["status"] == "complete" else 1


if __name__ == "__main__":
    raise SystemExit(main())
