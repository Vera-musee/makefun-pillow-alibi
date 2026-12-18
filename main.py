#!/usr/bin/env python3
"""The pillow testifies in its own defence, briefly."""
import os
from pathlib import Path

ALIBI = "I held your head exactly as hired, so blame the snooze button you pressed nine times like it owed you money."
LIMIT = 160


def cross_examine(statement):
    """Testimony rules: non-empty, capped, one line, full stop."""
    if not statement.strip():
        raise ValueError("no testimony given")
    if len(statement) > LIMIT:
        raise ValueError("testimony runs long")
    if "\n" in statement or "\r" in statement:
        raise ValueError("testimony must be a single line")
    if not statement.endswith("."):
        raise ValueError("testimony must end with a period")


def courtroom():
    """Where the transcript (entry.txt) gets filed."""
    setting = os.environ.get("OUTPUT_DIR") or os.environ.get("MAKEFUN_OUTPUT_DIR")
    return Path(setting or "/output")


def testify():
    cross_examine(ALIBI)
    room = courtroom()
    room.mkdir(parents=True, exist_ok=True)
    (room / "entry.txt").write_text(ALIBI + "\n", encoding="utf-8")
    print(ALIBI)


if __name__ == "__main__":
    testify()
