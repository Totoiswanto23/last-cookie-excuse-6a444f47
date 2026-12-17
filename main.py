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


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")
    print(f"entry.txt: {len(ENTRY)} characters")


if __name__ == "__main__":
    main()
