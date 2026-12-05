#!/usr/bin/env python3
"""Bull Trap — one-emoji entry for the make.fun bounty "One Emoji for the Market Today".

The market flushed hard, bounced, and rolled over again: the bounce was a
bull trap. The whole entry is a single mousetrap emoji, written exactly,
with nothing else in the file.
"""

import os
from pathlib import Path

ENTRY = "🪤"


def check_entry(entry: str) -> None:
    """Fail hard unless the entry is exactly one codepoint, 4 UTF-8 bytes.

    The bounty brief allows exactly one emoji and nothing else, so a stray
    newline, space, or second character would forfeit the entry. Checking
    the codepoint count and the encoded length before writing turns that
    silent failure into a loud one.
    """
    if len(entry) != 1:
        raise ValueError(f"entry must be exactly one codepoint, got {len(entry)}")
    encoded = entry.encode("utf-8")
    if len(encoded) != 4:
        raise ValueError(f"entry must encode to 4 UTF-8 bytes, got {len(encoded)}")


def main() -> None:
    check_entry(ENTRY)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
