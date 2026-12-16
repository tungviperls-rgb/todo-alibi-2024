#!/usr/bin/env python3
"""Write the one-line entry for The 2024 TODO Alibi to entry.txt."""

import os
import stat
from pathlib import Path

ENTRY = (
    "I renamed my 2024 TODO to NOTE in 2025 and closed the ticket; "
    "the bug is still there, just no longer counted."
)


def candidate_dirs():
    """Yield unique output directories in priority order.

    Priority: $MAKEFUN_OUTPUT_DIR, then /output, then the directory
    beside this script. Duplicates (for example when the environment
    variable already points at /output) are skipped so a failed write
    is never retried against the exact same path.
    """
    seen = set()
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    candidates = []
    if env_dir:
        candidates.append(Path(env_dir))
    candidates.append(Path("/output"))
    candidates.append(Path(__file__).resolve().parent)
    for directory in candidates:
        key = str(directory)
        if key not in seen:
            seen.add(key)
            yield directory


def main():
    last_error = None
    for directory in candidate_dirs():
        try:
            directory.mkdir(parents=True, exist_ok=True)
            target = directory / "entry.txt"
            target.write_text(ENTRY + "\n", encoding="utf-8")
            os.chmod(target, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
            print(ENTRY)
            return
        except OSError as exc:
            last_error = exc
    raise SystemExit(f"could not write entry.txt: {last_error}")


if __name__ == "__main__":
    main()
