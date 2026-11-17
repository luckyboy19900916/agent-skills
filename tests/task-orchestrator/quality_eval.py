#!/usr/bin/env python3
"""Validate repeated Task Orchestrator quality-comparison result bundles."""

from __future__ import annotations

import argparse
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
CASES_PATH = ROOT / "tests" / "task-orchestrator" / "evals" / "quality_cases.json"


def load_cases() -> list[dict]:
    return json.loads(CASES_PATH.read_text(encoding="utf-8"))


def score(run_root: Path) -> dict:
    problems = []
    results = []
    for case in load_cases():
        for variant in case["variants"]:
            path = run_root / case["name"] / variant / "result.json"
            try:
                value = json.loads(path.read_text(encoding="utf-8"))
            except (OSError, json.JSONDecodeError) as exc:
                problems.append(f"{case['name']}:{variant}:invalid_result:{exc}")
                continue
            missing = [metric for metric in case["required_metrics"] if metric not in value]
            if missing:
                problems.append(f"{case['name']}:{variant}:missing_metrics:{','.join(missing)}")
                continue
            if any(not isinstance(value[metric], (int, float)) or value[metric] < 0
                   for metric in case["required_metrics"]):
                problems.append(f"{case['name']}:{variant}:invalid_metric")
                continue
            results.append({"case": case["name"], "variant": variant, **value})
    return {
        "status": "complete" if not problems else "incomplete",
        "comparison_claim_allowed": not problems and bool(results),
        "results": results,
        "problems": problems,
        "note": "A smoke run proves harness execution only; repeated runs are required for quality claims.",
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--score", type=Path)
    args = parser.parse_args()
    if not args.score:
        print(json.dumps({
            "mode": "dry_run",
            "cases": load_cases(),
            "message": "Provide --score RUN_ROOT after collecting all three variants.",
        }, indent=2, ensure_ascii=False))
        return 0
    result = score(args.score)
    print(json.dumps(result, indent=2, ensure_ascii=False))
    return 0 if result["status"] == "complete" else 1


if __name__ == "__main__":
    raise SystemExit(main())
