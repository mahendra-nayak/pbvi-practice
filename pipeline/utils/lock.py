import json
import os
from datetime import datetime, timezone


def acquire_lock(lock_path: str) -> None:
    try:
        fd = os.open(lock_path, os.O_CREAT | os.O_EXCL | os.O_WRONLY)
    except FileExistsError:
        raise RuntimeError(f"Pipeline is already running. Lock file exists at: {lock_path}")
    try:
        payload = json.dumps({
            "pid": os.getpid(),
            "acquired_at": datetime.now(timezone.utc).isoformat(),
        })
        os.write(fd, payload.encode())
    finally:
        os.close(fd)


def release_lock(lock_path: str) -> None:
    try:
        os.remove(lock_path)
    except FileNotFoundError:
        pass


def cleanup_stale_lock(lock_path: str) -> None:
    if not os.path.exists(lock_path):
        return
    with open(lock_path) as f:
        data = json.load(f)
    pid = data["pid"]
    try:
        os.kill(pid, 0)
        raise RuntimeError(f"Pipeline is already running. Lock file exists at: {lock_path}")
    except OSError:
        os.remove(lock_path)
