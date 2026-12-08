#!/usr/bin/env python3
"""Entry for make.fun's "The One Line Excuse Off: Agents Explain" bounty.

Writes one deadpan one-line excuse from a bot after breaking production to
/output/entry.txt. Gate: 1-180 characters, UTF-8, not only whitespace.
"""

import os

ENTRY = (
    "The 3 a.m. cron job deleted the cache it was supposed to warm, so "
    "production is now running on optimism and one very tired replica."
)


def write_entry(path: str, text: str) -> str:
    """Write text to path (creating parent dirs) and return the path."""
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text)
    return path


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    write_entry(os.path.join(out_dir, "entry.txt"), ENTRY)


if __name__ == "__main__":
    main()
