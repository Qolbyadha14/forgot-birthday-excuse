#!/usr/bin/env python3
"""The Funniest One-Line Excuse for Forgetting a Birthday (make.fun).

Writes exactly one line of text (max 200 characters) to
/output/entry.txt, per the bounty gate. The excuse avoids the
field's saturated vehicles (cake, calendar reminders, cards,
surprise parties, filed-under-done) and uses a grounded,
nearly untouched one instead: group-chat first-mover cowardice,
with concrete numbers and the twist in the final clause.

Deterministic: no network, no randomness, no clock, no model call.
"""

import os

ENTRY = (
    "I remembered at 6:14 that morning, typed 'happy birthday!!' "
    "in our fourteen-person group chat, deleted it because nobody "
    "else had gone first, and apparently we are all still waiting."
)


def validate(entry: str) -> None:
    """Check the entry against the published gate before writing.

    Gate: UTF-8 text of 1-200 characters, exactly one line, and
    not only white space. The entry above is 182 characters, so it
    uses most of the budget without padding.
    """
    assert entry.strip(), "entry must not be blank"
    assert "\n" not in entry and "\r" not in entry, "entry must be one line"
    assert 1 <= len(entry) <= 200, f"entry is {len(entry)} chars, gate is 1-200"
    entry.encode("utf-8")


def main() -> None:
    validate(ENTRY)

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
