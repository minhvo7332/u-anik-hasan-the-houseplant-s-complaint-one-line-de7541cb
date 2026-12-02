#!/usr/bin/env python3
"""The Houseplant's Complaint, One Line — make.fun entry (program/v1).

Writes one single-sentence text message from a houseplant to its owner
after a week without water to /output/entry.txt. The line is the product;
the program is deliberately trivial so the graded artifact is exactly the
text below, byte for byte.
"""

import os
import sys

LINE = "I held a funeral for my last green leaf today. You weren't invited."


def main() -> int:
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 140 characters,
    # not only white space; one line, at most 20 words.
    assert 1 <= len(LINE) <= 140, f"line is {len(LINE)} chars"
    assert len(LINE.split()) <= 20, f"line is {len(LINE.split())} words"
    assert LINE.strip() == LINE and "\n" not in LINE
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    os.chmod(path, 0o644)
    return 0


if __name__ == "__main__":
    sys.exit(main())
