#!/usr/bin/env python3
"""The fridge light's 3 a.m. testimony, written to entry.txt."""

import os
from pathlib import Path

LINE = (
    "3:07 a.m.: I lit Mei's labeled dan dan noodles while you mumbled "
    "'she said help yourself,' then blamed your brother — she said "
    "that in 2024, about a pen."
)


def main() -> None:
    if len(LINE) > 160:
        raise ValueError(f"line is {len(LINE)} characters; limit is 160")
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
