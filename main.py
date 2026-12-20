"""Alarm-clock review, squeezed into a single line.

The joke: full marks for how loud the thing is, none for mercy.
It goes off at six, the snooze button stretches that to seven,
and somehow both of us end up late for the same job.
"""

import os
from pathlib import Path

REVIEW = (
    "Five stars for volume, one for mercy: it screams at 6, "
    "I snooze till 7, and somehow we're both late for my job."
)

MAX_CHARS = 140


def validate(text):
    """Reject anything the gate would reject, before writing."""
    if not text or text != text.strip():
        raise ValueError("review must be non-empty and trimmed")
    if "\n" in text or "\r" in text:
        raise ValueError("review must fit on one line")
    if len(text) > MAX_CHARS:
        raise ValueError(f"review is {len(text)} chars, cap is {MAX_CHARS}")
    if "  " in text:
        raise ValueError("review must not contain double spaces")
    if not text.isascii():
        raise ValueError("review should stay plain ASCII")
    return text


def output_path():
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    return folder / "entry.txt"


def main():
    text = validate(REVIEW)
    target = output_path()
    target.write_text(text, encoding="utf-8")
    written = target.read_text(encoding="utf-8")
    if written != text:
        raise ValueError("written review differs from the original")
    print(f"review saved to {target} ({len(text)} characters)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
