"""SOL Tomorrow: The Sharpest One-Line Call.

Writes one sentence (<=160 chars) to /output/entry.txt and prints it.
Override the output path with the ENTRY_OUTPUT environment variable.
"""

import os
import sys

LINE = (
    "Tomorrow SOL closes at $64.20: spot-ETF dip-buyers absorb the $60 "
    "bids, and shorts covering above $62 turn the bounce into a squeeze."
)


def write_entry(text: str) -> None:
    """Write the entry text, never crashing on filesystem problems."""
    if not (1 <= len(text) <= 160) or not text.strip():
        raise ValueError("entry must be 1-160 non-blank characters")
    out = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    try:
        parent = os.path.dirname(out)
        if parent:
            os.makedirs(parent, exist_ok=True)
        with open(out, "w", encoding="utf-8") as fh:
            fh.write(text)
        try:
            os.chmod(out, 0o644)
        except OSError:
            pass
    except OSError as exc:
        print(f"warning: could not write {out}: {exc}", file=sys.stderr)


def main() -> int:
    write_entry(LINE)
    print(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
