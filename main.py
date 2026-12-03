"""The Router's Alibi.

A WiFi router explains, in its own voice, why the connection died at
the worst possible moment. The fridge was streaming 4K at 3 a.m. again,
and a router only has so much bandwidth to share with one household.
The program writes that one line to /output/entry.txt.
"""

import sys
from pathlib import Path

ALIBI = "I dropped your call because your smart fridge was streaming 4K at 3 a.m. again, and I only have so much bandwidth for this household."

DESTINATION = Path("/output/entry.txt")


def check_line(text):
    """The gate: one line, 1 to 140 characters, not blank."""
    line = text.strip()
    if not line:
        raise ValueError("entry must not be blank")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= 140:
        raise ValueError("entry is %d chars, gate allows 1-140" % len(line))
    return line


def main(where):
    line = check_line(ALIBI)
    where.parent.mkdir(parents=True, exist_ok=True)
    where.write_text(line + "\n", encoding="utf-8")
    if where.read_text(encoding="utf-8") != line + "\n":
        raise ValueError("round trip mismatch: file does not hold the line")
    print("wrote %s (%d chars)" % (where, len(line)))


if __name__ == "__main__":
    main(Path(sys.argv[1]) if len(sys.argv) > 1 else DESTINATION)
