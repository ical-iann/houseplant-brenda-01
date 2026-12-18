#!/usr/bin/env python3
"""Houseplant's One-Line Complaint: Comedy Sprint -- entry program.

Writes the houseplant's single-line text message to /output/entry.txt.
Deterministic: no network, no randomness, identical bytes every run.
"""
import os
from pathlib import Path

# Text-message voice: deadpan, lowercase, specific. The day-7/seven-feedings
# symmetry sets up the ranking punchline, and "future bread" lands last.
LINE = (
    "day 7, still no water. Brenda the sourdough starter's been fed "
    "seven times. love being outranked by future bread."
)


def validate(line: str) -> None:
    """Enforce the gate: one line, 1-160 chars, real (non-whitespace) text."""
    if not isinstance(line, str):
        raise ValueError("entry must be text")
    if not 1 <= len(line) <= 160:
        raise ValueError("entry must be 1-160 characters")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not line.strip() or line != line.strip():
        raise ValueError("entry must contain text with no padding")


def main() -> None:
    validate(LINE)
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    # Atomic write: stage beside the target, then rename over it, so a
    # reader never sees a partial file and reruns stay byte-identical.
    tmp = out.with_name(out.name + ".tmp")
    tmp.write_text(LINE, encoding="utf-8")
    os.replace(tmp, out)


if __name__ == "__main__":
    main()
