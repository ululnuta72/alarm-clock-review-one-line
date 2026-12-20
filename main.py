"""Alarm Clock Review: One Line — write the one line for the grader.

The line is the funniest one-line review of an alarm clock: praise for the
volume, none for the mercy, and a snooze button that makes both
of us late.
"""

import os
from pathlib import Path

LINE = "Five stars for volume, one for mercy: it screams at 6, I snooze till 7, and somehow we're both late for my job."


def check(line):
    """The gate wants 1-140 characters of UTF-8 on a single line."""
    if not 1 <= len(line) <= 140:
        raise ValueError(f"line is {len(line)} characters, gate allows 1-140")
    if "\n" in line or line != line.strip():
        raise ValueError("line must be one trimmed line, no newlines")
    if "  " in line:
        raise ValueError("line must not contain double spaces")
    return line


def main():
    line = check(LINE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(line, encoding="utf-8")
    if target.read_text(encoding="utf-8") != line:
        raise ValueError("the written copy differs from the line")
    print(f"wrote {target} ({len(line)} characters)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
