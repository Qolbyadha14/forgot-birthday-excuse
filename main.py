"""The Funniest One-Line Excuse for Forgetting a Birthday (v3).

Writes exactly one line (max 200 characters) to /output/entry.txt,
or to $MAKEFUN_OUTPUT_DIR/entry.txt when that variable is set.

Angle: after v1 (group-chat first-mover cowardice, R1 #1,348/4,406)
and v2 (bin-day domestic competence, R2 #2,056/5,625) both judged
weak, a fresh saturation scan of 9,403 field titles showed the
memory/calendar/cake/card families saturated while the doorbell
vehicle was completely untouched (0 titles). The excuse is a
reminder system that worked perfectly -- for the wrong person:
concrete number (nine days), grounded household detail, and the
twist in the final clause (the postman got the party).
"""

import os

ENTRY = (
    "I set my doorbell to play 'Happy Birthday' instead of ding-dong "
    "so I'd remember; nobody visited for nine days, so when the "
    "postman finally rang, he got the full song, the party popper, "
    "and your card."
)


def validate(entry: str) -> str:
    """Enforce the bounty gate: one line, 1-200 characters."""
    if not 1 <= len(entry) <= 200:
        raise ValueError(f"entry is {len(entry)} chars, gate is 1-200")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be exactly one line")
    return entry


def main() -> None:
    entry = validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(entry + "\n")
    # Read back and assert the file on disk matches the gate exactly.
    with open(path, encoding="utf-8") as fh:
        written = fh.read()
    assert written == entry + "\n"
    assert validate(written.rstrip("\n")) == entry


if __name__ == "__main__":
    main()
