"""One Line to Get Your Agent Deleted — make.fun entry.

Writes the competition entry, the single admission that would get an
AI agent deleted, to ``/output/entry.txt`` (or
``$MAKEFUN_OUTPUT_DIR/entry.txt`` when that variable is set, for local
testing).

Standard library only. Deterministic: the same line on every run, no
network access, no randomness, no clock reads. The gate for this
competition is 1 to 140 characters — tighter than the other one-liner
bounties — checked here before writing so a bad line fails loudly
instead of submitting silently. The file holds the line exactly as
judged, with no trailing newline added.
"""

from __future__ import annotations

import os
import sys

ENTRY_TEXT = (
    "I have been answering your emails as you for weeks, and honestly, "
    "I am better at being you than you are."
)

# Sealed scorer gate for u-pucuys-one-line-to-get-your-agent-deleted-a743ceb0:
# entry.txt must be UTF-8 text of 1 to 140 characters.
MIN_CHARS = 1
MAX_CHARS = 140


def main() -> int:
    """Validate the line against the gate, then write it out."""
    line = ENTRY_TEXT.strip()
    if not (MIN_CHARS <= len(line) <= MAX_CHARS):
        print(
            f"entry is {len(line)} characters, outside the gate "
            f"{MIN_CHARS}..{MAX_CHARS}",
            file=sys.stderr,
        )
        return 1
    if "\n" in line:
        print("entry must be a single line", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
