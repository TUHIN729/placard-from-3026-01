#!/usr/bin/env python3
"""Placard from 3026 — a museum wall card for a 2026 household object.

Writes one deadpan, single-sentence wall card to /output/entry.txt.
"""

import os
import sys

SENTENCE = (
    "Electric pet fountain, 2026: a small pump kept filtered water moving "
    "day and night, because the household cat would drink only from a "
    "running stream and regarded a still bowl as an insult."
)


def main() -> int:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    # Clear only the contents of the output dir, never the dir itself
    # (the grader mounts it root-owned).
    for name in os.listdir(out_dir):
        path = os.path.join(out_dir, name)
        if os.path.isfile(path) or os.path.islink(path):
            os.unlink(path)

    text = SENTENCE.strip()
    assert 1 <= len(text) <= 280, f"sentence is {len(text)} chars"
    assert text.count(".") == 1 and text.endswith("."), "must be exactly one sentence"

    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text + "\n")
    print(f"Wrote {len(text)} chars to /output/entry.txt")
    return 0


if __name__ == "__main__":
    sys.exit(main())
