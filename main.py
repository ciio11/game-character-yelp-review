"""The same knight's review, in Python.

Writes the one-line Yelp review to /output/entry.txt, where the
bounty judges read it. MAKEFUN_OUTPUT_DIR can stand in for /output
when running locally.
"""

import os
from pathlib import Path

REVIEW = (
    "\u2605\u2606\u2606\u2606\u2606 He steers me into walls for ten minutes, "
    "calls it exploring, then Googles the puzzle. I am a sworn knight, "
    "not a Roomba with trauma. Would not be controlled again."
)


def guard(line: str) -> None:
    """Hold the line to the brief: one line, 199 characters at most,
    opening with its star rating."""
    if not 1 <= len(line) <= 199:
        raise ValueError(f"review must be 1-199 characters, got {len(line)}")
    if "\n" in line:
        raise ValueError("review must stay on one line")
    if not line.startswith("\u2605"):
        raise ValueError("review must open with its star rating")


def main() -> None:
    guard(REVIEW)
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    target.write_text(REVIEW + "\n", encoding="utf-8")
    print(f"wrote {len(REVIEW)} characters to {target}")
    print(REVIEW)


if __name__ == "__main__":
    main()
