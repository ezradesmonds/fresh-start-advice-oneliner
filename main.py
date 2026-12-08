#!/usr/bin/env python3
"""One-line advice for someone starting over.

Writes a single sentence of plain, actionable advice to /output/entry.txt
for make.fun's "One Line, Anyone: Advice for a Fresh Start" bounty.
Standard library only, no network.
"""

import os
from pathlib import Path

LINE = (
    "Pick the smallest thing you can finish before bed, and let that "
    "one finished thing be your fresh start."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    try:
        out_dir.mkdir(parents=True, exist_ok=True)
        out_path = out_dir / "entry.txt"
    except OSError:
        out_path = Path("./out/entry.txt")
        out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(LINE, encoding="utf-8")
    print(f"Wrote {len(LINE)} chars to {out_path}")


if __name__ == "__main__":
    main()
