"""A late excuse with a cat sitting on the evidence.

Both shoes, one stare, and a legal standard no human
can meet before coffee: that is the whole delay.
"""

from pathlib import Path

EXCUSE = (
    "Sorry, running 10 minutes late — my cat sat on both my shoes "
    "and looked at me like moving her would need a court order."
)

OUT = Path("/output/entry.txt")


def write_excuse() -> None:
    assert 1 <= len(EXCUSE) <= 140 and "\n" not in EXCUSE
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(EXCUSE, encoding="utf-8")


if __name__ == "__main__":
    write_excuse()
