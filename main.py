# SPDX-License-Identifier: MIT
"""Write the one reply that ends any group-chat argument."""

import os
from pathlib import Path

LINE = (
    "47 messages, 3 deleted, 0 decisions: we invented a meeting "
    "with worse chairs. Screenshot this before someone types 'as I said'."
)

MAX_WORDS = 25
MAX_CHARS = 280


def check(line: str) -> str:
    words = line.split()
    if not 1 <= len(words) <= MAX_WORDS:
        raise ValueError(f"line has {len(words)} words, cap is {MAX_WORDS}")
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"line has {len(line)} characters, cap is {MAX_CHARS}")
    return line


def output_dir() -> Path:
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        return Path(configured)
    default = Path("/output")
    if default.is_dir():
        return default
    return Path(__file__).resolve().parent / "output"


def main() -> None:
    out_dir = output_dir()
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(check(LINE) + "\n", encoding="utf-8")
    target.chmod(0o644)


if __name__ == "__main__":
    main()
