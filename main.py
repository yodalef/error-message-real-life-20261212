"""Emit one deadpan error message for a very ordinary human glitch.

The whole entry is a single sentence: a plausible-looking fault code,
the everyday failure stated in flat system language, and a recovery
instruction that stings because everyone has actually done it.
"""

import os
from pathlib import Path

# The line itself. Kept short on purpose: the joke should land before
# the reader has time to brace for it.
FAULT_LINE = (
    "ERROR 0x2F41: Reason for entering kitchen not found; "
    "intent expired three steps ago, return to previous room to reload."
)

# The gate rejects anything past this many characters.
# (The word count matters too, but at nineteen words we are nowhere near it.)
CHAR_CEILING = 180


def check_length(text: str) -> None:
    """Refuse to ship a line the gate would throw away."""
    if not 1 <= len(text) <= CHAR_CEILING:
        raise ValueError(
            f"entry is {len(text)} characters; ceiling is {CHAR_CEILING}"
        )


def main() -> None:
    check_length(FAULT_LINE)
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(FAULT_LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
