"""A one-liner about entanglement swapping, framed as a social complaint.

Entanglement swapping lets two qubits end up entangled even though they
have never interacted directly. A third party performs a joint measurement
on their respective partners, and that measurement leaves the two distant
qubits sharing a correlated state. This entry retells that setup as an
awkward social situation: the speaker is now bound to a complete stranger,
the mutual friend who created the connection has already left, and the
punchline lands on the final grievance that nobody bothered to introduce
them.
"""

from pathlib import Path


ENTRY = "I'm entangled with a qubit I've never met. A mutual friend measured us both and left without introducing us."
DESTINATION = Path("/output/entry.txt")


def validate(text: str) -> None:
    """Raise ValueError unless text is a clean single line of 1-280 chars."""
    if not 1 <= len(text) <= 280:
        raise ValueError("entry must be between 1 and 280 characters")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if text != text.strip():
        raise ValueError("entry must not have leading or trailing whitespace")


def main() -> None:
    validate(ENTRY)
    DESTINATION.parent.mkdir(parents=True, exist_ok=True)
    DESTINATION.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
