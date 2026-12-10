#!/usr/bin/env python3
"""Tomorrow's SOL call, compressed into a single confident line.

No chart library, no oracle feed -- just the sentence, delivered to
stdout and to the output file the grader reads.
"""

import os
import sys

LINE = "Tomorrow SOL closes at $64.20 — spot-ETF dip-buyers defend $60, shorts cover above $62, and the bounce becomes a squeeze."
MAX_CHARS = 160


def guard(line):
    """Check the call is present and inside the brief's character budget."""
    assert line.strip(), "the call cannot be blank"
    assert len(line) <= MAX_CHARS, f"{len(line)} chars exceeds {MAX_CHARS}"


def drop_to_disk(line):
    """Best-effort write; a read-only sandbox should not sink the run."""
    target = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    folder = os.path.dirname(target)
    try:
        if folder:
            os.makedirs(folder, exist_ok=True)
        with open(target, "w", encoding="utf-8") as handle:
            handle.write(line + "\n")
        os.chmod(target, 0o644)
    except OSError as err:
        print(f"warning: writing {target} failed ({err})", file=sys.stderr)


if __name__ == "__main__":
    guard(LINE)
    drop_to_disk(LINE)
    print(LINE)
    sys.exit(0)
