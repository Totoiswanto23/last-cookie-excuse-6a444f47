"""Write the one-line last-cookie excuse to entry.txt (1-120 chars).

The excuse reframes eating the last Christmas cookie as a rescue
mission, so the cookie is never left out of Christmas.
"""

import os
from pathlib import Path

ENTRY = (
    "I didn't eat the last cookie. I rescued it from being "
    "left out of Christmas, one bite at a time."
)


def validate(entry: str) -> str:
    """Enforce the gate: one non-blank line of 1-120 characters."""
    entry = entry.strip()
    if not 1 <= len(entry) <= 120:
        raise ValueError(f"entry must be 1-120 characters, got {len(entry)}")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    return entry


def main() -> None:
    entry = validate(ENTRY)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(entry, encoding="utf-8")
    print(f"entry.txt: {len(entry)} characters")


if __name__ == "__main__":
    main()
