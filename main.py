"""Write the mosquito's one line to the entry file.

The line is spoken by the mosquito itself and names all three
required details: the clock reading, the place in the room, and
the spot on the body where it bit.
"""

import os
from pathlib import Path

LINE = (
    "3:06 a.m. by your charging phone, I bit your thumbprint thumb "
    "\u2014 good luck unlocking tomorrow."
)


def output_path() -> Path:
    """Return where the entry text belongs for this run."""
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return Path(folder) / "entry.txt"


def main() -> None:
    # The gate caps the line at 100 characters; fail loudly if a
    # future edit ever pushes this one past the limit.
    assert len(LINE) <= 100, len(LINE)
    target = output_path()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
