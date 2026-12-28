import hashlib
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from quality_eval import load_cases, score


class QualityEvidenceTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)

    def make_runs(self, repeats=("r1", "r2")):
        paths = []
        for case in load_cases():
            for variant in case["variants"]:
                for repeat in repeats:
                    folder = self.root / case["name"] / variant
                    value = dict.fromkeys(case["required_metrics"], 0)
                    if repeat:
                        folder /= repeat
                    folder.mkdir(parents=True)
                    if repeat:
                        run_id = str(folder.relative_to(self.root))
                        value.update(run_id=run_id, wall_seconds=1, total_tokens=20, controls={
                            "model": "fixture-model-v1", "reasoning_effort": "medium",
                            "budget": "1000 tokens", "fixture_sha256": "0" * 64,
                        })
                        events = [{"type": "thread.started", "thread_id": run_id}, {"type": "turn.completed"}]
                        trace_bytes = "\n".join(json.dumps(e) for e in events).encode()
                        for kind, payload in (("trace", trace_bytes), ("output", b"same valid answer")):
                            (folder / kind).write_bytes(payload)
                            value[kind] = {"path": kind, "sha256": hashlib.sha256(payload).hexdigest()}
                    path = folder / "result.json"
                    path.write_text(json.dumps(value))
                    paths.append(path)
        return paths

    def test_legacy_numeric_smoke_remains_readable_but_strict_cli_fails(self):
        self.make_runs(repeats=(None,))
        result = score(self.root)
        self.assertEqual(len(result["results"]), 9)
        self.assertEqual(result["status"], "complete")
        self.assertFalse(result["comparison_claim_allowed"])
        command = [sys.executable, str(Path(__file__).with_name("quality_eval.py")), "--score", str(self.root)]
        self.assertEqual(subprocess.run(command, capture_output=True).returncode, 0)
        self.assertEqual(subprocess.run(command + ["--require-comparison"], capture_output=True).returncode, 1)

    def test_matched_repeats_allow_zero_scores_and_identical_outputs(self):
        self.make_runs()
        result = score(self.root)
        self.assertTrue(result["comparison_claim_allowed"], result)
        self.assertEqual(len(result["results"]), 18)

    def test_missing_or_tampered_evidence_blocks(self):
        p = self.make_runs()[0]
        (p.parent / "output").write_bytes(b"changed")
        self.assertFalse(score(self.root)["comparison_claim_allowed"])
        (p.parent / "output").unlink()
        self.assertFalse(score(self.root)["comparison_claim_allowed"])

    def test_single_repeat_is_insufficient(self):
        self.make_runs(repeats=("r1",))
        result = score(self.root)
        self.assertTrue(result["evidence_verified"])
        self.assertFalse(result["comparison_claim_allowed"])

    def test_unmatched_repeat_ids_block(self):
        p = self.make_runs()[0]
        p.parent.rename(p.parent.with_name("unmatched"))
        self.assertFalse(score(self.root)["comparison_claim_allowed"])

    def test_controls_and_independent_run_evidence(self):
        p, other, *_ = self.make_runs()
        initial, reused = json.loads(p.read_text()), json.loads(other.read_text())
        for changes in ({"controls": {**initial["controls"], "budget": "more"}},
                        {"run_id": reused["run_id"]}, {"total_tokens": 0}):
            with self.subTest(changes=changes):
                p.write_text(json.dumps({**initial, **changes}))
                self.assertFalse(score(self.root)["comparison_claim_allowed"])
        for events in ([{"type": "turn.completed"}],
                       [{"type": "thread.started", "thread_id": initial["run_id"]}],
                       [{"type": "thread.started", "thread_id": "some-other-run"}, {"type": "turn.completed"}]):
            raw = "\n".join(json.dumps(e) for e in events).encode()
            (p.parent / "trace").write_bytes(raw)
            p.write_text(json.dumps({**initial, "trace": {"path": "trace", "sha256": hashlib.sha256(raw).hexdigest()}}))
            self.assertFalse(score(self.root)["evidence_verified"])
        (p.parent / "trace").write_bytes((other.parent / "trace").read_bytes())
        p.write_text(json.dumps({**initial, "trace": reused["trace"]}))
        self.assertFalse(score(self.root)["comparison_claim_allowed"])

    def test_invalid_metrics_fail_cleanly(self):
        p = self.make_runs()[0]
        initial = json.loads(p.read_text())
        for value in ([], {**initial, "coverage": True}, {**initial, "coverage": float("nan")}):
            with self.subTest(value=value):
                p.write_text(json.dumps(value))
                result = score(self.root)
                self.assertEqual(result["status"], "incomplete")
                self.assertFalse(result["comparison_claim_allowed"])


if __name__ == "__main__":
    unittest.main()
