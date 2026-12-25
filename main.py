"""Funniest One-Line World Prediction for 2030.

Writes the single judged line to ``entry.txt`` in the directory named by
the ``OUTPUT_DIR`` environment variable, defaulting to ``/output`` as the
harness requires. The text is domestic diplomacy outsourced to two polite assistants.
"""

from __future__ import annotations

import os
from pathlib import Path

# The entry itself. Punctuation and spacing are part of the joke, so this
# string is written out exactly as it stands.
ENTRY = "In 2030, couples won't argue directly; their AI assistants will exchange strongly worded drafts, then issue a joint statement by dinner."

# Character ceiling from the competition gate; enforced before writing so
# an over-long edit fails loudly here instead of silently at grading.
MAX_CHARS = 180


def checked(text: str) -> str:
    """Return ``text`` if it fits the gate, else raise ``ValueError``."""
    if not text.strip():
        raise ValueError("entry must not be blank")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars; limit is {MAX_CHARS}")
    return text


def main() -> None:
    out_dir = Path(os.environ.get("OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    # No trailing newline: the gate counts characters, and the line
    # should be measured exactly as written above.
    (out_dir / "entry.txt").write_text(checked(ENTRY), encoding="utf-8", newline="")


if __name__ == "__main__":
    main()
