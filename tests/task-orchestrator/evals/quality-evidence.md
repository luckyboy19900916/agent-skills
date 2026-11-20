# Comparing orchestrator runs

Use the cases, metrics, and variants in [quality_cases.json](quality_cases.json). Historical `CASE/VARIANT/result.json` files still report metric completeness. To evaluate repeated runs, put each result in `CASE/VARIANT/REPEAT/result.json`, for example `small_fix/no_skill/r1/result.json`. Keep only repeat directories directly below each variant. Run every variant for the same repeat IDs, with at least two per case. Keep the model version, reasoning effort, fixture, and budget fixed within each matched repeat. Record a common budget including the unit and fixed tool/time constraints. Count all participant usage, including subagents.

A repeated result includes the case's numeric metrics plus the following fields. Replace the placeholders with actual measured values and digests.

```json
{
  "correctness": 1, "coverage": 1, "wall_seconds": 9.2,
  "total_tokens": 1250, "duplicate_work": 0, "acceptance_cost": 0,
  "run_id": "<unique session ID>",
  "controls": {
    "model": "<model version>", "reasoning_effort": "medium",
    "budget": "<shared token/time/tool budget>",
    "fixture_sha256": "<sha256 of frozen task and starting inputs>"
  },
  "trace": {"path": "events.jsonl", "sha256": "<sha256 of the session trace>"},
  "output": {"path": "answer.txt", "sha256": "<sha256 of the actual deliverable>"}
}
```

```sh
python3 tests/task-orchestrator/quality_eval.py --score RUN_ROOT --require-comparison
```

Use a JSONL session trace. Codex exec emits `thread.started` (with `thread_id`) and `turn.completed`. An exporter for another runner can map its observed lifecycle events to `{"type":"run.started","run_id":"…"}` and `{"type":"run.completed","run_id":"…"}`, preserving the underlying event evidence for review. Export failures as `run.failed`. The scorer checks that the trace identifies the declared session and records completion. Never manufacture lifecycle events from self-reported scores.

The scorer verifies nonempty local evidence files against their hashes, rejects reused session IDs and trace bytes, and permits identical deliverables from separate runs. Live runs require measured positive wall time and token usage. Zero is valid for quality and defect metrics. Inspect `problems` for invalid metrics, `evidence_problems` for missing run evidence, and `pairing_problems` for unmatched repeats or controls. `evidence_verified` can pass for a single evidenced repeat even when comparison is ineligible. Without the strict flag, the exit code continues to report numeric completeness.

A passing gate permits describing the supplied runs. Review trace provenance, whether controls were actually applied, rubric judgments, sample size and uncertainty before drawing a conclusion about a workflow.
