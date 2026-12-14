#!/usr/bin/env python3
"""The Funniest Excuse You Overslept With entry.

Writes one funny single-line excuse for oversleeping to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).

The joke splits the speaker into two unreliable employees:
night-me, who cheerfully promised to handle the waking up,
and morning-me, who trusted that promise completely. The
punchline is the verdict on night-me -- a known liar -- so
the oversleeping is blamed on misplaced faith in oneself.
No dead alarm, no plain snoozing, no dog, no traffic.

Gate: UTF-8 text of 1 to 120 characters, not only whitespace.
This line is 100 characters, one sentence, no trailing newline.
Pure standard library, deterministic, no network, no input.
"""

import os
from pathlib import Path

ENTRY = (
    "I overslept because night-me promised morning-me he'd "
    "wake us, and morning-me believed a known liar."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 120, len(ENTRY)
    assert ENTRY.strip(), "entry must not be only whitespace"
    assert "\n" not in ENTRY, "entry must be a single line"

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    data = ENTRY.encode("utf-8")
    target.write_bytes(data)

    # Read back byte for byte: what the gate sees is what we wrote.
    assert target.read_bytes() == data
    print(ENTRY)


if __name__ == "__main__":
    main()
