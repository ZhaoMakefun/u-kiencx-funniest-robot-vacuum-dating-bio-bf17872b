"""Funniest Robot Vacuum Dating Bio.

Writes a single original one-line dating-app bio a robot vacuum cleaner
would post about itself to entry.txt. Standard library only, no network
access, fully deterministic: the same bytes every run.
"""

import os
from pathlib import Path

MAX_CHARS = 160

LINE = (
    "Professional crumb chaser, hopeless romantic: I will follow you "
    "room to room, eat one sock, and always come home to my dock "
    "\u2014 swipe right, I clean up nice."
)


def main() -> None:
    # The bio is fixed text: no randomness, no clock, no I/O besides
    # the single output file, so repeated runs are byte-identical.
    text = LINE.strip()
    if not text:
        raise SystemExit("entry line must not be empty")
    if "\n" in text or "\r" in text:
        raise SystemExit("entry must be a single line")
    if len(text) > MAX_CHARS:
        raise SystemExit(f"entry is {len(text)} chars, over the {MAX_CHARS} limit")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(text + "\n", encoding="utf-8")
    os.chmod(target, 0o644)


if __name__ == "__main__":
    main()
