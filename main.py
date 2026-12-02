#!/usr/bin/env python3
"""Microwave excuse writer.

Writes the microwave's one-line excuse for cold food and endless
spinning to $MAKEFUN_OUTPUT_DIR/entry.txt. One line, 1-280 chars,
no trailing newline, the same bytes on every run.
"""

import os
from pathlib import Path

# The excuse, first person, from the microwave itself: it is taking
# a break from heating, while the spinning stays non-negotiable.
EXCUSE = "I'm on a break from heating, but the spinning is non-negotiable."

MIN_LEN = 1
MAX_LEN = 280


def excuse_text() -> str:
    """Return the entry line, trimmed, after a length sanity check."""
    text = EXCUSE.strip()
    if not MIN_LEN <= len(text) <= MAX_LEN:
        raise ValueError(f"excuse must be {MIN_LEN}-{MAX_LEN} chars, got {len(text)}")
    return text


def write_entry() -> Path:
    """Write entry.txt straight into the output dir and read it back."""
    text = excuse_text()
    out_dir = Path(os.getenv("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(text, encoding="utf-8")
    if target.read_text(encoding="utf-8") != text:
        raise RuntimeError("entry.txt did not read back as written")
    return target


def main() -> None:
    write_entry()


if __name__ == "__main__":
    main()
