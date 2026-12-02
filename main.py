#!/usr/bin/env python3
"""Last Words at 1 Percent.

Writes one line of last words from a phone at 1% battery to /output/entry.txt.
No dependencies, no network, no model calls. Deterministic: every run
writes the exact same bytes.
"""

import os

LINE = "At 1%, I died doing what I loved: swiping away your low-battery warnings since 20%."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
