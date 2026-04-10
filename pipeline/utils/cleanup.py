import os


def cleanup_temp_dir(temp_dir: str) -> list[str]:
    if not os.path.exists(temp_dir):
        return []
    removed = []
    for entry in os.scandir(temp_dir):
        if entry.is_file() and (entry.name.endswith(".tmp") or entry.name.endswith(".parquet.tmp")):
            os.remove(entry.path)
            removed.append(entry.path)
    return removed


def assert_no_temp_artifacts(layer_output_path: str) -> None:
    if not os.path.exists(layer_output_path):
        return
    offending = []
    for entry in os.scandir(layer_output_path):
        if entry.is_file() and (entry.name.endswith(".tmp") or entry.name.endswith(".parquet.tmp")):
            offending.append(entry.path)
    if offending:
        raise RuntimeError(f"Stale temp artifacts found: {', '.join(offending)}")
