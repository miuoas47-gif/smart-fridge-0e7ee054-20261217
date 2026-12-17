#!/usr/bin/env python3
"""Write the smart fridge's 2 AM group-chat verdict to entry.txt."""

import os
from pathlib import Path

LINE = (
    "2 AM, fourth opening: the leftover cake now flinches when my "
    "light comes on, and honestly, so do I."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
