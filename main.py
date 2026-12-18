#!/usr/bin/env python3
"""Pillow alibi: one line entry."""
import os
from pathlib import Path

LINE = 'I held your head exactly as hired, so blame the snooze button you pressed nine times like it owed you money.'
LIMIT = 160


def main() -> None:
    assert 0 < len(LINE) <= LIMIT
    assert "\n" not in LINE and LINE == LINE.strip()
    assert LINE.endswith(".")
    target = Path(os.environ.get("OUTPUT_DIR") or os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    target.mkdir(parents=True, exist_ok=True)
    (target / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
