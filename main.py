#!/usr/bin/env python3
"""Quantum One-Liner Sprint entry (push revision, 11:00 run 7 Dec 2026).

Writes one line to /output/entry.txt and prints nothing.

The joke is entanglement swapping told as a social grievance: two
qubits that never interacted end up entangled because a third party
measured their partners and walked off. The computer reports the
result the way anyone would report being paired with a stranger at a
party — slightly hurt that nobody made introductions. The physics is
exact (a Bell measurement on the middle pair entangles the outer
two), and the laugh lands on the last three words.
"""

from pathlib import Path

ENTRY = (
    "I'm entangled with a qubit I've never met. "
    "A mutual friend measured us both and left without introducing us."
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
