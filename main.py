#!/usr/bin/env python3
"""One line from the 3 a.m. mosquito, written to /output/entry.txt.

MAKEFUN_OUTPUT_DIR stands in for /output when running it locally.
"""
import os
from pathlib import Path

LINE = (
    "3:07 a.m., behind your curtain, I bit your left ankle twice. "
    "You slapped the wall. Close enough."
)


def main() -> None:
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(LINE, encoding="utf-8")
    print(f"wrote {len(LINE)} characters")


if __name__ == "__main__":
    main()
