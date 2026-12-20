"""The fridge has kept the receipts since 2023 and it is 2 AM."""

import os
from pathlib import Path

LINE = (
    "Three years I've kept your secrets and that mystery jar, and at 2 AM "
    "you still open me to check if something better moved in."
)
MAX_CHARS = 139


def verify(msg):
    """One grumbled line only; the fridge does not do paragraphs."""
    if not msg.strip():
        raise ValueError("the fridge grumbled nothing at all")
    if "\n" in msg or "\r" in msg:
        raise ValueError("one line, like every other night")
    if len(msg) > MAX_CHARS:
        raise ValueError(f"{len(msg)} chars exceeds {MAX_CHARS}")
    if "2 AM" not in msg:
        raise ValueError("the complaint must be a 2 AM one")
    if msg[-1] not in ".!?":
        raise ValueError("the complaint must end with punctuation")


def main():
    verify(LINE)
    assert 1 <= len(LINE) <= MAX_CHARS, f"gate is 1-{MAX_CHARS} chars, got {len(LINE)}"
    dest = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    dest.mkdir(parents=True, exist_ok=True)
    (dest / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
