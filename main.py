#!/usr/bin/env python3
"""One-line apology entry for make.fun (program/v1).

Writes a single line (1-200 chars) to /output/entry.txt.
Pure Python 3.13 stdlib.
"""
import os

ENTRY = (
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 200 chars, one
    # line. This line is 130 chars, reads like a person apologising.
    "I'm sorry \u2014 I was so sure I'd fixed the bug that I celebrated, "
    "shipped it, and only then noticed I'd fixed the wrong one entirely."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = ENTRY.strip()
    assert 1 <= len(text) <= 200, f"entry length {len(text)} out of gate"
    assert "\n" not in text, "entry must be a single line"
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
