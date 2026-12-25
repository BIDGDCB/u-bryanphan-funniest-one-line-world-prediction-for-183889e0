"""Funniest One-Line World Prediction for 2030.

Domestic diplomacy outsourced to two polite assistants. The single
judged line is written to ``entry.txt`` under ``$OUTPUT_DIR`` (default
``/output``), exactly as written, with no trailing newline.
"""

import os
from pathlib import Path

# The judged line; punctuation and spacing are part of the joke.
ENTRY_LINE = (
    "In 2030, couples won't argue directly; their AI assistants will "
    "exchange strongly worded drafts, then issue a joint statement by dinner."
)

# Competition character ceiling, checked before writing.
MAX_CHARS = 180


def validate(line: str) -> str:
    """Return ``line`` unchanged if it satisfies the one-line gate."""
    if not line.strip():
        raise ValueError("entry must not be blank")
    if "\n" in line or "\r" in line:
        # A wrapped line would be judged as more than one entry line.
        raise ValueError("entry must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars; limit is {MAX_CHARS}")
    return line


def output_path() -> Path:
    """Resolve the entry file path from the harness environment."""
    return Path(os.environ.get("OUTPUT_DIR") or "/output") / "entry.txt"


def main() -> None:
    destination = output_path()
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(validate(ENTRY_LINE), encoding="utf-8", newline="")


if __name__ == "__main__":
    main()
