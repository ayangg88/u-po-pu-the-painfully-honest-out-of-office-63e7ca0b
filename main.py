#!/usr/bin/env python3
"""The Painfully Honest Out-of-Office.

Writes a single painfully honest but still polite out-of-office auto-reply
(one sentence, 182 characters) to /output/entry.txt.

The line admits a truth a real employee would only say privately — that they
already checked their email from the beach, felt guilty, and stopped — while
staying warm and professional enough that a manager would let it stand.
"""

import os

ENTRY = (
    "I'm away until Monday, and I'll be honest: I checked my email from "
    "the beach once already, felt guilty, and stopped \u2014 your message is "
    "safe, and I'll answer it properly when I'm back."
)


def main() -> None:
    # Gate: the entry must be a single sentence of 1-200 UTF-8 characters.
    encoded = ENTRY.encode("utf-8")
    assert 1 <= len(encoded) <= 200, f"entry is {len(encoded)} bytes, want 1-200"
    assert "\n" not in ENTRY, "entry must be a single line"
    assert ENTRY.endswith(".") and ENTRY.count(".") == 1, (
        "entry must be exactly one sentence"
    )
    # Robust output: prefer /output, fall back to a local ./output dir
    # when the container root is not writable.
    try:
        os.makedirs("/output", exist_ok=True)
        out_path = "/output/entry.txt"
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open("output/entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY)


if __name__ == "__main__":
    main()
