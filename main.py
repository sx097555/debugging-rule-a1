#!/usr/bin/env python3
"""The One-Sentence Debugging Rule — make.fun entry.

Writes one debugging rule (144 chars) to /output/entry.txt.
Rule: a call that returns success but changes nothing has failed —
assert the side effect before you trust it.
"""

import os

ENTRY = (
    "If a call returns success but nothing changed, treat it as failed: "
    "assert the side effect \u2014 the row, the file, the message \u2014 "
    "before you move on."
)


def main() -> None:
    text = ENTRY.strip()
    # One sentence, no newlines: the gate rejects anything else.
    assert "\n" not in text, "entry must be a single line"
    if not 1 <= len(text) <= 200:
        raise ValueError(f"entry must be 1-200 chars, got {len(text)}")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(f"Wrote /output/entry.txt ({len(text)} chars): {text}")


if __name__ == "__main__":
    main()
