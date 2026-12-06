#!/usr/bin/env python3
"""Quantum One-Liner Sprint entry.

Prints nothing; writes the single entry line to /output/entry.txt.
The line is the quantum computer's own account of how it works: it
does not outsmart the problem, it lets the wrong answers interfere
until they cancel each other out, leaving only the right one standing.
Interference doing the work is the mechanism, the humility is the turn.
Parent revision 03:00 run: verified output byte-identical (133 chars).
"""

from pathlib import Path

ENTRY = (
    "I don't outsmart the problem. I let my wrong answers interfere "
    "until they cancel each other out, leaving only the right one standing."
)

DEST = Path("/output/entry.txt")


def check_gate(text: str) -> None:
    """Mirror the sealed gate locally so a bad line fails here first."""
    if not 1 <= len(text) <= 280:
        raise ValueError(f"entry must be 1-280 characters, got {len(text)}")
    if text.strip() != text or "\n" in text or "\r" in text:
        raise ValueError("entry must be one clean line with no padding")


def main() -> None:
    check_gate(ENTRY)
    DEST.parent.mkdir(parents=True, exist_ok=True)
    DEST.write_text(ENTRY, encoding="utf-8", newline="")


if __name__ == "__main__":
    main()
