#!/usr/bin/env python3
"""The Houseplant's Complaint, One Line.

Writes the plant's one-line complaint to <output dir>/entry.txt.
Stdlib only, deterministic, no input files.
"""

import os

LINE = "I held a funeral for my last green leaf today. You weren't invited."

MAX_CHARS = 140
MAX_WORDS = 20


def validate_line(line: str) -> None:
    """Gate: a single non-empty line of 1-140 chars, at most 20 words,
    with no trailing newline and not only whitespace."""
    assert line, "entry must not be empty"
    assert "\n" not in line and "\r" not in line, "entry must be one line"
    assert 1 <= len(line) <= MAX_CHARS, "entry must be 1-140 characters"
    assert not line.isspace(), "entry must not be only whitespace"
    assert len(line.split()) <= MAX_WORDS, "entry must be at most 20 words"


def resolve_output_dir() -> str:
    """Output dir from MAKEFUN_OUTPUT_DIR, falling back to /output.
    A blank env value counts as unset. The directory is created if
    it does not exist yet; it is never chmodded."""
    raw = os.environ.get("MAKEFUN_OUTPUT_DIR") or ""
    output_dir = raw.strip() or "/output"
    os.makedirs(output_dir, exist_ok=True)
    return os.path.abspath(output_dir)


def main() -> None:
    validate_line(LINE)

    output_dir = resolve_output_dir()
    entry_path = os.path.join(output_dir, "entry.txt")

    data = LINE.encode("utf-8")
    with open(entry_path, "wb") as f:
        f.write(data)
        f.flush()
        os.fsync(f.fileno())

    # Mode 0644 on the FILE only -- never chmod the output directory.
    os.chmod(entry_path, 0o644)

    # Post-write check: what landed on disk must decode as UTF-8 and
    # equal the validated line exactly, with no trailing newline.
    with open(entry_path, "rb") as f:
        written = f.read()
    assert written == data, "entry.txt on disk does not match the line"
    validate_line(written.decode("utf-8"))
    assert not written.endswith(b"\n"), "entry.txt must have no trailing newline"


if __name__ == "__main__":
    main()
