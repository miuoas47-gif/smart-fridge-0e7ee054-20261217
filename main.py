#!/usr/bin/env python3
"""Write the smart fridge's 2 AM group-chat verdict to entry.txt.

The fridge has watched the door open for the fourth time at 2 AM and
finally speaks up in the family group chat. One clean sentence, with
the punchline saved for the final words.
"""

import os
from pathlib import Path

LINE = (
    "This is your fourth 2 AM opening, so I'm releasing the footage: "
    "shredded cheese by the handful, in sock feet, like a raccoon."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
