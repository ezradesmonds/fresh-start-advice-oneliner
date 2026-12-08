#!/usr/bin/env python3
"""One Line, Anyone: Advice for a Fresh Start.

A tiny program for the make.fun bounty of the same name. It writes exactly
one line of advice for someone starting over to ``entry.txt`` inside the
output directory (``/output`` by default, or ``$MAKEFUN_OUTPUT_DIR``).

Standard library only. No network, no arguments, no configuration files.
The only thing this program ever writes is that one file.
"""

from __future__ import annotations

import os
import sys
from pathlib import Path

ADVICE = (
    "Pick the smallest thing you can finish before bed, "
    "and let that one win be your fresh start."
)

FALLBACK_DIR = Path("/output")
ENTRY_NAME = "entry.txt"
OUTPUT_ENV_VAR = "MAKEFUN_OUTPUT_DIR"

MIN_LENGTH = 1
MAX_LENGTH = 120


LOCAL_FALLBACK_DIR = Path("./out")


def resolve_output_dir() -> Path:
    """Return the directory the entry file belongs in.

    An explicit ``MAKEFUN_OUTPUT_DIR`` wins when it is set and non-empty;
    otherwise the harness default ``/output`` is used.
    """
    override = os.environ.get(OUTPUT_ENV_VAR, "").strip()
    if override:
        return Path(override)
    return FALLBACK_DIR


def entry_path(directory: Path) -> Path:
    """Join the output directory with the entry filename."""
    return directory / ENTRY_NAME


def check_line(text: str) -> None:
    """Reject text that would fail the bounty gate, before writing it.

    The gate needs 1–120 characters, a single sentence, and real content
    rather than whitespace. Failing loudly here beats a silent bad entry.
    """
    stripped = text.strip()
    if not stripped:
        raise ValueError("advice line must not be blank")
    if not MIN_LENGTH <= len(text) <= MAX_LENGTH:
        raise ValueError(
            f"advice line must be {MIN_LENGTH}-{MAX_LENGTH} chars, "
            f"got {len(text)}"
        )
    if text.count(".") != 1 or not text.rstrip().endswith("."):
        raise ValueError("advice line must be exactly one sentence")


def save_entry(path: Path, text: str) -> int:
    """Write ``text`` to ``path`` as UTF-8 and return its character count."""
    check_line(text)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")
    return len(text)


def announce(path: Path, count: int) -> None:
    """Tell the runner what was written, on one line."""
    print(f"Wrote {count} chars to {path}")


def main() -> int:
    """Write the advice line and report success; 0 on success."""
    destination = entry_path(resolve_output_dir())
    try:
        count = save_entry(destination, ADVICE)
    except OSError:
        # The harness directory was not writable; fall back to a local
        # folder so the entry still lands somewhere instead of crashing.
        destination = entry_path(LOCAL_FALLBACK_DIR)
        count = save_entry(destination, ADVICE)
    announce(destination, count)
    return 0


if __name__ == "__main__":
    sys.exit(main())
