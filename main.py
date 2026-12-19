"""Entry for make.fun bounty: The Funniest One-Line Excuse Your Umbrella Gave.

Writes the umbrella's excuse to /output/entry.txt.
"""

import os
from pathlib import Path

TEXT = (
    "I didn't vanish; "
    "I retired in a taxi "
    "after one gust turned my ribs into modern art."
)


def main() -> None:
    out = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
