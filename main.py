#!/usr/bin/env python3
"""Entry for The 2024 TODO Alibi (make.fun).

Writes the one-line entry to entry.txt in $MAKEFUN_OUTPUT_DIR,
falling back to /output, then the script's own directory,
and prints it to stdout.
"""

import os
from pathlib import Path

ENTRY = (
    "I deleted my 2024 TODO once; three snapshot tests failed, so I restored it. "
    "It's load-bearing now, and I don't refactor load-bearing comments."
)


def output_dir() -> Path:
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return Path(env_dir)
    fallback = Path("/output")
    if fallback.is_dir() and os.access(fallback, os.W_OK):
        return fallback
    return Path(__file__).resolve().parent


def main() -> None:
    target = output_dir() / "entry.txt"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
