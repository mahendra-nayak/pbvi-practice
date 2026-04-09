import json
import os
import uuid
from datetime import datetime, timezone


def generate_run_id() -> str:
    return str(uuid.uuid4())


def write_run_log_entry(run_id: str, mode: str, target_date: str, log_dir: str) -> None:
    os.makedirs(log_dir, exist_ok=True)
    log_path = os.path.join(log_dir, "pipeline_run_log.jsonl")
    entry = {
        "run_id": run_id,
        "mode": mode,
        "target_date": target_date,
        "started_at": datetime.now(timezone.utc).isoformat(),
        "status": "STARTED",
    }
    with open(log_path, "a") as f:
        f.write(json.dumps(entry) + "\n")


def update_run_log_status(run_id: str, status: str, log_dir: str, error: str = None) -> None:
    log_path = os.path.join(log_dir, "pipeline_run_log.jsonl")
    entry = {
        "run_id": run_id,
        "status": status,
        "ended_at": datetime.now(timezone.utc).isoformat(),
        "error": error,
    }
    with open(log_path, "a") as f:
        f.write(json.dumps(entry) + "\n")
