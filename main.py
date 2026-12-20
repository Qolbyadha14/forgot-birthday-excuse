#!/usr/bin/env python3
"""The Funniest One-Line Excuse for Forgetting a Birthday (v2).

Angle-switch after a weak Round 1: away from the group-chat vehicle
toward the nearly untouched bin-day / parcel / library due-date
vehicle, with concrete numbers and the twist in the final clause.
Deterministic: no network, no randomness, no clock, no model call.
"""

import os
from pathlib import Path

ENTRY = (
    "I remembered the bins at 6:40, took in Mrs Patel's parcel, "
    "renewed my library book and watered 11 plants before breakfast "
    "\u2014 every deadline met except the only one with your candles on it."
)

MAX_CHARS = 200


def validate(entry: str) -> None:
    # Self-check against the published gate before writing anything.
    if entry != entry.strip():
        raise ValueError("entry must not have surrounding whitespace")
    if not 1 <= len(entry) <= MAX_CHARS:
        raise ValueError(f"entry must be 1-{MAX_CHARS} characters")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")


def main() -> None:
    validate(ENTRY)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
