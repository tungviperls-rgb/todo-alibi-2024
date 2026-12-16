#!/usr/bin/env python3
"""Write the one-line entry for The 2024 TODO Alibi."""

import os
import stat
from pathlib import Path

ENTRY = (
    "I keep meaning to fix line 214, but every session I read my 2024 TODO, "
    "assume past me knew something, and obey him."
)


def output_path() -> Path:
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        return Path(configured) / "entry.txt"
    default = Path("/output/entry.txt")
    try:
        default.parent.mkdir(parents=True, exist_ok=True)
        if os.access(default.parent, os.W_OK):
            return default
    except OSError:
        pass
    return Path(__file__).resolve().parent / "entry.txt"


def main() -> None:
    if not 1 <= len(ENTRY) <= 200 or "\n" in ENTRY or not ENTRY.strip():
        raise ValueError("entry must be one non-empty line of 1-200 characters")
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(ENTRY + "\n", encoding="utf-8")
    path.chmod(stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    print(ENTRY)


if __name__ == "__main__":
    main()
