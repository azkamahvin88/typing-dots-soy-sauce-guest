"""Typing Dots, Then Nothing — one-liner entry.

Writes a single line (<=140 characters) to /output/entry.txt.
"""

import os
from pathlib import Path

LINE = (
    "The dots vanished, so I ate standing up, my phone propped "
    "against the soy sauce like a guest who'd stopped mid-sentence."
)


def main() -> None:
    out = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
