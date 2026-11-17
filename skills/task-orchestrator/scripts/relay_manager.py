#!/usr/bin/env python3
"""Manage quality-router runtime relays and file-backed Role jobs."""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import shutil
import sys
import tempfile
import time
from contextlib import contextmanager
from datetime import datetime, timedelta, timezone
from pathlib import Path
from typing import Any, Iterator

SCRIPT_ROOT = Path(__file__).resolve().parent
if str(SCRIPT_ROOT) not in sys.path:
    sys.path.insert(0, str(SCRIPT_ROOT))
from resolve_role import resolve

SCHEMA_VERSION = 2
JOB_SCHEMA_VERSION = 3
DEFAULT_MAX_JOBS = 20
DEFAULT_MAX_ESTIMATED_TOKENS = 40_000
DEFAULT_LEASE_SECONDS = 900
REQUEST_ID = re.compile(r"^[A-Za-z0-9][A-Za-z0-9._-]{0,127}$")
RECEIPT_FIELDS = ("request_id", "status", "result_path", "validation_status")
FINAL_JOB_STATES = {"complete", "blocked", "failed", "expired"}


def now() -> str:
    return datetime.now(timezone.utc).isoformat()


def default_state_root() -> Path:
    return Path(os.environ.get("TASK_ORCHESTRATOR_STATE", Path.home() / ".codex" / "task-orchestrator"))


def digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def estimate_tokens(text: str) -> int:
    return max(1, (len(text.encode("utf-8")) + 3) // 4)


def secure_directory(path: Path) -> None:
    path.mkdir(parents=True, exist_ok=True)
    path.chmod(0o700)


def atomic_json(path: Path, value: Any) -> None:
    secure_directory(path.parent)
    fd, temporary = tempfile.mkstemp(prefix=f".{path.name}-", dir=path.parent)
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as handle:
            json.dump(value, handle, indent=2, sort_keys=True, ensure_ascii=False)
            handle.write("\n")
        os.chmod(temporary, 0o600)
        os.replace(temporary, path)
    finally:
        if os.path.exists(temporary):
            os.unlink(temporary)


def process_is_alive(pid: int) -> bool:
    try:
        os.kill(pid, 0)
        return True
    except ProcessLookupError:
        return False
    except PermissionError:
        return True


@contextmanager
def state_lock(root: Path, timeout: float = 5.0) -> Iterator[None]:
    secure_directory(root)
    lock = root / ".relay-registry.lock"
    deadline = time.monotonic() + timeout
    while True:
        try:
            lock.mkdir(mode=0o700)
            (lock / "owner").write_text(f"{os.getpid()} {time.time()}\n", encoding="utf-8")
            break
        except FileExistsError:
            owner = lock / "owner"
            if owner.exists():
                try:
                    pid = int(owner.read_text(encoding="utf-8").split()[0])
                except (ValueError, IndexError):
                    pid = -1
                if not process_is_alive(pid):
                    shutil.rmtree(lock, ignore_errors=True)
                    continue
            if time.monotonic() >= deadline:
                raise TimeoutError("relay registry lock timeout")
            time.sleep(0.05)
    try:
        yield
    finally:
        shutil.rmtree(lock, ignore_errors=True)


def registry_path(root: Path | None = None) -> Path:
    return (root or default_state_root()) / "relay-registry.json"


def canonical_pool(pool: dict[str, str]) -> dict[str, str]:
    required = ("project_id", "environment", "workspace_root", "model", "thinking")
    value = {key: str(pool.get(key, "")).strip() for key in required}
    missing = [key for key, item in value.items() if not item]
    if missing:
        raise ValueError(f"missing pool fields: {', '.join(missing)}")
    value["workspace_root"] = str(Path(value["workspace_root"]).expanduser().resolve())
    return value


def pool_key(pool: dict[str, str]) -> str:
    raw = json.dumps(canonical_pool(pool), sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(raw.encode()).hexdigest()[:20]


def _read_registry(root: Path) -> dict[str, Any]:
    path = registry_path(root)
    if not path.exists():
        return {"schema_version": SCHEMA_VERSION, "relays": []}
    value = json.loads(path.read_text(encoding="utf-8"))
    if value.get("schema_version") == 1:
        stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
        backup = path.with_name(f"relay-registry.v1.{stamp}.bak")
        shutil.copy2(path, backup)
        for relay in value.get("relays", []):
            relay["status"] = "legacy"
            relay["health"] = "unverified"
            relay["inflight_job"] = None
            relay["consecutive_failures"] = 0
            relay["migrated_at"] = now()
        value["schema_version"] = SCHEMA_VERSION
        value["migrated_from"] = 1
        value["migration_backup"] = str(backup)
        atomic_json(path, value)
    if value.get("schema_version") != SCHEMA_VERSION or not isinstance(value.get("relays"), list):
        raise ValueError(f"unsupported relay registry: {path}")
    return value


def load_registry(root: Path | None = None) -> dict[str, Any]:
    state = root or default_state_root()
    with state_lock(state):
        return _read_registry(state)


def _update(root: Path, callback):
    with state_lock(root):
        registry = _read_registry(root)
        result = callback(registry)
        atomic_json(registry_path(root), registry)
        return result


def register(pool: dict[str, str], thread_id: str, host_id: str = "local",
             root: Path | None = None, bootstrap_tokens: int = 0) -> dict[str, Any]:
    state = root or default_state_root()
    normalized, key = canonical_pool(pool), pool_key(pool)
    def operation(registry):
        generations = [item["generation"] for item in registry["relays"] if item["pool_key"] == key]
        relay = {"pool_key": key, "pool": normalized, "thread_id": thread_id, "host_id": host_id,
                 "generation": max(generations, default=0) + 1, "status": "candidate",
                 "health": "unverified", "job_count": 0, "estimated_tokens": max(0, bootstrap_tokens),
                 "inflight_job": None, "consecutive_failures": 0, "created_at": now(),
                 "verified_runtime": None, "verified_at": None, "last_health_check": None,
                 "last_compaction_at": None}
        registry["relays"].append(relay)
        return relay
    return _update(state, operation)


def promote(thread_id: str, verified_model: str, verified_effort: str,
            root: Path | None = None) -> dict[str, Any]:
    state = root or default_state_root()
    def operation(registry):
        relay = next((x for x in registry["relays"] if x["thread_id"] == thread_id), None)
        if relay is None or relay["status"] != "candidate":
            raise ValueError(f"candidate relay not found: {thread_id}")
        if (relay["pool"]["model"], relay["pool"]["thinking"]) != (verified_model, verified_effort):
            raise ValueError("verified runtime does not match relay pool")
        for old in registry["relays"]:
            if old is not relay and old["pool_key"] == relay["pool_key"] and old["status"] in {"active", "legacy"}:
                old.update({"status": "retired", "retired_reason": "replaced_by_verified_generation",
                            "retired_at": now(), "archive_required": True})
        relay.update({"status": "active", "health": "healthy",
                      "verified_runtime": {"model": verified_model, "reasoning_effort": verified_effort},
                      "verified_at": now(), "last_health_check": now()})
        return relay
    return _update(state, operation)


def active_relay(pool: dict[str, str], root: Path | None = None) -> dict[str, Any] | None:
    reconcile(root)
    key = pool_key(pool)
    candidates = [x for x in load_registry(root)["relays"] if x["pool_key"] == key
                  and x["status"] == "active" and x["health"] == "healthy" and not x["inflight_job"]]
    candidates = [x for x in candidates if x["job_count"] < DEFAULT_MAX_JOBS
                  and x["estimated_tokens"] < DEFAULT_MAX_ESTIMATED_TOKENS]
    return max(candidates, key=lambda x: x["generation"]) if candidates else None


def retire(thread_id: str, reason: str, root: Path | None = None) -> dict[str, Any]:
    state = root or default_state_root()
    def operation(registry):
        relay = next((x for x in registry["relays"] if x["thread_id"] == thread_id), None)
        if relay is None:
            raise ValueError(f"relay not found: {thread_id}")
        relay.update({"status": "retired", "health": "retired", "retired_reason": reason,
                      "retired_at": now(), "archive_required": True})
        return relay
    return _update(state, operation)


def mark_archived(thread_id: str, root: Path | None = None) -> dict[str, Any]:
    state = root or default_state_root()
    def operation(registry):
        relay = next((x for x in registry["relays"] if x["thread_id"] == thread_id), None)
        if relay is None or relay["status"] != "retired":
            raise ValueError("only a retired relay can be marked archived")
        relay.update({"archive_required": False, "archived_at": now()})
        return relay
    return _update(state, operation)


def safe_job_root(root: Path, request_id: str) -> Path:
    if not REQUEST_ID.fullmatch(request_id) or request_id in {".", ".."}:
        raise ValueError("invalid request_id")
    jobs = (root / "jobs").resolve()
    result = (jobs / request_id).resolve()
    if result.parent != jobs:
        raise ValueError("request_id escapes jobs root")
    return result


def create_job(role_id: str, packet: dict[str, Any], root: Path | None = None,
               request_id: str | None = None, parent_request_id: str | None = None,
               verification: bool = False, selected_runtime: dict[str, str] | None = None,
               runtime_reason: str | None = None) -> dict[str, Any]:
    state = root or default_state_root()
    request_id = request_id or datetime.now(timezone.utc).strftime("job-%Y%m%dT%H%M%S%fZ")
    job_root = safe_job_root(state, request_id)
    if job_root.exists():
        raise FileExistsError(job_root)
    secure_directory(job_root)
    secure_directory(job_root / "evidence")
    role = resolve(role_id, include_prompt=False)
    required = ("goal", "repository", "worktree", "revision_basis", "relevant_paths",
                "confirmed_decisions", "known_facts", "open_questions", "non_goals",
                "write_authority", "permissions", "acceptance_criteria", "validation", "stop_conditions")
    missing = [key for key in required if key not in packet]
    if missing:
        raise ValueError(f"missing packet fields: {', '.join(missing)}")
    requested_authority = packet["write_authority"]
    if requested_authority not in {"none", "bounded"}:
        raise ValueError("invalid packet write_authority")
    role_authority = role["write_authority"]
    effective_authority = "bounded" if role_authority == requested_authority == "bounded" else "none"
    catalog_runtime = dict(role["selected_runtime"])
    catalog_runtime.pop("fork_context", None)
    runtime = dict(selected_runtime or catalog_runtime)
    runtime.pop("fork_context", None)
    required_runtime = {"model", "reasoning_effort", "agent_type"}
    if set(runtime) != required_runtime or not all(str(runtime[key]).strip() for key in required_runtime):
        raise ValueError("selected_runtime must contain model, reasoning_effort, and agent_type")
    if runtime != catalog_runtime and not (runtime_reason or "").strip():
        raise ValueError("runtime_reason is required for a runtime override")
    prompt = Path(role["prompt_path"])
    context = {"schema_version": JOB_SCHEMA_VERSION, "request_id": request_id, "role_id": role_id,
               "goal": packet["goal"], "repository": packet["repository"], "worktree": packet["worktree"],
               "revision_basis": packet["revision_basis"],
               "role_prompt": {"path": str(prompt), "sha256": digest(prompt)},
               "shared_prompt": {"path": str(prompt.parents[0] / "_shared.md"),
                                  "sha256": digest(prompt.parents[0] / "_shared.md")},
               "required_reading": packet["relevant_paths"], "confirmed_decisions": packet["confirmed_decisions"],
               "known_facts": packet["known_facts"], "open_questions": packet["open_questions"],
               "non_goals": packet["non_goals"],
               "authority": {"write_authority": effective_authority, "requested_write_authority": requested_authority,
                             "role_write_authority": role_authority, "permissions": packet["permissions"]},
               "acceptance_criteria": packet["acceptance_criteria"], "validation": packet["validation"],
               "stop_conditions": packet["stop_conditions"], "quality_profile": role["quality_profile"],
               "quality_gate": (["evidence_complete", "critical_sources_rechecked", "alternatives_considered",
                                  "residual_risk_stated", "parent_acceptance_required"]
                                 if role["quality_profile"]["judgment_scope"] == "final_candidate" else []),
               "output_contract": role["output_contract"], "output_fields": role["output_fields"]}
    context_path, result_path, receipt_path = job_root / "context.json", job_root / "result.md", job_root / "receipt.json"
    atomic_json(context_path, context)
    result_path.touch(mode=0o600)
    receipt_path.touch(mode=0o600)
    manifest = {"schema_version": JOB_SCHEMA_VERSION, "request_id": request_id,
                "parent_request_id": parent_request_id, "role_id": role_id, "status": "created",
                "job_kind": "verification" if verification else "business",
                "relay_thread_id": None, "agent_thread_id": None, "requested_runtime": runtime,
                "runtime_reason": runtime_reason or "role recommendation",
                "verified_runtime": None, "context_sha256": digest(context_path), "result_sha256": None,
                "created_at": now(), "started_at": None, "completed_at": None, "lease_expires_at": None,
                "referenced_by": []}
    atomic_json(job_root / "manifest.json", manifest)
    control = ("Launch exactly one inherited-runtime ordinary agent with fork_context=false.\n"
               f"request_id: {request_id}\ncontext_path: {context_path}\nresult_path: {result_path}\n"
               f"receipt_path: {receipt_path}\nRead neither context nor result in the relay. Return only the strict receipt.")
    return {"request_id": request_id, "manifest_path": str(job_root / "manifest.json"),
            "context_path": str(context_path), "result_path": str(result_path), "receipt_path": str(receipt_path),
            "control_message": control, "estimated_control_tokens": estimate_tokens(control)}


def read_manifest(root: Path, request_id: str) -> tuple[Path, dict[str, Any]]:
    job_root = safe_job_root(root, request_id)
    path = job_root / "manifest.json"
    return path, json.loads(path.read_text(encoding="utf-8"))


def claim_job(request_id: str, relay_thread_id: str, agent_thread_id: str | None = None,
              root: Path | None = None, lease_seconds: int = DEFAULT_LEASE_SECONDS) -> dict[str, Any]:
    state = root or default_state_root()
    with state_lock(state):
        path, manifest = read_manifest(state, request_id)
        if manifest["status"] not in {"created", "queued"}:
            raise ValueError("job is not claimable")
        registry = _read_registry(state)
        relay = next((x for x in registry["relays"] if x["thread_id"] == relay_thread_id), None)
        candidate_allowed = relay and relay["status"] == "candidate" and manifest.get("job_kind") == "verification"
        if relay is None or (relay["status"] != "active" and not candidate_allowed) or relay["inflight_job"]:
            raise ValueError("relay is not available")
        requested = manifest["requested_runtime"]
        expected = {"model": relay["pool"]["model"], "reasoning_effort": relay["pool"]["thinking"]}
        if any(requested.get(key) != value for key, value in expected.items()):
            raise ValueError("job runtime does not match relay runtime")
        if relay.get("verified_runtime") and relay["verified_runtime"] != expected:
            raise ValueError("relay verified runtime does not match relay pool")
        relay["inflight_job"] = request_id
        relay["last_health_check"] = now()
        manifest.update({"status": "running", "relay_thread_id": relay_thread_id,
                         "agent_thread_id": agent_thread_id, "started_at": now(),
                         "lease_expires_at": (datetime.now(timezone.utc) + timedelta(seconds=lease_seconds)).isoformat()})
        atomic_json(path, manifest)
        atomic_json(registry_path(state), registry)
        return manifest


def validate_receipt(receipt: dict[str, str], request_id: str, result_path: str) -> None:
    if set(receipt) != set(RECEIPT_FIELDS):
        raise ValueError("receipt fields must be exact")
    if receipt["request_id"] != request_id or receipt["result_path"] != result_path:
        raise ValueError("receipt does not match job")
    if receipt["status"] not in {"complete", "blocked", "failed"}:
        raise ValueError("invalid receipt status")
    if receipt["validation_status"] not in {"passed", "failed", "not_run"}:
        raise ValueError("invalid validation status")


def finish_job(request_id: str, receipt: dict[str, str], verified_runtime: dict[str, str],
               root: Path | None = None, control_tokens: int = 0, receipt_tokens: int = 0) -> dict[str, Any]:
    state = root or default_state_root()
    path, manifest = read_manifest(state, request_id)
    if manifest["status"] != "running":
        raise ValueError("job is not running")
    relay_record = next((item for item in load_registry(state)["relays"]
                         if item["thread_id"] == manifest["relay_thread_id"]), None)
    expected_runtime = manifest["requested_runtime"]
    if relay_record is None or relay_record.get("verified_runtime") is None:
        raise ValueError("relay runtime is not verified")
    for key in ("model", "reasoning_effort"):
        if verified_runtime.get(key) != expected_runtime.get(key) or verified_runtime.get(key) != relay_record["verified_runtime"].get(key):
            raise ValueError("verified runtime does not match job and relay")
    result_path = str(safe_job_root(state, request_id) / "result.md")
    validate_receipt(receipt, request_id, result_path)
    result = Path(result_path)
    if receipt["status"] == "complete" and not result.read_text(encoding="utf-8").strip():
        raise ValueError("complete job has an empty result")
    atomic_json(safe_job_root(state, request_id) / "receipt.json", receipt)
    manifest.update({"status": receipt["status"], "verified_runtime": verified_runtime,
                     "result_sha256": digest(result), "completed_at": now(), "lease_expires_at": None})
    atomic_json(path, manifest)
    relay_id = manifest["relay_thread_id"]
    def operation(registry):
        relay = next(x for x in registry["relays"] if x["thread_id"] == relay_id)
        relay["inflight_job"] = None
        relay["job_count"] += 1
        relay["estimated_tokens"] += max(0, control_tokens) + max(0, receipt_tokens)
        relay["last_used_at"] = now()
        relay["consecutive_failures"] = 0 if receipt["status"] == "complete" else relay["consecutive_failures"] + 1
        if relay["job_count"] >= DEFAULT_MAX_JOBS or relay["estimated_tokens"] >= DEFAULT_MAX_ESTIMATED_TOKENS or relay["consecutive_failures"] >= 2:
            relay.update({"status": "retired", "health": "retired", "retired_reason": "rotation_threshold",
                          "retired_at": now(), "archive_required": True})
        return relay
    _update(state, operation)
    return manifest


def expire_leases(root: Path | None = None) -> list[str]:
    state, expired = root or default_state_root(), []
    jobs = state / "jobs"
    if not jobs.exists():
        return expired
    current = datetime.now(timezone.utc)
    for manifest_path in jobs.glob("*/manifest.json"):
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
        if manifest.get("status") == "running" and manifest.get("lease_expires_at"):
            if datetime.fromisoformat(manifest["lease_expires_at"]) <= current:
                manifest.update({"status": "expired", "completed_at": now(), "lease_expires_at": None})
                atomic_json(manifest_path, manifest)
                expired.append(manifest["request_id"])
                relay_id = manifest.get("relay_thread_id")
                def operation(registry, relay_id=relay_id):
                    relay = next((x for x in registry["relays"] if x["thread_id"] == relay_id), None)
                    if relay and relay.get("inflight_job") == manifest["request_id"]:
                        relay["inflight_job"] = None
                        relay["consecutive_failures"] += 1
                        if relay["consecutive_failures"] >= 2:
                            relay.update({"status": "retired", "health": "retired",
                                          "retired_reason": "consecutive_failures",
                                          "retired_at": now(), "archive_required": True})
                _update(state, operation)
    return expired


def reconcile(root: Path | None = None) -> dict[str, list[str]]:
    """Converge registry and manifests after an interrupted multi-file transition."""
    state = root or default_state_root(); actions: list[str] = []
    with state_lock(state):
        registry = _read_registry(state)
        relays = {item["thread_id"]: item for item in registry["relays"]}
        manifests: dict[str, tuple[Path, dict[str, Any]]] = {}
        jobs = state / "jobs"
        for path in jobs.glob("*/manifest.json") if jobs.exists() else []:
            value = json.loads(path.read_text(encoding="utf-8")); manifests[value["request_id"]] = (path, value)
        for relay in relays.values():
            request_id = relay.get("inflight_job")
            if not request_id:
                continue
            item = manifests.get(request_id)
            if item is None or item[1].get("status") in FINAL_JOB_STATES:
                relay["inflight_job"] = None; actions.append(f"released:{relay['thread_id']}:{request_id}")
        for request_id, (path, manifest) in manifests.items():
            if manifest.get("status") != "running":
                continue
            relay = relays.get(manifest.get("relay_thread_id"))
            if relay is None:
                manifest.update({"status": "blocked", "completed_at": now(), "lease_expires_at": None})
                atomic_json(path, manifest); actions.append(f"blocked_missing_relay:{request_id}")
            elif relay.get("inflight_job") is None:
                relay["inflight_job"] = request_id; actions.append(f"restored:{relay['thread_id']}:{request_id}")
            elif relay.get("inflight_job") != request_id:
                manifest.update({"status": "blocked", "completed_at": now(), "lease_expires_at": None})
                atomic_json(path, manifest); actions.append(f"blocked_conflict:{request_id}")
        atomic_json(registry_path(state), registry)
    return {"actions": actions}


def cleanup(root: Path | None = None, apply: bool = False, current: datetime | None = None) -> list[str]:
    state, removable = root or default_state_root(), []
    current = current or datetime.now(timezone.utc)
    for path in (state / "jobs").glob("*/manifest.json") if (state / "jobs").exists() else []:
        manifest = json.loads(path.read_text(encoding="utf-8"))
        if manifest.get("status") not in FINAL_JOB_STATES or manifest.get("referenced_by"):
            continue
        completed = datetime.fromisoformat(manifest["completed_at"])
        days = 30 if manifest["status"] == "complete" else 90
        if current - completed >= timedelta(days=days):
            removable.append(manifest["request_id"])
    if apply:
        for request_id in removable:
            shutil.rmtree(safe_job_root(state, request_id))
    return removable


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    for name in ("list", "expire-leases", "reconcile", "cleanup"):
        item = sub.add_parser(name); item.add_argument("--state-root", type=Path)
        if name == "cleanup": item.add_argument("--apply", action="store_true")
    register_p = sub.add_parser("register")
    for key in ("project-id", "environment", "workspace-root", "model", "thinking"):
        register_p.add_argument(f"--{key}", required=True)
    register_p.add_argument("--thread-id", required=True); register_p.add_argument("--host-id", default="local")
    register_p.add_argument("--state-root", type=Path)
    promote_p = sub.add_parser("promote"); promote_p.add_argument("thread_id")
    promote_p.add_argument("--model", required=True); promote_p.add_argument("--thinking", required=True)
    promote_p.add_argument("--state-root", type=Path)
    retire_p = sub.add_parser("retire"); retire_p.add_argument("thread_id"); retire_p.add_argument("--reason", required=True)
    retire_p.add_argument("--state-root", type=Path)
    archived_p = sub.add_parser("mark-archived"); archived_p.add_argument("thread_id"); archived_p.add_argument("--state-root", type=Path)
    job_p = sub.add_parser("create-job"); job_p.add_argument("role_id"); job_p.add_argument("--packet", type=Path, required=True)
    job_p.add_argument("--request-id"); job_p.add_argument("--parent-request-id"); job_p.add_argument("--state-root", type=Path)
    job_p.add_argument("--verification", action="store_true")
    job_p.add_argument("--selected-runtime", type=Path); job_p.add_argument("--runtime-reason")
    claim_p = sub.add_parser("claim-job"); claim_p.add_argument("request_id"); claim_p.add_argument("relay_thread_id")
    claim_p.add_argument("--agent-thread-id"); claim_p.add_argument("--lease-seconds", type=int, default=DEFAULT_LEASE_SECONDS)
    claim_p.add_argument("--state-root", type=Path)
    finish_p = sub.add_parser("finish-job"); finish_p.add_argument("request_id")
    finish_p.add_argument("--receipt", type=Path, required=True); finish_p.add_argument("--verified-runtime", type=Path, required=True)
    finish_p.add_argument("--control-tokens", type=int, default=0); finish_p.add_argument("--receipt-tokens", type=int, default=0)
    finish_p.add_argument("--state-root", type=Path)
    inspect_p = sub.add_parser("inspect-job"); inspect_p.add_argument("request_id"); inspect_p.add_argument("--state-root", type=Path)
    args = parser.parse_args()
    if args.command == "list": value = load_registry(args.state_root)
    elif args.command == "expire-leases": value = {"expired": expire_leases(args.state_root)}
    elif args.command == "reconcile": value = reconcile(args.state_root)
    elif args.command == "cleanup": value = {"apply": args.apply, "jobs": cleanup(args.state_root, args.apply)}
    elif args.command == "register":
        pool = {"project_id": args.project_id, "environment": args.environment,
                "workspace_root": args.workspace_root, "model": args.model, "thinking": args.thinking}
        value = register(pool, args.thread_id, args.host_id, args.state_root)
    elif args.command == "promote": value = promote(args.thread_id, args.model, args.thinking, args.state_root)
    elif args.command == "retire": value = retire(args.thread_id, args.reason, args.state_root)
    elif args.command == "mark-archived": value = mark_archived(args.thread_id, args.state_root)
    elif args.command == "claim-job":
        value = claim_job(args.request_id, args.relay_thread_id, args.agent_thread_id,
                          args.state_root, args.lease_seconds)
    elif args.command == "finish-job":
        value = finish_job(args.request_id, json.loads(args.receipt.read_text(encoding="utf-8")),
                           json.loads(args.verified_runtime.read_text(encoding="utf-8")), args.state_root,
                           args.control_tokens, args.receipt_tokens)
    elif args.command == "inspect-job":
        _, value = read_manifest(args.state_root or default_state_root(), args.request_id)
    else:
        selected = json.loads(args.selected_runtime.read_text(encoding="utf-8")) if args.selected_runtime else None
        value = create_job(args.role_id, json.loads(args.packet.read_text(encoding="utf-8")), args.state_root,
                           args.request_id, args.parent_request_id, args.verification, selected, args.runtime_reason)
    print(json.dumps(value, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
